from dotenv import load_dotenv
from fastapi import FastAPI
from openai import OpenAI
from pydantic import BaseModel

from language import Language


load_dotenv()


app = FastAPI()
openai = OpenAI()


class TranslationRequest(BaseModel):
    text: str
    target_language: Language


@app.post("/translate")
async def translate(request: TranslationRequest):
    response = openai.responses.create(
        model="gpt-5-nano",
        instructions=f"Translate the following text to {request.target_language.value}.",
        input=request.text,
    )
    return {"translation": response.output_text}
