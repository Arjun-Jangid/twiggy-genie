from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]

DATA_DIR = PROJECT_ROOT / "data"

RESTAURANTS_JSON = DATA_DIR / "restaurants.json"
DISHES_JSON = DATA_DIR / "dishes.json"

DATABASE_URL = "sqlite:///./twiggy.db"