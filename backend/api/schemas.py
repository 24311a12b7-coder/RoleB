from typing import Annotated, Literal
from pydantic import BaseModel, Field, StringConstraints

Key = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=100)]
Algorithm = Literal["FIFO", "LRU", "LFU"]

class CompareRequest(BaseModel):
    capacity: int = Field(ge=1, le=1000)
    reference_string: list[Key] = Field(min_length=1, max_length=10000)
    include_steps: bool = True

class SimulateRequest(CompareRequest):
    algorithm: Algorithm

class WorkloadRequest(BaseModel):
    type: Literal["recency", "zipfian", "uniform", "sequential"]
    size: int = Field(1000, ge=1, le=10000)
    unique_keys: int = Field(100, ge=2, le=200)
    seed: int = 42
class BenchmarkRequest(CompareRequest):
    repetitions: int = Field(3, ge=1, le=5)