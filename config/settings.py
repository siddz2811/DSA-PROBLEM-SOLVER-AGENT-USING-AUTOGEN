import os
from dotenv import load_dotenv
from config.constant import MODEL
from autogen_ext.models.openai import OpenAIChatCompletionClient

load_dotenv()
api_key = os.getenv('AUTOGEN_KEY')

def get_model_client():
    model_client= OpenAIChatCompletionClient(
    base_url="https://openrouter.ai/api/v1",
    model=MODEL,
    api_key = api_key,
    model_info={
        "family":'openrouter',
        "vision" :False,
        "function_calling":True,
        "json_output": True,
        "structured_output": True
    }
)
    return model_client