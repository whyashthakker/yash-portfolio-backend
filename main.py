from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from openai import OpenAI
import os
from dotenv import load_dotenv
from knowledge_base import get_context

# Load environment variables
load_dotenv()

# Initialize FastAPI app
app = FastAPI(
    title="Yash Thakker Portfolio API",
    description="API to query information about Yash Thakker's professional background using AI",
    version="1.0.0"
)

# Initialize OpenAI client
client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY"),
    default_headers={"Content-Type": "application/json"}
)

class Query(BaseModel):
    question: str

@app.get("/")
async def root():
    return {
        "message": "Welcome to Yash Thakker's Portfolio API",
        "endpoints": {
            "/query": {
                "method": "POST",
                "description": "Send a question about Yash Thakker's background",
                "body": {
                    "question": "string (your question here)"
                }
            }
        },
        "example": {
            "question": "What is Yash's experience in AI education?"
        }
    }

@app.post("/query")
async def query_info(query: Query):
    try:
        # Get the context
        context = get_context()
        
        # Prepare the prompt
        prompt = f"""Based on the following context, please answer the question. 
        Keep the answer concise and relevant.
        
        Context: {context}
        
        Question: {query.question}
        """
        
        # Call OpenAI API
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are a helpful assistant that provides accurate information about Yash Thakker based on the given context."},
                {"role": "user", "content": prompt}
            ]
        )
        
        return {
            "question": query.question,
            "answer": response.choices[0].message.content
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
