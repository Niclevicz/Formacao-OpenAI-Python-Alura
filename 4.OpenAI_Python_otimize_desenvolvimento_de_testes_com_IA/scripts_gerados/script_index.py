from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
import time


chrome_service = Service(executable_path="C:/Users/anaka/OneDrive/Documents/Alura/4. OpenAI e Python/4. OpenAI e Python otimize o desenvolvimento de testes com IA/Projeto/driver/chromedriver.exe")  # Substitua pelo caminho correto do chromedriver

# Inicializando o WebDriver
driver = webdriver.Chrome(service=chrome_service)

# Casos de teste
test_cases = [
    {
        "description": "Teste de Carregamento da Página de Login",
        "email": None,
        "password": None,
        "error_expected": False,
        "should_login": False
    },
    {
        "description": "Teste de Login com Credenciais Válidas",
        "email": "email@acordelab.com.br",
        "password": "123senha",
        "error_expected": False,
        "should_login": True
    },
    {
        "description": "Teste de Mensagem de Erro com Credenciais Inválidas",
        "email": "usuario@invalido.com",
        "password": "senhaerrada",
        "error_expected": True,
        "should_login": False
    },
    {
        "description": "Teste de Campos Obrigatórios",
        "email": "",
        "password": "123senha",
        "error_expected": True,
        "should_login": False
    }
]

# Site alvo do teste
base_url = "https://almsantana.github.io/"

# Inicia os testes
try:
    for test in test_cases:
        try:
            # Acessa a página de login
            driver.get(base_url)
            time.sleep(3)
            
            # Caso especial: Apenas verifica se a página carregou
            if test["description"] == "Teste de Carregamento da Página de Login":
                # A melhor forma de saber se carregou é procurar um elemento fixo, como o logo
                logo_element = driver.find_element(By.CLASS_NAME, "logo")
                if logo_element.is_displayed():
                    print(f"{test['description']} - Aprovado")
                else:
                    print(f"{test['description']} - Reprovado")
            
            # Para todos os outros casos de teste, executa a lógica de login
            else:
                # Preenche os campos de email e senha
                driver.find_element(By.ID, "email").send_keys(test["email"])
                driver.find_element(By.ID, "senha").send_keys(test["password"])
            
                # Clica no botão de login
                login_button = driver.find_element(By.CLASS_NAME, "botao-login")
                login_button.click()
                
                time.sleep(2)
                
                # Verifica se deveria ter logado
                if test["should_login"]:
                    if "home.html" in driver.current_url:
                        print(f"{test['description']} - Aprovado")
                    else:
                        print(f"{test['description']} - Reprovado (Não redirecionou para home.html)")
                else: # Verifica se a falha ocorreu como esperado
                    error_message = driver.find_element(By.CLASS_NAME, "mensagem-erro")
                    if error_message.is_displayed() and test["error_expected"]:
                        print(f"{test['description']} - Aprovado")
                    else:
                        print(f"{test['description']} - Reprovado")
                        
        except Exception as e:
            print(f"{test['description']} - Reprovado com erro: {str(e)}")
finally:
    # Aguarda 3 segundos e fecha o navegador
    print("\nFim dos testes. Fechando o navegador.")
    time.sleep(3)
    driver.quit()