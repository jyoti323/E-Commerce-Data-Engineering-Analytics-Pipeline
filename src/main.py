
import json
import logging

from pathlib import Path

from src.extract import extract_data
from src.validate import validate_data
from src.transform import transform_data
from src.load import load_data


# Project directory
BASE_DIR = Path(__file__).resolve().parent.parent

LOG_DIR = BASE_DIR / "logs"

LOG_DIR.mkdir(parents=True, exist_ok=True)


# Configure logging
logging.basicConfig(
    filename=LOG_DIR / "pipeline.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def run_pipeline():

    try:

        print("\n")
        print(" E-COMMERCE DATA ENGINEERING PIPELINE")
        print("\n")

        logging.info("Pipeline started")

        # STEP 1: Extract
        raw_data = extract_data()

        logging.info("Extraction completed")

        # STEP 2: Validate
        validation_report = validate_data(raw_data)

        # Save quality report
        report_path = LOG_DIR / "data_quality_report.json"

        with open(report_path, "w", encoding="utf-8") as file:

            json.dump(
                validation_report,
                file,
                indent=4
            )

        logging.info("Validation completed")

        # STEP 3: Transform
        cleaned_data = transform_data(raw_data)

        logging.info("Transformation completed")

        # STEP 4: Load
        load_data(cleaned_data)

        logging.info("Loading completed")

        print("\n")
        print(" PIPELINE EXECUTED SUCCESSFULLY")
        print("\n")

    except Exception as error:

        logging.exception("Pipeline failed")

        print("\nPIPELINE FAILED!")
        print("Error:", error)

        raise


if __name__ == "__main__":

    run_pipeline()
