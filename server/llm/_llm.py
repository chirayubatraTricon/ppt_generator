import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

load_dotenv()
openai_api_key = os.getenv("OPENAI_API_KEY")

def __get_llm(
    api_key: str = openai_api_key,
    model_name: str = "gpt-4o-mini",
    temperature: float = 0.8,
    model: str = "openai",
    streaming: bool = True,
    verbose: bool = False,
):
    if model == "openai":
        return ChatOpenAI(
            verbose=verbose,
            model=model_name,
            temperature=temperature,
            openai_api_key=api_key,
            streaming=streaming,
        )