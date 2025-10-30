from openai import OpenAI
from assistente_base import BaseAssistant
from assistente_commit import CommitAssistant
from assistente_documentacao import DocumentAssistant
from assistente_revisao import ReviewAssistant
from assistente_teste_unitario import UnitTestAssistant
from util_io import save_ai_response, save_response_ai_binary
import os

STATUS_COMPLETED= "completed"

class InterfaceChat():
    def __init__(self, assistant):
        self.chat: BaseAssistant = assistant
        self.messages= []
        
    def save_response(self):
        response_list = []
        
        for message in self.messages:
            if hasattr(message, "text") and message.text is not None:
                response_list.append(message.text.value)
                
                for annotation in message.text.annotations:
                    if hasattr(annotation, "file_path") and annotation.file_path is not None:
                        file_id= annotation.file_path.file_id
                        if file_id is not None:
                            response_open_ai= self.chat.client.files.retrieve(file_id)
                            binary_file_data= self.chat.client.files.content(response_open_ai.id)
                            file_data= binary_file_data.read()
                                
                            if isinstance(self.chat, DocumentAssistant):
                                save_response_ai_binary(self.chat.file_path, file_data, "Codigo-Documentacao")
                            elif isinstance(self.chat, ReviewAssistant ):
                                save_response_ai_binary(self.chat.file_path, file_data, "Codigo-Revisao")
                            elif isinstance(self.chat, UnitTestAssistant ):
                                save_response_ai_binary(self.chat.file_path, file_data, "Codigo-Teste")
                
        save_data= "".join(response_list)
                                        
        if isinstance(self.chat, CommitAssistant):
            save_ai_response(self.chat.file_path, save_data, "Commit")
        elif isinstance(self.chat, DocumentAssistant):
            save_ai_response(self.chat.file_path, save_data, "Documentacao")
        elif isinstance(self.chat,ReviewAssistant ):
            save_ai_response(self.chat.file_path, save_data, "Revisao")
        elif isinstance(self.chat, UnitTestAssistant):
            save_ai_response(self.chat.file_path, save_data, "Teste")

                
                
    def talk(self, user_message: str):
        self.chat.client.beta.threads.messages.create(
            thread_id=self.chat.thread.id,
            role="user",
            content= user_message
        )
        
        run= self.chat.client.beta.threads.runs.create_and_poll(
            thread_id=self.chat.thread.id,
            assistant_id=self.chat.assistant.id
        )
        
        if run.status == STATUS_COMPLETED:
            self.messages= self.chat.client.beta.threads.messages.list(
                thread_id= self.chat.thread.id
            ).data[0].content
            
        self.save_response()
            
        return self.messages
    
    def delete_assistant_completely(self):
        self.chat.delete_openai_file()
        self.chat.delete_thread()
        self.chat.delete_assistant()