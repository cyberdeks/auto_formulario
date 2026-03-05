import openpyxl
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from time import sleep


def executar_automacao(caminho):

    driver = abrir_site()

    planilha = openpyxl.load_workbook(caminho)
    pagina_planilha = planilha.active

    for linha in pagina_planilha.iter_rows(min_row=2, values_only=True):
        nome, email, endereco, senha = linha

        driver.find_element(By.ID, "fullname").send_keys(nome)
        driver.find_element(By.ID, "email").send_keys(email)
        driver.find_element(By.ID, "address").send_keys(endereco)
        driver.find_element(By.ID, "password").send_keys(senha)
        
        driver.find_element(By.XPATH, "//*[@id='TextForm']/div[5]/input").click()

        sleep(2)
        
    driver.quit()


def abrir_site():
    options = Options()
    options.add_argument("--start-maximized")
    driver = webdriver.Chrome(options=options)
    driver.get("https://www.tutorialspoint.com/selenium/practice/text-box.php")

    return driver