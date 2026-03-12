from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from llm import generate_text
from typing import Optional

app = FastAPI(
    title="HumanWrite API",
    description="AI-powered humanized writing generator",
    version="1.0.0"
)

# ==============================
# 🔹 CORS Configuration
# ==============================
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Change in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ==============================
# 🔹 Request & Response Models
# ==============================

class PromptRequest(BaseModel):
    prompt: str = Field(..., min_length=1, max_length=5000)
    style: str = Field(..., min_length=1)
    humanize: bool = False
    grammar: bool = False
    ai_soften: bool = False


class PromptResponse(BaseModel):
    output: str


# ==============================
# 🔹 Health Check Endpoint
# ==============================

@app.get("/health")
async def health_check():
    return {"status": "HumanWrite API is running"}


# ==============================
# 🔹 Generate Endpoint
# ==============================

@app.post("/generate", response_model=PromptResponse)
async def generate(req: PromptRequest):
    """
    Generate enhanced human-like text based on user input.
    """

    try:
        result = generate_text(
            prompt=req.prompt,
            style=req.style,
            humanize=req.humanize,
            grammar=req.grammar,
            ai_soften=req.ai_soften
        )

        return {"output": result}

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail="Text generation failed"
        )

