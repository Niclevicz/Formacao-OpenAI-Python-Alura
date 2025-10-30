from openai import OpenAI
from helper_models import MODEL_GPT
from dotenv import load_dotenv
from ai_map import tools_map, my_tools
import os
import google.generativeai as genai
import json

load_dotenv()

class Assistant:
    #def evaluate_result(self, evaluated_result, question):
        #CHAVE_API_GEMINI = os.getenv("GEMINI_API_KEY")
        #genai.configure(api_key=CHAVE_API_GEMINI)
        #prompt_system = "Você é um avaliador de respostas da área de computação. Seu objetivo é verificar se códigos ou sugestões estão corretas e indicar, de forma estruturada, os erros e oportunidades de melhoria. Dê um parecer da qualidade da solução."
        #llm = genai.GenerativeModel(
            #model_name = 'gemini-1.5-pro',
            #system_instruction = prompt_system
        #)
        #response = llm.generate_content(f"{evaluated_result} . Pergunta: {question}")
        
        #return response.text
    
    def __init__(self, name, instructions, eh_tool = False):
        API_KEY = os.getenv("OPENAI_API_KEY")
        self.client = OpenAI(api_key=API_KEY)
        
        self.name = name
        self.instructions = instructions
        
        self.thread = None
        self.file = None
        
        self._create_agents(eh_tool)
        
    def build_complete_response(self, message_list):  
        completed_response = []
        messages_response = self.client.beta.threads.messages.list(
                thread_id = self.thread.id
        )
            
        for message_one in messages_response.data[0].content:
            if hasattr(message_one, "text") and message_one.text:
                completed_response.append(message_one.text.value)
                annotations = getattr(message_one.text, "annotations", None)
                    
                if annotations:
                    response_file_path = getattr(annotations[0], "file_path", None)
                    if response_file_path:
                        file_id = getattr(response_file_path, "file_id", None)
                        binary_content = self.client.files.content(file_id)
                        completed_response.append(f"\n\nCódigo Gerado\n\n{binary_content.text}")
                            
        return "".join(completed_response)
        
    def to_ask(self, question, file_path = None, continuing_conversation= False):
        self._thread_create(question = question, file_path = file_path)
        completed_response = ""
        tools_response = []
        
        if continuing_conversation and self.thread:
            self.client.beta.threads.messages.create(
                thread_id = self.thread.id,
                role = "user",
                content = question
            )
        
        run = self.client.beta.threads.runs.create_and_poll(
            thread_id = self.thread.id,
            assistant_id = self.agent.id
        )
        
        if run.status == "requires_action":
            for one_tool in run.required_action.submit_tool_outputs.tool_calls:
                print(f"Uma ferramenta chamada: {one_tool.function.name}")
                arguments = json.loads(one_tool.function.arguments)
                response_one_tool = {
                    "tool_call_id": one_tool.id,
                    "output": tools_map[one_tool.function.name](arguments)
                }
                tools_response.append(response_one_tool)
                
            if tools_response:
                try:
                    run = self.client.beta.threads.runs.submit_tool_outputs_and_poll(
                        thread_id=self.thread.id,
                        run_id=run.id,
                        tool_outputs=tools_response
                    )
                    print("Tool outputs submittrd successfully.")
                except Exception as e:
                    print("Failed to submit tool outputs:", e)
                else:
                    print("No tools outputs to submit.")
                    
        if run.status == "completed":
            messages_list = self.client.beta.threads.messages.list(
                thread_id=self.thread.id
            )
            
            completed_response += self.build_complete_response(messages_list)
            
        return completed_response
    
    def associate_file(self, file_path):
        if self.file is None:
            self.file = self.client.files.create(
                file = open(file_path, "rb"),
                purpose="assistants"
            )
    
    def _create_agents(self, eh_tool = False):
        agent_tools = my_tools if not eh_tool else [{"type":"code_interpreter"}]
        
        self.agent = self.client.beta.assistants.create(
            name = self.name,
            instructions = self.instructions,
            model = MODEL_GPT,
            tools = agent_tools,
            tool_resources ={
                "code_interpreter": {
                    "file_ids": []
                }
            }
        )
        
    def _thread_create(self, question, file_path):
        if self.thread is None:
            self.associate_file(file_path)
            self.thread = self.client.beta.threads.create(
                messages = [
                    {
                        "role":"user",
                        "content": question,
                        "attachments": [
                            {
                                "file_id": self.file.id,
                                "tools": [{"type":"code_interpreter"}]
                            }
                        ]
                    }
                ]
            )
           
    def delete_agent(self):
        if self.agent:
            self.client.beta.assistants.delete(self.agent.id)
            self.agent = None
            self._delete_thread()
            self._delete_file()
    
    def _delete_thread(self):
      if self.thread:
          self.client.beta.threads.delete(self.thread.id)
          self.thread = None

    def _delete_file(self):
      if self.file:
          self.client.files.delete(self.file.id)
          self.file = None 