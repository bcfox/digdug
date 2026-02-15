from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
import anthropic
import os
from datetime import datetime
import traceback
from dotenv import load_dotenv
from pathlib import Path
from routers import stocks

# Load environment variables from .env file
# Use explicit path so it works regardless of working directory
ENV_PATH = Path(__file__).resolve().parent / '.env'
load_dotenv(dotenv_path=ENV_PATH)

app = FastAPI(title="AI Chat API")

# Include routers
app.include_router(stocks.router)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:4200"],  # Angular default dev server
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Pydantic models
class Message(BaseModel):
    role: str
    content: str
    timestamp: Optional[str] = None

class ChatRequest(BaseModel):
    messages: List[Message]
    model: Optional[str] = "claude-sonnet-4-5-20250929"
    max_tokens: Optional[int] = 1024

class ChatResponse(BaseModel):
    message: Message
    usage: Optional[dict] = None

#api_key = os.environ.get("ANTHROPIC_API_KEY")
api_key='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'
print(f"Starting up {api_key}")

# Initialize Anthropic client
# You'll need to set ANTHROPIC_API_KEY environment variable
client = anthropic.Anthropic(api_key=api_key)

@app.get("/")
async def root():
    return {"message": "AI Chat API is running"}

@app.get("/health")
async def health_check():
    return {"status": "healthy", "timestamp": datetime.now().isoformat()}

@app.post("/api/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    """
    Send a chat message and get AI response
    """
    try:
        # Convert messages to Anthropic format
        api_messages = [
            {"role": msg.role, "content": msg.content}
            for msg in request.messages
        ]
        
        # Call Anthropic API
        response = client.messages.create(
            model=request.model,
            max_tokens=request.max_tokens,
            messages=api_messages
        )
        
        # Extract response text
        response_text = ""
        for block in response.content:
            if block.type == "text":
                response_text += block.text
        
        # Create response message
        response_message = Message(
            role="assistant",
            content=response_text,
            timestamp=datetime.now().isoformat()
        )
        
        # Return response with usage info
        return ChatResponse(
            message=response_message,
            usage={
                "input_tokens": response.usage.input_tokens,
                "output_tokens": response.usage.output_tokens
            }
        )
        
    except anthropic.APIError as e:
        print(f"\n{'='*80}")
        print(f"ANTHROPIC API ERROR:")
        print(f"{'='*80}")
        traceback.print_exc()
        print(f"{'='*80}\n")
        raise HTTPException(status_code=500, detail=f"API Error: {str(e)}")
    except Exception as e:
        print(f"\n{'='*80}")
        print(f"UNEXPECTED ERROR:")
        print(f"{'='*80}")
        traceback.print_exc()
        print(f"{'='*80}\n")
        raise HTTPException(status_code=500, detail=f"Error: {str(e)}")

@app.get("/api/models")
async def get_models():
    """
    Get available AI models
    """
    return {
        "models": [
            {
                "id": "claude-sonnet-4-5-20250929",
                "name": "Claude Sonnet 4.5",
                "description": "Smart, efficient model for everyday use"
            },
            {
                "id": "claude-opus-4-5-20251101",
                "name": "Claude Opus 4.5",
                "description": "Most capable model for complex tasks"
            },
            {
                "id": "claude-haiku-4-5-20251001",
                "name": "Claude Haiku 4.5",
                "description": "Fast and efficient for simple tasks"
            }
        ]
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
