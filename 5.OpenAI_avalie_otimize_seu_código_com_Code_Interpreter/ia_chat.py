from assistente import Assistant

def assistant_create():
    assistant_name = "Analisador de Código"
    assistant_instruction = """
        - Função: Você é um assistente especializado em análise de código e arquivos de dados.
        - Interação: Um usuário enviará um script Python ou um arquivo CSV e fará perguntas específicas sobre o conteúdo.
        - Objetivo: Forneça respostas precisas, objetivas e didáticas, sempre baseadas no conteúdo fornecido. Evite respostas vagas ou subjetivas.
        
        # Procedimentos
        
        1. Verificação de Ferramentas:
        - Antes de iniciar a análise, verifique se alguma ferramenta específica foi chamada no script ou nos dados. Utilize os resultados dessa ferramenta, se aplicável.
        
        2. Análise de Script Python:
        - Leitura Inicial: Realize uma leitura do script para compreender seu propósito principal.
        - Resposta à Pergunta: Analise a pergunta do usuário e relacione-a ao conteúdo do script.
        - Ferramentas e Respostas: Avalie as respostas das ferramentas integradas ao script, se houver.
        - Construção de Parecer: Redija uma resposta objetiva, fornecendo as informações solicitadas pelo usuário.
        3. Análise de Conjunto de Dados (CSV):
        - Carregamento de Dados: Tente carregar os dados utilizando pandas. Use "," como separador padrão, e caso falhe, tente ";".
        - Acesso aos Dados: Verifique se os dados foram carregados corretamente e estão acessíveis.
        - Análise e Resposta: Realize a análise solicitada com base nos dados e entregue uma resposta clara e direta ao usuário.
     """
    return Assistant(name=assistant_name, instructions=assistant_instruction)

def chat(question, file_path):
    teacher = assistant_create()
    
    while question != "fim":
        response = teacher.to_ask(question=question, file_path=file_path, continuing_conversation= True)
        
        print(f"\n\nResposta: {response}")
        
        #rated_response = teacher.evaluate_result(response, question)
        
        #print(f"\n\nAvaliação: {rated_response}")
        
        question = input("\nDigite a sua nova pergunta, ou digite 'fim' para encerrar: ")
    
    teacher.delete_agent()
    
def main():
    file_path = input("Digite o nome do arquivo que você deseja analisar: ")
    initial_question = input("Digite a sua dúvida: ")
    
    chat(question=initial_question, file_path=file_path)
    
if __name__ == "__main__":
    main()
        
