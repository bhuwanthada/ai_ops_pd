# AI-Powered IT Operations & Incident Management System

**ai_ops_pd** is an intelligent Python-based platform that leverages AI and semantic search to analyze IT incidents, generate AI-powered recommendations, and streamline ITSM incident management workflows. The system integrates Google Vertex AI embeddings, LangGraph for agentic workflows, and ChromaDB for vector-based similarity search.

## Key Features

- **AI-Powered Recommendations:** Uses LangChain and LangGraph to generate intelligent incident analysis and resolution recommendations
- **Semantic Search:** Employs vector embeddings and ChromaDB for similarity-based incident search and retrieval
- **Multi-Agent Workflow:** Implements intelligent agents for query validation, embedding generation, hallucination detection, and web search
- **Stateful Conversation Management:** Maintains conversation history and context for recurring incidents using LangGraph memory
- **REST API Interface:** FastAPI-based endpoints for AI recommendations and human feedback processing
- **Streamlit UI:** Interactive web interface for incident analysis and visualization
- **Automatic Data Embedding:** Scheduled cron job for continuous embedding generation from incident data
- **Comprehensive Logging:** Structured logging for debugging and audit trails
- **Production Data:** Includes cloud infrastructure and PagerDuty incident datasets

## System Architecture

```mermaid
graph TD
    A[ITSM Incident Data] --> B[Vector Embedding Generation]
    B --> C[ChromaDB Vector Store]
    C --> D{LangGraph Workflow}
    D -->|Query Validation| E[Validate Query Domain]
    D -->|Embedding| F[Generate Query Embedding]
    D -->|Search| G[Similarity Search]
    G --> H[Retrieve Similar Incidents]
    H --> I[AI Analysis with Vertex AI]
    I --> J{Check Hallucination}
    J -->|Valid| K[Generate Recommendations]
    J -->|Hallucination| L[Web Search Fallback]
    K --> M[FastAPI Endpoint]
    L --> M
    M --> N{User Interface}
    N -->|REST API| O[External Integration]
    N -->|Streamlit| P[Web Dashboard]
    
    style A fill:#e1f5ff,stroke:#01579b,stroke-width:2px
    style C fill:#f3e5f5,stroke:#4a148c,stroke-width:2px
    style D fill:#fff3e0,stroke:#e65100,stroke-width:2px
    style K fill:#e8f5e9,stroke:#1b5e20,stroke-width:2px
    style M fill:#fce4ec,stroke:#880e4f,stroke-width:2px
```

## Prerequisites

- **Python 3.11** or above
- **pip** (Python package installer)
- **Google Vertex AI API** credentials (for embeddings)
- **GROQ API Key** (for LLM operations)
- **4GB+ RAM** (recommended for model loading)
- **2GB+ Disk Space** (for ChromaDB and models)

## Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/bhuwanthada/ai_ops_pd.git
cd ai_ops_pd
git checkout mvp_first_release
```

### 2. Create Python 3.11 Virtual Environment

```bash
python3.11 -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
```

### 3. Install Required Dependencies

```bash
pip install -r req.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key_here #get this from groq site
GOOGLE_APPLICATION_CREDENTIALS=path_to_google_credentials.json #no need for now
```

### 5. Initialize Vector Database with Incident Data

Run the embedding generation script to populate ChromaDB:

```bash
python cron_job_to_generate_embedding.py
```

This script:
- Reads incident data from `cloud_infrastructure_pagerduty_incidents_detailed.csv`
- Generates vector embeddings using SentenceTransformer
- Stores embeddings in ChromaDB for semantic search

## Usage

### Option 1: FastAPI REST API (Recommended for Production)

Start the API server:

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

**API Endpoints:**

#### 1. Generate AI Recommendations
```
POST /generate-ai-recommendation  #this endpoint you have to use.
Content-Type: application/json

{
  "log_id": "unique_incident_id",
  "query": "SQL Server CPU usage above 95% on production"
}
```

**Response:**
```json
{
  "ai_powered_recommendations_with_similarity_search": "Recommendations based on similar incidents...",
  "similar_incidents": [...],
  "confidence_score": 0.95
}
```

#### 2. Process Human Feedback
```
POST /process-human-feedback
Content-Type: application/json

{
  "log_id": "unique_incident_id",
  "user_comment_on_solution": "Applied solution, CPU reduced to 45%"
}
```

### Option 2: Streamlit Web Dashboard

Launch the interactive UI:

```bash
streamlit run ui.py
```

Access at: `http://localhost:8501`

Features:
- Browse incident database
- View incident details and comments
- Query incident history
- Real-time incident search

### Option 3: Direct Script Execution

Run individual workflows:

