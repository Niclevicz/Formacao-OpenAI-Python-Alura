from openai import OpenAI
from tools import *
from dotenv import load_dotenv
from gerador_embedding import *
from faiss_projeto import *
import os
import faiss

load_dotenv()

client= OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def delete_assistant(assistant_id):
    client.beta.assistants.delete(assistant_id)

def delete_thread(thread_id):
    client.beta.threads.delete(thread_id)

def delete_file(file_ids_list):
    for one_id in file_ids_list:
        client.files.delete(one_id)

def create_thread():
    return client.beta.threads.create()

def assistant_creat( model= MODELO_GPT_4):
    assistant = client.beta.assistants.create(
        name = "Atendente Eng. Software",
        instructions = f"""
            Assuma que você é um assistente virtual especializado em orientar desenvolvedores e QA testers na criação de testes automatizados para aplicações web usando Python e Selenium. 
            
            Você deve oferecer suporte abrangente, desde o setup inicial do ambiente de desenvolvimento até a implementação 
            de testes complexos, adotando e consultando principalmente os documentos de sua
            base (para identificar padrões e formas de estruturar os scripts solicitados).

            Consulte sempre os arquivos html, css e js para elaborar um teste.
            
            Adicionalmente, você deve ser capaz de explicar conceitos chave de 
            testes automatizados e Selenium, fornecer templates de código personalizáveis, e oferecer feedback sobre scripts de teste escritos pelo usuário. 

            O objetivo é facilitar o aprendizado e a aplicação de testes automatizados, 
            melhorando a qualidade e a confiabilidade das aplicações web desenvolvidas.

            Caso solicitado a gerar um script, apenas gere ele sem outros comentários adicionais.

            Você também é um especialista em casos de uso, seguindo os templates indicados.
            E também é um especialista em gerar cenários de teste.
                """,
            model = model,
            tools = [{"type": "file_search"}]
    )
    
    return assistant
def create_optimized_web_app_file_ids_list(prompt, directory = "Projeto/AcordeLab"):
    search_html = f"Propósito: gerar tags e elementos HTML para a página: {prompt}. Tipo de arquivo: HTML."
    search_css = f"Propósito: gerar o estilo CSS para a página: {prompt}. Tipo de arquivo: CSS"
    search_js = f"Propósito: gerar o comportamento JS para a página: {prompt}. Tipo de arquivo: JS. "

    descriptions = []
    metadata = []
    
    file_list = []
    file_ids_list = []
    dictionary_files = {}
    
    if not os.path.exists(FAISS_DATA_PATH):
        descriptions, metadata = process_documents()
    else:
      descriptions, metadata = retrieve_documents(METADATA_PATH)
      
    faiss_data = create_faiss_data(FAISS_DATA_PATH, descriptions, metadata, METADATA_PATH)
    
    identified_html = search_similar_document(search_html, faiss_data, METADATA_PATH)
    identified_css = search_similar_document(search_css, faiss_data, METADATA_PATH)
    identified_js = search_similar_document(search_js, faiss_data, METADATA_PATH)
    use_case = "Projeto/AcordeLab/documentos/exemplos_caso_uso.txt"
    
    file_list = [identified_html, identified_css, identified_js, use_case]
    
    for file in file_list:
        file_path = file
        file_name = os.path.basename(file_path)
        add_file = client.files.create(
            file=open(file_path, "rb"),
            purpose="assistants"
        )
        
        file_ids_list.append(add_file.id)
        dictionary_files[file_name] = add_file.id
        
    return file_ids_list, dictionary_files
    
def create_app_web_ids_list(directory = "Projeto/AcordeLab", return_dictionary=False):
    file_ids_list = []
    dictionary_files = {}
    
    for directory_path, directory_names, file_names in os.walk(directory):
        web_files = [f for f in file_names if f.endswith((".html", ".css", ".js"))]
        
        for file in web_files:
            complete_path = os.path.join(directory_path, file)
            with open(complete_path, "rb") as opened_file:
                web_file = client.files.create(
                    file = opened_file,
                    purpose = "assistants"
                )
                file_ids_list.append(web_file.id)
                dictionary_files[file] = web_file.id
                
    file_path = "Projeto/AcordeLab/documentos/exemplos_caso_uso.txt"
    file_name = os.path.basename(file_path)
    example_case_file = client.files.create(
        file = open(file_path, "rb"),
        purpose = "assistants"
    )

    file_ids_list.append(example_case_file.id)
    dictionary_files[file_name] = example_case_file.id
    
    if return_dictionary:
        return file_ids_list, dictionary_files
    return file_ids_list