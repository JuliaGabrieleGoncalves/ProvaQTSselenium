import pytest
from selenium import webdriver 
from selenium.webdriver.common.by import By 
from selenium.webdriver.support.ui import Select
import time

URL = "C:\\Users\\Aluno\\Downloads\\ExProva_Selenium-master\\index.html"

@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.get(URL)
    yield driver
    driver.quit()

def test_login_invalido(driver):
    driver.find_element(By.ID, "nome").send_keys("admin")
    time.sleep(1)
    driver.find_element(By.ID, "email").send_keys("exemplo@gmail.com")
    time.sleep(1)
    driver.execute_script("window.scrollTo(0, document.body.scrollHeight)")
    time.sleep(2)
    select = Select(driver.find_element(By.ID, "assunto"))
    time.sleep(2)
    select.select_by_visible_text("Dúvidas")
    time.sleep(1)
    assert select.first_selected_option.text == "Dúvidas"
    
    driver.execute_script("window.scrollTo(0, document.body.scrollHeight)")
    time.sleep(2)
    select.select_by_visible_text("Sugestões")
    time.sleep(1)
    assert select.first_selected_option.text == "Sugestões"

    select.select_by_visible_text("Suporte")
    time.sleep(1)
    assert select.first_selected_option.text == "Suporte"

    driver.find_element(By.ID, "btn-envio").click()
    time.sleep(1)

def test_login_valido(driver):
    driver.find_element(By.ID, "nome").send_keys("admin")
    time.sleep(1)
    driver.find_element(By.ID, "email").send_keys("exemplo@gmail.com")
    time.sleep(1)
    driver.execute_script("window.scrollTo(0, document.body.scrollHeight)")
    time.sleep(2)

    select = Select(driver.find_element(By.ID, "assunto"))
    time.sleep(2)
    select.select_by_visible_text("Dúvidas")
    time.sleep(1)
    assert select.first_selected_option.text == "Dúvidas"

    select.select_by_visible_text("Sugestões")
    time.sleep(1)
    assert select.first_selected_option.text == "Sugestões"

    select.select_by_visible_text("Suporte")
    time.sleep(1)
    assert select.first_selected_option.text == "Suporte"

    driver.find_element(By.ID, "mensagem").send_keys("Digite sua mensagem")
    time.sleep(1)
    driver.find_element(By.ID, "btn-envio").click()
    time.sleep(1)