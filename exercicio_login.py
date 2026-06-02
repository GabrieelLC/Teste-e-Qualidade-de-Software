from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
import time

cenarios = [
    {
        "nome": "Login válido",
        "usuario": "tomsmith",
        "senha": "SuperSecretPassword!",
        "mensagem": "You logged into a secure area!"
    },
    {
        "nome": "Usuário inválido",
        "usuario": "usuario_errado",
        "senha": "SuperSecretPassword!",
        "mensagem": "Your username is invalid!"
    },
    {
        "nome": "Senha inválida",
        "usuario": "tomsmith",
        "senha": "senha_errada",
        "mensagem": "Your password is invalid!"
    }
]

for cenario in cenarios:
    servico = Service(r"C:\WebDriver\chromedriver.exe")
    driver = webdriver.Chrome(service=servico)

    try:
        driver.get("https://the-internet.herokuapp.com/login")
        driver.maximize_window()

        usuario = driver.find_element(By.ID, "username")
        senha = driver.find_element(By.ID, "password")
        botao = driver.find_element(By.CSS_SELECTOR, "button[type='submit']")

        usuario.send_keys(cenario["usuario"])
        senha.send_keys(cenario["senha"])
        botao.click()

        time.sleep(2)

        campo_mensagem = driver.find_element(By.ID, "flash")
        texto_mensagem = campo_mensagem.text

        assert cenario["mensagem"] in texto_mensagem
        print(f"✓ {cenario['nome']} - PASSOU")

        if cenario["nome"] == "Login válido":
            botao_logout = driver.find_element(By.CSS_SELECTOR, "a.button")
            botao_logout.click()
            print("Logout realizado com sucesso!")

    except AssertionError:
        print(f"✗ {cenario['nome']} - FALHOU")
        print(f"Mensagem recebida: {texto_mensagem}")

    except Exception as e:
        print(f"✗ {cenario['nome']} - ERRO")
        print(f"Erro: {e}")

    finally:
        driver.quit()