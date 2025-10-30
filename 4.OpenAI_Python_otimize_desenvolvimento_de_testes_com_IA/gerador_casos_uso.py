from openai import OpenAI
from tools import *
from dotenv import load_dotenv
import os

load_dotenv()

client= OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def generate_use_case(prompt, assistant, thread, dictionary_files=None, file_ids=None, model=MODELO_GPT_4):
    if dictionary_files is None:
        raise ValueError("dictionary_files não pode ser None")

    file_key = next((k for k in dictionary_files if k.lower() == "exemplos_caso_uso.txt"), None)
    
    question = f"""Gere um caso de uso para: {prompt}. 
        Para isso, busque nos arquivos associados a você o conteúdo # Exemplos de Caso de Uso
        (no arquivo {dictionary_files.get(file_key)})

        Adote o formato de saída abaixo.

        # Formato de Saída

        *Nome da Persona*, em *contexto do app*, precisa realizar *tarefa no app* no aplicativo. Logo, *Beneficio Esperado*, para isso ela *descrição detalhada da tarefa realizada*.
               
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