```bash
# Generate embeddings for new incidents
python cron_job_to_generate_embedding.py

# Access vector database operations
python vector_db_ops_with_google.py

# Use LangGraph workflow directly
python lg_workflow.py
```

## Project Structure

```
ai_ops_pd/
├── main.py                                      # FastAPI application & REST endpoints
├── ui.py                                        # Streamlit web interface
├── lg_workflow.py                               # LangGraph agentic workflow
├── lg_tools.py                                  # Tool functions for agents
├── llm_services.py                              # LLM integration services
├── vector_embedding.py                          # ChromaDB vector store operations
├── vector_db_ops_with_google.py                 # Google Vertex AI embedding integration
├── cron_job_to_generate_embedding.py            # Batch embedding generation job
├── logging_config.py                            # Centralized logging configuration
├── prompt.py                                    # LLM prompt templates
├── cloud_infrastructure_pagerduty_incidents_detailed.csv  # Production incident data
├── itsm_incident.csv                           # ITSM incident sample data
├── req.txt                                      # Python dependencies
├── chroma_db_data/                              # ChromaDB persistent storage
├── logs/                                        # Application logs
└── README.md                                    # This file
```

## How It Works

### 1. Data Ingestion
- Incident data is loaded from CSV files
- Each incident is converted into vector embeddings using SentenceTransformer
- Embeddings are stored in ChromaDB with metadata

### 2. Query Processing
When a user submits a query:
1. **Validation:** Query is checked for ITSM domain relevance
2. **Embedding:** User query is converted to vector embedding
3. **Search:** Similar incidents are retrieved from ChromaDB
4. **AI Analysis:** LLM generates recommendations using similar incidents as context
5. **Verification:** Hallucination check ensures accuracy
6. **Response:** Recommendations are returned via API or UI

### 3. Conversation State Management
- Each incident (log_id) maintains conversation history
- LangGraph MemorySaver stores state between requests
- Enables multi-turn interactions for complex troubleshooting

### 4. Feedback Loop
- User feedback is captured and stored
- Feedback updates conversation context
- System learns from previous incident resolutions

## Configuration

### Logging
Modify `logging_config.py` to adjust log levels and output:

```python
# Default configuration
LOG_LEVEL = "INFO"
LOG_FORMAT = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
```

### Vector Database
Configure in `vector_embedding.py`:

```python
CHROMA_DB_PATH = "./chroma_db_data"  # Storage location
EMBEDDING_MODEL = "all-MiniLM-L6-v2"  # SentenceTransformer model
```

### LLM Settings
Adjust in `llm_services.py` and `prompt.py`:
- Temperature settings for response creativity
- Top-k and top-p sampling parameters
- Context window size

## Performance Optimization

### Batch Processing
- Embeddings are upserted in batches (default: 1500 records)
- Reduces memory usage for large datasets

### Caching
- LangGraph caches conversation states
- Vector search uses optimized HNSW indexing

### Rate Limiting
- API calls are rate-limited per log_id
- Prevents resource exhaustion

## Troubleshooting

### Issue: ChromaDB Not Found
```bash
# Regenerate embeddings
python cron_job_to_generate_embedding.py
```

### Issue: Graph Not Initialized
- Ensure `.env` file is configured correctly
- Check Google Vertex AI credentials
- Verify GROQ API key

### Issue: Slow Similarity Search
- Reduce `top_search_results` parameter
- Consider reindexing ChromaDB
- Profile using logging at DEBUG level

## Dependencies Overview

Key packages:
- **FastAPI**: REST API framework
- **LangGraph**: Agent workflow orchestration
- **Streamlit**: Web UI framework
- **ChromaDB**: Vector database
- **SentenceTransformer**: Embedding generation
- **pandas**: Data processing
- **Google Vertex AI**: LLM and embeddings
- **GROQ**: Alternative LLM provider

See `req.txt` for complete dependency list.

## API Response Examples

### Success Response
```json
{
  "status": "success",
  "ai_powered_recommendations_with_similarity_search": "Based on similar incidents, consider restarting the SQL service...",
  "similar_incidents": [
    {
      "incident_id": "INC001",
      "title": "SQL Server High CPU Usage",
      "similarity_score": 0.92
    }
  ],
  "conversation_turn": 1
}
```

### Error Response
```json
{
  "detail": "Please provide log alert details.",
  "status_code": 400,
  "timestamp": "2025-11-07T10:30:00Z"
}
```

## License

This project is proprietary. Please contact the repository owner for usage guidelines and licensing information.

## Support & Contribution

For issues, feature requests, or contributions, please refer to the project repository on GitHub: [bhuwanthada/ai_ops_pd](https://github.com/bhuwanthada/ai_ops_pd)

---

**Last Updated:** November 2025  
**Status:** MVP - Production Ready
