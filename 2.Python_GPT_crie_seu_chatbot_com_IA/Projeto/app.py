from flask import Flask,render_template, request, Response
from openai import OpenAI
from dotenv import load_dotenv
import os
from time import sleep
from helpers import *
from selecionar_persona import *
from selecionar_documento import *
from assistente_ecomart import *
from vision_ecomart import analisar_imagem
import uuid
import json

load_dotenv()

cliente = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
modelo = "gpt-4o"

app = Flask(__name__)
app.secret_key = 'alura'

assistente = pegar_json()
thread_id = assistente["thread_id"]
assistente_id = assistente["assistant_id"]
file_ids = assistente["file_ids"]

STATUS_COMPLETED = "completed"
STATUS_REQUIRES_ACTION = "requires_action"

caminho_imagem_enviada = None
UPLOAD_FOLDER = 'dados'

def bot(prompt):
    global caminho_imagem_enviada
    maximo_tentativas = 1
    repeticao = 0
    
    while True:
        try:
            personalidade = personas[selecionar_persona(prompt)]
            
            resposta_vision = ""
            if caminho_imagem_enviada != None:
                resposta_vision = analisar_imagem(caminho_imagem_enviada)
                resposta_vision+= ". Na resposta final, apresente detalhes da descrição da imagem."
                os.remove(caminho_imagem_enviada)
                caminho_imagem_enviada = None
                
            cliente.beta.threads.messages.create(
                thread_id=thread_id,
                role = "user",
                content = f"""
                Você é um assistente da EcoMart. Seja claro, educado e objetivo. 
                Se houver análise de imagem, considere-a antes de responder ao cliente. 
                No fim, oriente o cliente sobre o que fazer.

                {resposta_vision}

                Mensagem do cliente: {prompt}
                """
            )
            
            run = cliente.beta.threads.runs.create(
                thread_id=thread_id,
                assistant_id=assistente_id
            )
            
            while run.status != STATUS_COMPLETED:
                run = cliente.beta.threads.runs.retrieve(
                    thread_id=thread_id,
                    run_id=run.id
            )
                print(f"Status:{run.status}")
                
                if run.status == STATUS_REQUIRES_ACTION:
                    tools_acionadas = run.required_action.submit_tool_outputs.tool_calls
                    resposta_tools_acionadas = []
                    for uma_tools in tools_acionadas:
                        nome_funcao = uma_tools.function.name
                        funcao_escolhida = minhas_funcoes[nome_funcao]
                        argumentos = json.loads(uma_tools.function.arguments)
                        print(argumentos)
                        resposta_funcao = funcao_escolhida(argumentos)
                        
                        resposta_tools_acionadas.append({
                            "tool_call_id": uma_tools.id,
                            "output": resposta_funcao
                        })
                    
                        run = cliente.beta.threads.runs.submit_tool_outputs(
                                thread_id=thread_id,
                                run_id = run.id,
                                tool_outputs=resposta_tools_acionadas
                        )
                        
                mensagens = cliente.beta.threads.messages.list(thread_id=thread_id).data
                for m in mensagens:
                    if m.role == "assistant":
                     return m.content[0].text.value

        except Exception as erro:
                repeticao += 1
                if repeticao >= maximo_tentativas:
                        return "Erro no GPT: %s" % erro
                print('Erro de comunicação com OpenAI:', erro)
                sleep(1)

@app.route('/upload_imagem', methods=['POST'])
def upload_imagem():
    global caminho_imagem_enviada
    if 'imagem' in request.files:
        imagem_enviada = request.files['imagem']
    
        nome_arquivo = str(uuid.uuid4()) + os.path.splitext(imagem_enviada.filename)[1]
        caminho_arquivo = os.path.join(UPLOAD_FOLDER, nome_arquivo)
        imagem_enviada.save(caminho_arquivo)
        caminho_imagem_enviada = caminho_arquivo 
      
        return 'Imagem recebida com sucesso!', 200
    return 'Nenhum arquivo foi enviado', 400

@app.route("/chat", methods=["POST"])
def chat():
    prompt = request.json["msg"]
    resposta = bot(prompt)
    
    return resposta


@app.route("/")
def home():
    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug = True)












#Como os assistentes funcionam diferente das completions — inclusive, estão separados no Playground —, vamos refatorar o código, 
#garantindo que teremos uma abordagem distinta, usando os nossos assistentes.
#No interior do método def bot(prompt), vamos remover três linhas: a persona, o documento e o contexto, que já estão associados ao assistente nesse momento. Em seguida, 
#vamos remover também todo o conteúdo que temos da linha prompt_do_sistema = f""" até a linha return response, localizada no interior do try. O resultado pode ser consultado abaixo.

    #personalidade = personas[selecionar_persona(prompt)]
    #contexto = selecionar_contexto(prompt)
    #documento_selecionado =  selecionar_contexto(contexto)

            #prompt_do_sistema = f"""
            #Você é um chatbot de atendimento a clientes de um e-commerce. 
            #Você não deve responder perguntas que não sejam dados do e-commerce informado!
            #Você deve gerar respostas utilizando o contexto abaixo.
            #Você deve adotar a persona abaixo.
            
            # Contexto
            #{documento_selecionado}
            
            # Persona
            #{personalidade}
            #"""
            #response = cliente.chat.completions.create(
                #messages=[
                        #{
                                #"role": "system",
                                #"content": prompt_do_sistema
                        #},
                        #{
                                #"role": "user",
                                #"content": prompt
                        #}
                #],
                #temperature=1,
                #max_tokens=256,
                #top_p=1,
                #frequency_penalty=0,
                #presence_penalty=0,
                #model = modelo)
            #return response