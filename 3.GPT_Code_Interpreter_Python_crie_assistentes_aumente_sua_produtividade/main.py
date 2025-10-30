from interface_chat import InterfaceChat
from assistente_commit import CommitAssistant
from assistente_documentacao import DocumentAssistant
from assistente_revisao import ReviewAssistant
from assistente_teste_unitario import UnitTestAssistant

def run_assistant(assistant, prompt):
    chat_assistant = InterfaceChat(assistant)
    chat_assistant.talk(prompt)
    chat_assistant.delete_assistant_completely()
    
def main():
    file_path= "Projeto---3854-cea35485e07e83985985d782967b1499b5997eb8/Projeto_Dados/twitch_analytics/data_analytics.py"
    commit_assistant= CommitAssistant (file_path=file_path)
    chat_assistant= InterfaceChat(commit_assistant)
    message_list= chat_assistant.talk("Você pode gerar uma sugestão de *commit* para o *script* data_analytics que estou enviando para você?")
    chat_assistant.delete_assistant_completely()
    
    commit_document= DocumentAssistant (file_path=file_path)
    chat_assistant= InterfaceChat(commit_document)
    message_list= chat_assistant.talk("Você pode gerar a documentação para o *script* data_analytics que estou enviando para você?")
    chat_assistant.delete_assistant_completely()
    
    commit_review= ReviewAssistant (file_path=file_path)
    chat_assistant= InterfaceChat(commit_review)
    message_list= chat_assistant.talk("Você pode gerar uma revisão para o script data_analytics, evitando a criação de variáveis desnecessárias, Estou enviando o script para você")
    chat_assistant.delete_assistant_completely()
    
    commit_test= UnitTestAssistant (file_path=file_path)
    chat_assistant= InterfaceChat(commit_test)
    message_list= chat_assistant.talk("Elabore um teste unitário para data_analytics.py e para o método getStreamerStats(). Estou enviando para você o arquivo.")
    chat_assistant.delete_assistant_completely()
    

if __name__ == "__main__":
    main()
