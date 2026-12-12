import json
from pathlib import Path

PATH = Path(__file__).parent.parent / "data" / "products.json"

class Catalog:
    def __init__(self):
        self.products = json.loads(PATH.read_text())
        self.by_id = {p["id"]: p for p in self.products}

    def fetch(self, key: str):
        if key.startswith("category:"):
            name = key.split(":", 1)[1]
            return [p for p in self.products if p["category"] == name]
        # Unknown keys are allowed so custom sequences like A, B, C work
        return self.by_id.get(key, {"id": key, "found": False})