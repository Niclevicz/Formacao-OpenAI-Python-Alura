from openai import OpenAI
from tools import *
from dotenv import load_dotenv
import os

load_dotenv()

client= OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def generate_test_scenario(use_case, document, dictionary_files, assistant, thread, file_ids=None, model=MODELO_GPT_4):
    
    html_key = next((k for k in dictionary_files if k.lower() == f"{document}.html"), None)
    css_key = next((k for k in dictionary_files if k.lower() == f"{document}.css"), None)
    js_key = next((k for k in dictionary_files if k.lower() == f"{document}.js"), None)
    
    if not html_key or not css_key or not js_key:
        print("⚠️ Arquivos HTML, CSS ou JS não encontrados. Script de teste não será gerado.")
        return "Script de teste não gerado: arquivos necessários ausentes."

    question = f"""
        Você é um especialista em desenvolver cenários de teste para validar uma aplicação web, quanto sua navegação.
        Para isso, considere o caso de uso destacado em: {use_case}.
        
        Além disso, você também deve utilizar os documentos enviados pelo usuário para elaboração do teste.
        Consulte os documentos internos buscando: {dictionary_files.get(html_key)}, {dictionary_files.get(css_key)} e {dictionary_files.get(js_key)} para
        garantir o uso adequado dos componentes que irão compor o teste.
   
        Seu caso de teste deve fornecer dados suficientes para validar uma aplicação HTML, CSS e JS e para que
        possa ser implementado usando Python e Selenium.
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