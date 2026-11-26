
import pandas as pd
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent

PROCESSED_DATA_DIR = BASE_DIR / "data" / "processed"


def load_data(data):

    print("LOADING PROCESSED DATA \n")

    # Create processed folder if it doesn't exist
    PROCESSED_DATA_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    for name, df in data.items():

        file_path = PROCESSED_DATA_DIR / f"{name}.csv"

        # Save cleaned dataset
        df.to_csv(
            file_path,
            index=False
        )

        print("Saved:", file_path.name)
        print("Rows:", len(df))

    print("\nAll processed datasets saved successfully!")


if __name__ == "__main__":

    from src.extract import extract_data
    from src.transform import transform_data

    raw_data = extract_data()

    cleaned_data = transform_data(raw_data)

    load_data(cleaned_data)
