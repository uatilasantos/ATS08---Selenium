from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service 
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

service = Service("/usr/bin/chromedriver")

options = Options()
options.add_argument("--headless=new")
options.add_argument("--window-size=1920,1080")

driver = webdriver.Chrome(service=service, options=options)

driver.implicitly_wait(10)

driver.get("https://the-internet.herokuapp.com/dropdown")
print(f"Sucesso ao acessar aba 1!") 
driver.save_screenshot("Aba 1.png")

driver.execute_script("window.open('https://the-internet.herokuapp.com/dynamic_loading/2');")
WebDriverWait(driver, 10).until(EC.number_of_windows_to_be(2))
driver.switch_to.window(driver.window_handles[1])
print(f"Sucesso ao acessar aba 2!") 
driver.save_screenshot("Aba 2.png")


driver.execute_script("window.open('https://pt.wikipedia.org');")
WebDriverWait(driver, 10).until(EC.number_of_windows_to_be(3))
driver.switch_to.window(driver.window_handles[2])
print(f"Sucesso ao acessar aba 3!")
driver.save_screenshot("Aba Wikipedia.png")


driver.switch_to.window(driver.window_handles[0])
elemento_dropdown = driver.find_element(By.ID, "dropdown")
menu = Select(elemento_dropdown)
menu.select_by_visible_text("Option 1")
option = menu.first_selected_option
option_selected = option.get_attribute("value")
print(f"A opçõa seleciona é: {option_selected}")


driver.switch_to.window(driver.window_handles[1])
driver.find_element (By.CSS_SELECTOR, "#start button").click()
mensagem = WebDriverWait(driver, 15).until(EC.visibility_of_element_located((By.ID, "finish")))
print(f"{mensagem.text}")

driver.switch_to.window(driver.window_handles[2])
barra_pesquisa = driver.find_element (By.NAME, "search")
barra_pesquisa.send_keys("Automação")

menu_lateral = driver.find_element (By.ID, "vector-main-menu-dropdown-checkbox").click()
link_selecionado = driver.find_element(By.LINK_TEXT, "Eventos atuais")
texto = link_selecionado.text
destino = link_selecionado.get_attribute("href")
driver.save_screenshot("evidencia_wiki.png")
print(f"Texto do link: {texto}")
print(f"Link Oculto: {destino}")

 
driver.close()
driver.quit()