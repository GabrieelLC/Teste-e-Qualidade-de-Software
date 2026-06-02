import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)

try:
    driver.get("https://www.google.com")
    driver.maximize_window()

    campo_busca = driver.find_element(By.NAME, "q")
    campo_busca.send_keys("Selenium WebDriver")
    campo_busca.send_keys(Keys.ENTER)

    time.sleep(2)

    assert "Selenium WebDriver" in driver.title
    print("Teste de busca no Google passou!")

except Exception as e:
    print(f"Teste falhou: {e}")

finally:
    driver.quit()