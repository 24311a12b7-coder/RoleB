from fastapi import APIRouter
from algorithms import POLICIES
from api.schemas import CompareRequest, SimulateRequest, WorkloadRequest
from database.catalog import Catalog
from simulation.service import simulate
from simulation.workloads import generate
from api.schemas import BenchmarkRequest
from benchmarks.runner import run_benchmark

router = APIRouter(prefix="/api")
catalog = Catalog()
totals = {"runs": 0, "requests": 0, "hits": 0, "misses": 0, "evictions": 0}

def run(name, body):
    cache = POLICIES[name](body.capacity)  # fresh cache every run
    result = simulate(cache, body.reference_string, catalog, body.include_steps)
    totals["runs"] += 1
    totals["requests"] += result["total_requests"]
    for field in ("hits", "misses", "evictions"):
        totals[field] += result[field]
    return {"algorithm": name, "capacity": body.capacity, **result}

@router.post("/simulate")
def simulate_one(body: SimulateRequest):
    return run(body.algorithm, body)

@router.post("/compare")
def compare(body: CompareRequest):
    return {"results": [run(name, body) for name in POLICIES]}

@router.post("/workloads/generate")
def workload(body: WorkloadRequest):
    keys = [p["id"] for p in catalog.products[:body.unique_keys]]
    return {"type": body.type, "seed": body.seed,
            "reference_string": generate(body.type, body.size, keys, body.seed)}

@router.get("/products")
def products():
    return catalog.products

@router.get("/analytics")
def analytics():
    return totals
@router.post("/benchmark")
def benchmark(body: BenchmarkRequest):
    return run_benchmark(body.reference_string, body.capacity, body.repetitions)