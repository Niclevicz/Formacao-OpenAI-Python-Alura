from gerador_casos_uso import *
from gerador_cenarios_testes import *
from gerador_script_teste import *
from tools import* 
from assistente_projeto import*
import openai

def main():
    user_request = input("Digite um caso de uso: ")
    target_page = "index"
    
    file_ids_list = []
    assistant = None
    thread = None
    
    try:
        file_ids_list, file_map = create_optimized_web_app_file_ids_list(user_request, directory="Projeto/AcordeLab")
        print("✔️ Arquivos disponíveis no dicionário:", list(file_map.keys()))
        
        assistant = assistant_creat()
        thread = create_thread()
        
        example_file_id = [file_map['exemplos_caso_uso.txt']]
        use_case = generate_use_case(prompt=user_request, assistant=assistant, thread=thread, dictionary_files=file_map, file_ids=example_file_id)
        print("\nCaso de Uso:\n", use_case)
        
        page_file_ids= [
            file_map[f'{target_page}.html'],
            file_map[f'{target_page}.css'],
            file_map[f'{target_page}.js']
        ]
        test_scenario = generate_test_scenario(use_case=use_case, document=target_page, dictionary_files=file_map, assistant=assistant, thread=thread, file_ids=page_file_ids)
        print("\nCenário de Teste:\n", test_scenario)
        
        test_script = generate_test_script(test_scenario=test_scenario, document=target_page, dictionary_files=file_map, assistant=assistant, thread=thread, file_ids=page_file_ids)
        print("\nScript de Teste:\n", test_script)
        
        save(f"scripts_gerados/script_{target_page}.py", test_script)
        
    except openai.APIError as e:
        print("Deu erro:", e)
    finally:
            print("Apagando arquivos gerados...")
            if 'file_ids_list' in locals():
                delete_file(file_ids_list=file_ids_list)
            if 'assistant' in locals():
                delete_assistant(assistant_id=assistant.id)
            if 'thread' in locals():
                delete_thread(thread_id=thread.id)
        
if __name__ == "__main__":
    main()