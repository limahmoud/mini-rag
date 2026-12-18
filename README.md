# Mini RAG Application

A minimal Retrieval-Augmented Generation (RAG) application for document-based question answering. The project provides a backend for managing projects, uploading documents, processing files, and preparing text chunks for retrieval.

## Features

- **Project Management:** Create and manage RAG projects.
- **File Upload:** Upload documents and associate them with specific projects.
- **Asset Management:** Store and manage uploaded file metadata.
- **Document Processing:** Extract content from supported file formats such as PDF and TXT.
- **Text Chunking:** Split document content into smaller chunks for downstream retrieval.
- **MongoDB Integration:** Store projects, assets, and processed document chunks.
- **REST API:** Build and interact with the application through FastAPI.
- **Docker Support:** Docker configuration for running the application and its dependencies.

## Tech Stack

- Python
- FastAPI
- MongoDB
- Motor
- LangChain
- Docker
- Uvicorn

## Requirements

- Python 3.8 or later
- MongoDB 7 or compatible version
- MiniConda (recommended)
- Docker and Docker Compose (optional)

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/limahmoud/mini-rag.git
cd mini-rag
```

### 2. Create and activate a Conda environment

```bash
conda create -n mini-rag-app python=3.13
conda activate mini-rag-app
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create your environment file:

```bash
cp .env.example .env
```

Configure the required values in `.env`, including your MongoDB connection string and any API keys required by your configuration.

## Running the Application

Navigate to the `src` directory:

```bash
cd src
```

Start the FastAPI development server:

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 5000
```

The API will be available at:

```text
http://localhost:5000
```

Interactive API documentation:

```text
http://localhost:5000/docs
```

## Docker

The project includes Docker configuration under the `Docker/` directory.

Make sure Docker is running and configure the required environment variables before starting the containers.

## Project Structure

```text
mini-rag/
├── Docker/
├── src/
│   ├── Models/
│   ├── controllers/
│   ├── routes/
│   ├── assets/
│   └── main.py
├── requirements.txt
├── .env.example
└── README.md
```

## Data Processing Pipeline

The document processing workflow follows these main steps:

1. Upload a document to a project.
2. Register the uploaded file as an asset.
3. Retrieve the file content using the appropriate loader.
4. Split the extracted content into smaller text chunks.
5. Store the chunks in MongoDB with their metadata, order, project ID, and asset ID.

These processed chunks can then be used as the foundation for the retrieval stage of a RAG pipeline.

## Future Improvements

- Implement semantic search using vector embeddings.
- Integrate a vector database for efficient similarity search.
- Build the complete retrieval and question-answering workflow.
- Improve document processing and retrieval capabilities.

## License

This project is licensed under the MIT License.