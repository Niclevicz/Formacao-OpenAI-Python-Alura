from openai import OpenAI
from tools import *
from dotenv import load_dotenv
from criador_usuarios_teste import *
import os

load_dotenv()

client= OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def generate_test_script(test_scenario, document, dictionary_files, assistant, thread, file_ids=None, model=MODELO_GPT_4):
    test_user = create_test_users(test_scenario=test_scenario)
    print("\nUsuários Gerados com o modo JSON:\n", test_user)
    
    html_key = next((k for k in dictionary_files if k.lower() == f"{document}.html"), None)
    css_key = next((k for k in dictionary_files if k.lower() == f"{document}.css"), None)
    js_key = next((k for k in dictionary_files if k.lower() == f"{document}.js"), None)
    
    if not html_key or not css_key or not js_key:
        print("⚠️ Arquivos HTML, CSS ou JS não encontrados. Cenário de teste não será gerado.")
        return "Cenário de teste não gerado: arquivos necessários ausentes."
    
    question= f"""
    
    Você é um especialista em gerar scripts de teste para elaboração de casos de uso e cenários de teste.
    
    Seu cenário de teste deve fornecer um script em Selenium e deve utilizar o chromium como driver para isso
    Além disso, seu código deve ser escrito em Python e deve utilizar apenas as bibliotecas em destaque.
    Dando uma pausar de 3 segundos antes de fechar o script.

    # Bibliotecas

    from selenium import webdriver
    from selenium.webdriver.common.by import By
    from selenium.webdriver.chrome.options import Options
    from selenium.webdriver.chrome.service import Service
    import time
    
    # Arquivos que farão parte do teste

    Consulte nos arquivos internos os documentos: {dictionary_files.get(html_key)}, {dictionary_files.get(css_key)}  e {dictionary_files.get(js_key)}
    Além disso, considere o {test_scenario} para elaborar o teste em selenium.
    Considere também inserir quatro (4) casos de teste, utilizando os resultados de {test_user}. Faça as iterações em um laço de repetição, mostrando ao final "Aprovado" se o teste deveria logar e logou ou deveria falhar e falhou.
    
    # Saída
    Apenas um script em python com comentários em português para auxiliar a pessoa desenvolvedora
   
    """
    
    attachments = []
    if file_ids:
        for one_file_id in file_ids:
            attachments.append({"file_id": one_file_id, "tools": [{"type": "file_search"}]})
    
    client.beta.threads.messages.create(
        thread_id = thread.id,
        role = "user",
        content = question,
        attachments = attachments
    )
                
    run = client.beta.threads.runs.create(
        thread_id = thread.id,
        assistant_id = assistant.id,
        model = model
    )
    
    ran = client.beta.threads.runs.retrieve(
        thread_id = thread.id,
        run_id = run.id
    )
    
    while ran.status != STATUS_COMPLETED:
        ran = client.beta.threads.runs.retrieve(
            thread_id = thread.id,
            run_id = run.id
        )
                
        if ran.status == STATUS_FAILED:
            raise Exception("OpenAI Falhou!") 
        
    messages = client.beta.threads.messages.list(
        thread_id = thread.id
    )     
    
    return messages.data[0].content[0].text.value