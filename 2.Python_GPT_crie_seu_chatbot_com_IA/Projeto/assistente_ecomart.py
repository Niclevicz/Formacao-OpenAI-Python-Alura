from openai import OpenAI
from dotenv import load_dotenv
import os
from time import sleep
from helpers import *
from selecionar_persona import *
import json
from tools_ecomart import *

load_dotenv()

cliente = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
modelo = "gpt-4o"
contexto = carrega("dados/ecomart.txt")

def criar_listas_ids():
    lista_ids_arquivos = []
    
    file_dados = cliente.files.create(
        file=open("dados/dados_ecomart.txt", "rb"),
        purpose="assistants"
    )
    lista_ids_arquivos.append(file_dados.id)
    
    file_politicas = cliente.files.create(
        file=open("dados/politicas_ecomart.txt", "rb"),
        purpose="assistants"
    )
    lista_ids_arquivos.append(file_politicas.id)

    file_produtos = cliente.files.create(
        file=open("dados/produtos_ecomart.txt", "rb"),
        purpose="assistants"
    )
    
    lista_ids_arquivos.append(file_produtos.id)
    
    return lista_ids_arquivos

def pegar_json():
    filename = "assistente.json"
    
    if not os.path.exists(filename):
        thread_id =  criar_thread()
        file_id_list = criar_listas_ids()
        assistant_id = criar_assistente()
        data = {
            "assistant_id": assistant_id.id,
            "thread_id": thread_id.id,
            "file_ids": file_id_list
        }
        
        with open(filename, "w", encoding = "utf-8") as file:
            json.dump(data, file, ensure_ascii = False, indent=4)
        print("Arquivo 'Assiatentes.json' criado com sucesso")

    try:
        with open(filename, "r", encoding="utf-8") as file:
            data = json.load(file)
            return data
    except FileNotFoundError:
        print("Arquivo 'assistentes.json' não encontrado.")
        
def criar_thread():
    return cliente.beta.threads.create()
    
    
def criar_assistente():
    assistente = cliente.beta.assistants.create(
        name="Atendente EcoMart",
        instructions = f"""
                Você é um chatbot de atendimento a clientes de um e-commerce. 
                Você não deve responder perguntas que não sejam dados do ecommerce informado!
                Além disso, acesse os arquivos associados a você e a thread para responder as perguntas.
        """,
        model = modelo,
        tools = minhas_tools,
    )
    return assistente




















#Para que possamos fazer a integração com o chatbot, vamos remover o texto do assistente, encapsulando a criação dele em dois métodos distintos. Todo o conteúdo que vimos sobre como o assistente funciona desacoplado do chatbot será transferido para o bot principal.
#thread = cliente.beta.threads.create(
    #messages=[
        #{
            #"role": "user",
            #"content": "Liste os produtos"
        #}
    #]
#)

#cliente.beta.threads.messages.create(
    #thread_id=thread.id,
    #role = "user",
    #content= "da categoria moda sustentável"
#)

#run = cliente.beta.threads.runs.create(
    #thread_id=thread.id,
    #assistant_id=assistente.id
#)

#while run.status !="completed":
    #run = cliente.beta.threads.runs.retrieve(
        #thread_id=thread.id,
        #run_id=run.id
    #)
    
#historico = cliente.beta.threads.messages.list(thread_id=thread.id).data

#for mensagem in historico:
    #print(f"role: {mensagem.role}\nConteúdo: {mensagem.content[0].text.value}")