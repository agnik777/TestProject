import pytest
from selenium import webdriver
from selenium.webdriver import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from time import sleep


login = "login"
password = "password"

@pytest.fixture
def driver():
    # Настройки браузера
    options = Options()
    options.add_argument("--start-maximized")
    service = Service()
    driver = webdriver.Chrome(service=service, options=options)
    yield driver
    driver.quit()


def test_yandex_login(driver):
    driver.get("https://passport.yandex.ru/auth/")
    sleep(3)
    try:
        switch_link = driver.find_element(By.LINK_TEXT, "Ещё")
        switch_link.click()
        sleep(3)
        switch_link = driver.find_elements(By.CSS_SELECTOR, "li")[2]
        switch_link.click()
        sleep(3)
    except:
        pass
    login_input = driver.find_element(By.NAME, "login")
    login_input.send_keys(login)
    login_input.send_keys(Keys.RETURN)
    sleep(65)  # Ожидание кнопки 'Войти по паролю'
    try:
        switch_link = driver.find_elements(By.CSS_SELECTOR, "button")[2]
        switch_link.click()
        sleep(3)
    except:
        pass
    password_input = driver.find_element(By.NAME, "passwd")
    password_input.send_keys(password)
    password_input.send_keys(Keys.RETURN)
    sleep(5)
    assert "Яндекс ID" in driver.title
