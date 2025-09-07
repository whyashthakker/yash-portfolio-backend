# Yash Thakker Portfolio Backend

A FastAPI-based backend service that provides AI-powered responses to queries about Yash Thakker's professional background.

## Features

- Simple REST API with FastAPI
- OpenAI GPT-4 integration for intelligent responses
- Docker support for easy deployment
- Comprehensive knowledge base about Yash's background

## Setup

1. Clone the repository
2. Create a `.env` file based on `.env.example` and add your OpenAI API key
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Running the Application

### Local Development
```bash
uvicorn main:app --reload --port 8000
```

### Using Docker
```bash
docker-compose up --build
```

## API Endpoints

- `GET /`: Home page with API information and usage examples
- `POST /query`: Submit a question about Yash's background
  ```json
  {
    "question": "What is Yash's experience in AI education?"
  }
  ```

## Environment Variables

- `OPENAI_API_KEY`: Your OpenAI API key

## Note

Make sure to set up your OpenAI API key in the environment variables before running the application.
