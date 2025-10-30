from openai import OpenAI
from tools import *
from dotenv import load_dotenv
import os
import json

load_dotenv()

client= OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def generate_embedding(text, model=MODELO_EMBEDDING):
    return client.embeddings.create(
        input= text, 
        model = model 
    ).data[0].embedding
    
def generate_meta_description(document, file_name, model=MODELO_GPT_4):
    prompt_system = f""""
        Analise o documento fornecido e gere um resumo conciso do seu conteúdo. 
        O documento pode ser uma página web com HTML, CSS, e JavaScript, detalhando 
        aspectos como design, funcionalidades interativas e informações específicas,
        ou um arquivo de texto com orientações e exemplos. O resumo deve capturar 
        os elementos centrais e o propósito do documento, destacando 
        características chave e tecnologias utilizadas. Este resumo será usado 
        para criar um embedding, otimizando a recuperação do documento em um 
        banco de dados vetorial.

        Sua meta-descrição deve incluir:

        - Nome do Arquivo: {file_name}
        - Propósito do Arquivo: Enfatise a ação principal do usuário do arquivo de acordo com o conteúdo. Não mencione outros tipos de linguagem a não ser a utilizada para escrever o documento. Disponível no arquivo {file_name}.
        - Tipo de Arquivo: HTML, CSS ou JS (escolha com base na linguagem usada)
        
        Como saída gere apenas a meta-descrição que será utilizada para gerar embeddings.
    """

    prompt_user = f"Gere uma meta-descrição para o documento: {document}"
    
    response = client.chat.completions.create(
        model = model,
        messages = [
            {"role": "system", "content": prompt_system},
            {"role": "user", "content": prompt_user}
        ],
        temperature=0.5
    )
    
    return response.choices[0].message.content

def retrieve_documents(metadata_path):
    json_string = load(metadata_path)
    json_metadata = json.loads(json_string)
    
    descriptions = []
    metadata = []
    
    for object in json_metadata:
        descriptions.append(object["meta_descricao"])
        metadata.append(object)
        
    return descriptions, metadata  

def process_documents(documents_directory="Projeto/AcordeLab"):
    print("Processamento documentos...")

    allowed_extensions = ('.html', '.css', '.js')
    metadata = []
    descriptions = []
    
    for dirpath, dirnames, filenames in os.walk(documents_directory):
        for file in filenames:
            if file.endswith(allowed_extensions):
                full_path = os.path.join(dirpath, file)
                with open(full_path, "r", encoding="utf-8") as read_file:
                    full_text = read_file.read()
                meta_description = generate_meta_description(document=full_text, file_name=file)
                metadata.append({"documento": file, "meta_descricao": meta_description, "caminho": full_path})
                descriptions.append(meta_description)
                
    return descriptions, metadata
        
