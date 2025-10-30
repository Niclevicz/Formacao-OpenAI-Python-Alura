from openai import OpenAI
from openai.types.beta.assistant import Assistant
from openai.types.beta.thread import Thread
from dotenv import load_dotenv
import os 
from abc import ABC, abstractmethod

class BaseAssistant(ABC):
    def __init__(self, name: str, instructions: str, file_path: str):
        load_dotenv()
        self.client: OpenAI = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))                                                      #cliente
        self.id_file: str = self.attach_file(file_path=file_path)                                                              #associar arquivos
        self.assistant: Assistant =self.assistant_create(name=name, instructions=instructions, file_id=self.id_file)           #criar assistentes
        self.thread: Thread = self.thread_create()                                                                             #criar thread
        
    @abstractmethod
    def generate_response(self):
        pass
        
    def attach_file (self, file_path: str):
        new_file = self.client.files.create(
            file=open(file_path, "rb"),
            purpose="assistants"
        )
        return new_file.id
    
    def assistant_create(self, name: str, instructions: str, model = "gpt-4o", file_id = ""):
        new_assistant = self.client.beta.assistants.create(
            name=name,
            instructions=instructions,
            model=model,
            tools=[
                {
                    "type": "code_interpreter"
                }
            ],
            tool_resources={
                "code_interpreter":{
                    "file_ids":[file_id]
                }
            }             
        )
        return new_assistant
    
    def thread_create(self):
        return self.client.beta.threads.create()
    
    def delete_openai_file(self):
        self.client.files.delete(self.id_file)
        
    def delete_thread(self):
        response = self.client.beta.threads.delete(self.thread.id)
        return response
    
    def delete_assistant(self):
        response =self.client.beta.assistants.delete(self.assistant.id)
        return response