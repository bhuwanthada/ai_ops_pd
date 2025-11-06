import typing as t
import numpy as np
from sentence_transformers import SentenceTransformer
import chromadb
from chromadb.utils import embedding_functions

# --- Configuration Constants ---
CHROMA_DB_PATH = "./chroma_db_data"
CHROMA_DB_COLLECTION = "incidents"

class ChromaPatientVectorStore:
    def __init__(self, persist_directory=CHROMA_DB_PATH):
        self.client = chromadb.PersistentClient(path=persist_directory)
        self.embedding_model = embedding_functions.SentenceTransformerEmbeddingFunction(
            model_name="all-MiniLM-L6-v2"
        )
        self.collection_name = CHROMA_DB_COLLECTION
        self.collection = self.get_or_create_collection()

    def get_or_create_collection(self):
        return self.client.get_or_create_collection(
            name=self.collection_name,
            embedding_function=self.embedding_model,
            metadata={"hnsw:space": "cosine"}
        )

    def upsert_records(self, df: pd.DataFrame, batch_size: int = 5000):
        """
        Performs a bulk upsert operation in smaller batches.

        Args:
            df (pd.DataFrame): The DataFrame containing the records to upsert.
            batch_size (int): The number of records to upsert in each batch.
        """
        total_records = len(df)
        logger.info(f"Preparing to upsert {total_records} records in batches of {batch_size}.")

        for i in range(0, total_records, batch_size):
            batch_df = df.iloc[i:i + batch_size]

            ids = batch_df['PatientID'].astype(str).tolist()
            documents = batch_df['Doctor_Notes_Summary'].tolist()
            metadatas = batch_df.to_dict('records')

            logger.info(
                f"Upserting batch {i // batch_size + 1}/{total_records // batch_size + 1} with {len(ids)} records...")
            self.collection.upsert(
                ids=ids,
                documents=documents,
                metadatas=metadatas
            )
            logger.info(f"Batch {i // batch_size + 1} upserted successfully.")

        logger.info(f"Successfully upserted all {total_records} records.")

    def search_similar(self, query_text: str, n_results: int = 5):
        logger.info(f"Searching for '{query_text}'...")
        results = self.collection.query(
            query_texts=[query_text],
            n_results=n_results,
            include=['metadatas', 'distances']
        )
        return results