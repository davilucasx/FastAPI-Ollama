
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
import httpx
import repository

router = APIRouter(
    prefix="/llm",
    tags=["llm"],
)

class Question(BaseModel):
    prompt: str


@router.post("/ask")
async def ask_question(question: Question):
    products = repository.get_all_products()
    try:
        async with httpx.AsyncClient(timeout=120) as client:
            response = await client.post(
                "http://localhost:11434/api/chat",
                json={
                    "model": "qwen2.5:3b",
                    "messages": [
                        {
                            "role": "system",
                            "content": (
                            "Você é um assistente especializado em gerenciamento de produtos. "
                            "Responda em português brasileiro, com clareza e objetividade. "
                            "Utilize os dados abaixo para responder às perguntas sobre produtos. "
                            "Não invente informações que não estejam nos dados. "
                            f"Produtos cadastrados no banco de dados: {products}."
                            )
                        },
                        {
                            "role": "user",
                            "content": question.prompt
                        }
                    ],
                    "stream": False,
                    "options": {
                        "temperature": 0.3
                    }
                },
            )

            response.raise_for_status()

            data = response.json()

            return {
                "answer": data["message"]["content"]
            }

    except httpx.ConnectError:
        raise HTTPException(
            status_code=503,
            detail="Não foi possível conectar ao Ollama."
        )

    except httpx.TimeoutException:
        raise HTTPException(
            status_code=504,
            detail="O Ollama demorou demais para responder."
        )

    except httpx.HTTPStatusError:
        raise HTTPException(
            status_code=502,
            detail="O serviço Ollama retornou um erro."
        )
