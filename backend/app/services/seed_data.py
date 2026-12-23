
import json

from backend.app.config import DISHES_JSON, RESTAURANTS_JSON
from backend.app.models.catalog_models import Restaurants, Dishes
from backend.app.database import SessionLocal


def insert_json_data(model, file_path):
    db = SessionLocal()

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            data = json.load(file)

        if not isinstance(data, list):
            raise ValueError("JSON data must contain a list of records.")

        if not data:
            print(f"No data found in {file_path}")
            return

        # Get the primary key column
        primary_key = list(model.__table__.primary_key.columns)[0].name

        # Get existing primary keys
        existing_ids = {
            row[0]
            for row in db.query(getattr(model, primary_key)).all()
        }

        # Filter out existing records
        new_data = [
            record for record in data
            if record.get(primary_key) not in existing_ids
        ]

        if not new_data:
            print(f"All records already exist in {model.__name__}.")
            return

        db.bulk_insert_mappings(model, new_data)
        db.commit()

        print(
            f"{len(new_data)} new records inserted into "
            f"{model.__name__} successfully."
        )

    except json.JSONDecodeError as e:
        db.rollback()
        print(f"Invalid JSON: {e}")

    except UnicodeDecodeError as e:
        db.rollback()
        print(f"Encoding error: {e}")

    except Exception as e:
        db.rollback()
        print(f"Database insertion error: {e}")

    finally:
        db.close()


def seed_database():
    insert_json_data(
        model=Restaurants,
        file_path=RESTAURANTS_JSON
    )

    insert_json_data(
        model=Dishes,
        file_path=DISHES_JSON
    )


if __name__ == "__main__":
    seed_database()
