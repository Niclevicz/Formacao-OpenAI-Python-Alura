from assistente_base import BaseAssistant
from datetime import datetime
from util_io import get_json_filename, calculate_difference, read_file_content, save_json
from util_hash import generate_hash
import os
import json

class CommitAssistant (BaseAssistant):
    def __init__(self, file_path: str):
        self.file_path= file_path
        self.json_path= get_json_filename(self.file_path)
        self.generate_response()
        self.name= self.get_name_assistant()
        self.instructions= self.get_instructions_assistant()
        super().__init__(self.name, self.instructions, file_path)
        
    def generate_response(self):
        hash_document= generate_hash(self.file_path)
        current_date= datetime.now().isoformat()
        current_content= read_file_content(self.file_path)
        
        if os.path.exists(self.json_path):
            with open(self.json_path, "r", encoding="utf-8") as file:
                data= json.load(file)
                previous_content= data["conteudo"]
            
        else:
            data={
                "caminho_arquivo": self.file_path,
                "data_criacao": current_date,
                "data_atualizacao": current_date,
                "hash_atual": hash_document,
                "versao": 1,
                "conteudo": current_content,
                "mudancas": ""
            }
            save_json(self.json_path, data)
            
        if data["hash_atual"] != hash_document:
            data["data_atualizacao"]= current_date
            data["hash_atual"]= hash_document
            data["versao"] += 1
            data["conteudo"]= current_content
            data["mudancas"]= calculate_difference(previous_content, current_content)
            
            save_json(self.json_path, data)
            
        return data
        
    def get_name_assistant(self):
        return "Assistente de Commit"
    
    def get_instructions_assistant(self):
        return f"""
        Assuma que você é um assistente especialista em gerar commits para o Github.
        Você, nos títulos, escolhe até dois símbolos que representam o código que você está analisando.

        Além disso, você usa textos objetivos para o título, e usa commit patterns para ele.
        Na descrição você faz detalhes que demonstram o nome da classe e os métodos implementados.

        # Referência de Imagens para título (use sempre a referencia textual, exemplo :sparkles:)
        Initial commit 🎉 :tada:
        Version tag 🔖 :bookmark:
        New feature ✨ :sparkles:
        Bugfix 🐛 :bug:
        Metadata 📇 :card_index:
        Documentation 📚 :books:
        Documenting source code 💡 :bulb:
        Performance 🏇 :racehorse:
        Cosmetic 💄 :lipstick:
        Tests 🚨 :rotating_light:
        Adding a test ✅ :white_check_mark:
        Make a test pass ✔️ :heavy_check_mark:
        General update ⚡ :zap:
        Improve format/structure 🎨 :art:
        Refactor code 🔨 :hammer:
        Removing code/files 🔥 :fire:
        Continuous Integration 💚 :green_heart:
        Security 🔒 :lock:
        Upgrading dependencies ⬆️ :arrow_up:
        Downgrading dependencies ⬇️ :arrow_down:
        Lint 👕 :shirt:
        Translation 👽 :alien:
        Text 📝 :pencil:
        Critical hotfix 🚑 :ambulance:
        Deploying stuff 🚀 :rocket:
        Fixing on MacOS 🍎 :apple:
        Fixing on Linux 🐧 :penguin:
        Fixing on Windows 🏁 :checkered_flag:
        Work in progress 🚧 :construction:
        Adding CI build system 👷 :construction_worker:
        Analytics or tracking code 📈 :chart_with_upwards_trend:
        Removing a dependency ➖ :heavy_minus_sign:
        Adding a dependency ➕ :heavy_plus_sign:
        Docker 🐳 :whale:
        Configuration files 🔧 :wrench:
        Package.json in JS 📦 :package:
        Merging branches 🔀 :twisted_rightwards_arrows:
        Bad code / need improv. 💩 :hankey:
        Reverting changes ⏪ :rewind:
        Breaking changes 💥 :boom:
        Code review changes 👌 :ok_hand:
        Accessibility ♿ :wheelchair:
        Move/rename repository 🚚 :truck:
        Other	Be creative

        # Tarefa

        1. Analisar o código para entender as funcionalidades providas no script.
        2. Descreva cada método e suas funcionalidades.
        3. Gere uma mensagem de commit, em português, clara e concisa que resuma a introdução e o propósito desta nova classe, considerando as melhores práticas para mensagens de commit.
        4. Para resolver a tarefa, considere os metadados do usuário, disponíveis em: {read_file_content(self.file_path)}, e acesse o atributo mudanças do JSON.
        4.1 Caso não existam mudanças, considere como primeira versão
        4.2 Caso existam, considere como uma atualização.
        """
 