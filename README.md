# Professional Product Analyzer Agent

A professional, modular AI-powered product analysis tool built with CrewAI, FastAPI, and MongoDB.

## Architecture

The project follows a clean, modular architecture:

- `core/`: Configuration and database connection logic.
- `models/`: Pydantic schemas and MongoDB models.
- `services/`: Business logic for agents, search, scraping, and reporting.
- `routes/`: FastAPI API endpoints.
- `assets/`: Static assets and generated reports.

## Features

- **Automated Search Query Generation**: Agents generate specialized search queries based on target products.
- **Intelligent Search**: Leverages Tavily API for high-quality web search results.
- **Smart Scraping**: Uses ScrapeGraphAI for structured data extraction from ecommerce sites.
- **Professional Reporting**: Generates Bootstrap-styled HTML procurement reports.
- **Persistence**: All analysis sessions and results are stored in MongoDB.
- **Async Processing**: Long-running agent tasks are handled in the background.

## Setup

1. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Configure Environment**:
   Create a `.env` file with your API keys:
   ```env
   AGENTOPS_API_KEY=your_key
   TAVILY_API_KEY=your_key
   SCRAPEGRAPH_API_KEY=your_key
   OLLAMA_BASE_URL=http://localhost:11434
   MONGODB_URL=mongodb://localhost:27017
   ```

3. **Run the Application**:
   ```bash
   uvicorn main:app --reload
   ```

## API Usage

- **Start Analysis**: `POST /api/v1/analyze`
- **Check Status**: `GET /api/v1/status/{session_id}`

## Documentation

Access the interactive API documentation at `http://localhost:8000/docs`.
