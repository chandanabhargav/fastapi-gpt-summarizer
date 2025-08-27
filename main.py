import os
import json 
from typing import Literal
from pydantic import BaseModel
from fastapi import FastAPI, HTTPException
from openai import OpenAI
import time 

client = OpenAI(api_key=os.getenv('OPENAI_API_KEY'))

app = FastAPI(title="Summarizer API", version="1.0")

class SummarizeRequest(BaseModel):
    text: str
    style: Literal["brief", "bullet-points", "meeting-notes"]

class SummarizeResponse(BaseModel):
    summary: str

def generate_summary(text: str, style: str, max_retries: int = 3) -> str:
    prompt = f"Summarize the following text in {style} style:\n\n{text}"

    for attempt in range(max_retries):
        try:
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[{"role": "user", "content": prompt}],
                response_format={
                    "type": "json_schema",
                    "json_schema": {
                        "name": "summary_schema",
                        "schema": {
                            "type": "object",
                            "properties": {"summary": {"type": "string"}},
                            "required": ["summary"]
                        }
                    }
                }
            )
            # Extract JSON
            content = response.choices[0].message.content
            data = json.loads(content)
            return data["summary"]

        except Exception as e:
            print(f"Retry {attempt+1} failed: {e}")
            time.sleep(1)

    raise HTTPException(status_code=500, detail="Failed to generate summary")

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/summarize", response_model=SummarizeResponse)
def summarize(request: SummarizeRequest):
    response = generate_summary(request.text, request.style)
    return SummarizeResponse(summary=response)