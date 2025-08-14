from selenium import webdriver
import time

navegador = webdriver.Chrome()
navegador.maximize_window()

navegador.get("https://www.petz.com.br/cachorro/racao/racao-seca")

navegador.find_element()
time.sleep(5)