from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
import time

# Dados de teste
email = "email@acordelab.com.br"
senha = "123senha"

# Inicializando o driver do Chromium
chrome_path = "Projeto\driver\chromedriver.exe"
driver = webdriver.Chrome(service=Service(chrome_path)) 

try:
    # Abrir o navegador e acessar o site da AcordeLab
    driver.get("https://almsantana.github.io/")
    
 # Aguardar o redirecionamento para a conta de Ana
    time.sleep(3)
        
    # Verificar se a opção "Login" está visível na página inicial
    login_button = driver.find_element(By.ID, "email")
    if login_button.is_displayed():
        # Clicar na opção "Login"
        login_button.click()

        # Preencher o campo de e-mail e senha e clicar em "Entrar"
        email_field = driver.find_element(By.ID, "email")
        password_field = driver.find_element(By.ID, "senha")
        login_button = driver.find_element(By.CLASS_NAME, "botao-login")

        email_field.send_keys(email)
        password_field.send_keys(senha)
        login_button.click()

       

        # Verificar se Ana foi redirecionada para sua conta na plataforma
        assert "Minha Conta" in driver.title
        print("Teste de login bem-sucedido!")
    else:
        print("Botão de login não encontrado.")

except Exception as e:
    print(f"Ocorreu um erro: {e}")

finally:
    # Fechar o navegador após a execução do teste
    driver.quit()