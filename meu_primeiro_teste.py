from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

servico = Service(r"C:\WebDriver\chromedriver.exe")
driver = webdriver.Chrome(service=servico)

try:
    driver.get("https://www.google.com")
    driver.maximize_window()

    campo_busca = driver.find_element(By.NAME, "q")
    campo_busca.send_keys("Selenium WebDriver")
    campo_busca.send_keys(Keys.ENTER)

    time.sleep(2)

    assert "Selenium" in driver.title
    print("Teste passou com sucesso!")

except Exception as e:
    print(f"Erro: {e}")

finally:
    driver.quit()