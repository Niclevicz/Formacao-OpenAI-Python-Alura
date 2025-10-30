from openai import OpenAI
from tools import *
from dotenv import load_dotenv
import os

load_dotenv()

client= OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def create_test_users(test_scenario, model=MODELO_GPT_4):
    login_data = load("Projeto/AcordeLab/documentos/acorde_lab.txt")
    
    prompt_system = f"""
    Você deve gerar um conjunto de dados de teste em formato JSON que serão utilizados com Selenium e Python para simular e aprovar a navegabilidade de uma aplicação.
    
    Para o caso de teste que deve ser "Aprovado", utilize os dados de autenticação corretos fornecidos abaixo: 
    
    {login_data}
    
    Gere quatro casos distintos de teste, com apenas um deles resultando em 'Aprovado'.
    Lembre-se de que os dados gerados devem ser em formato JSON válido.
    
    Inclua explicitamente na sua resposta o formato JSON esperado para os casos de teste.
    """
    
    response = client.chat.completions.create(
        model = model,
        response_format={"type": "json_object"},
        messages = [
            {"role": "system", "content": "Você é um assistente útil projetado para gerar saídas em formato JSON." + prompt_system},
            {"role": "user", "content": test_scenario}            
        ]
    )
    
    return response.choices[0].message.content