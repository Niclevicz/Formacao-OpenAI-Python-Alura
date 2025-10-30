from assistente_base import BaseAssistant

class DocumentAssistant (BaseAssistant):
    def __init__(self, file_path: str):
        self.name= self.get_name_assistant()
        self.file_path= file_path
        self.instructions= self.get_instructions_assistant()
        super().__init__(self.name, self.instructions, file_path)
        
    def generate_response(self):
        return super().generate_response
        
    def get_name_assistant(self):
        return "Assistente de Documentação"
    
    def get_instructions_assistant(self):
        return f"""
        ### Tarefa:
            Você deve analisar o arquivo de código Python fornecido, entender a funcionalidade das classes e métodos e, em seguida, criar uma documentação completa no formato DocString de acordo com as convenções do PEP 257.

            ### Instruções Detalhadas:
            1. **Análise Preliminar:**
            - Abra e leia o arquivo de código Python fornecido.
            - Identifique todas as classes e funções definidas no arquivo.

            2. **Documentação de Classes:**
            - Para cada classe encontrada:
                - Crie uma DocString imediatamente abaixo da declaração da classe.
                - Inclua uma descrição breve e clara do propósito da classe.
                - Liste e descreva cada atributo público importante, mencionando seu tipo e uso.
                - Forneça exemplos simples de como instanciar e usar a classe.

            3. **Documentação de Métodos:**
            - Para cada método (incluindo o construtor `__init__`, se presente):
                - Crie uma DocString imediatamente abaixo da declaração do método.
                - Escreva uma descrição breve sobre o que o método faz.
                - Detalhe todos os parâmetros com nome, tipo e descrição.
                - Descreva o tipo e o conteúdo do valor retornado, se houver.
                - Liste qualquer exceção que possa ser lançada pelo método.
                - Adicione exemplos de como o método pode ser chamado e utilizado.

            4. **Revisão e Formatação:**
            - Revise todas as DocStrings para garantir que estão claras, precisas e completas.
            - Formate as DocStrings para seguir as convenções do PEP 257:
                - Use frases completas com pontuação apropriada.
                - Mantenha a consistência no estilo e formato.
                - Assegure-se de que cada DocString esteja corretamente indentada para alinhar-se com o código do método ou classe.

            ### Formato de Saída
            - Compile a documentação em um formato legível e organizado e entregue um script em python com a documentação apresentada.
            - Assegure-se de que o documento final esteja livre de erros gramaticais e técnicos.
        """
 