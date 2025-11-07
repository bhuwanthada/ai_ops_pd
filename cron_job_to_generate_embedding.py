from vector_embedding import ChromaVectorStore
import pandas as pd
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("cron_job")

def main():
    db_path = "itsm_incident"  # specify your collection name here
    vector_store = ChromaVectorStore(db_path=db_path)
    df = pd.read_csv("cloud_infrastructure_pagerduty_incidents_detailed.csv")  # Load your data into a DataFrame
    vector_store.upsert_records(df)


if __name__ == "__main__":
    main()