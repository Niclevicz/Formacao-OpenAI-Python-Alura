import openai
from dotenv import load_dotenv
import os

load_dotenv()

client = openai.Client(
    api_key=os.getenv("OPENAI_API_KEY"),
    organization=os.getenv("OPENAI_ORGANIZATION"),
    project=os.getenv("OPENAI_PROJECT_ID") 
)

REFINED_MODEL = "ft:gpt-3.5-turbo-1106:personal::BpdyUGL0"
GPT_3_5_MODEL = "gpt-3.5-turbo"
MODELO_GPT_4 = "gpt-4-1106-preview"
MODELO_EMBEDDING = "text-embedding-3-small"
STATUS_COMPLETED = "completed"
STATUS_FAILED = "failed"

def load(file_name):
    try:
        with open(file_name, "r") as file:
            data = file.read()
            return data
    except IOError as e: 
        print(f"Erro no carregamento do arquivo: {e}")
        
def save(file_name, content):
    try:
        with open(file_name, "w", encoding = "utf-8") as file:
            file.write(content)
    except IOError as e: 
        print(f"Erro ao salvar arquivo: {e}")