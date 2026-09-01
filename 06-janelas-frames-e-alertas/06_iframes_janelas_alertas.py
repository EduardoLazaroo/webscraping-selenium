# ==============================================================================
# SCRIPT: 06_iframes_janelas_alertas.py
# OBJETIVO: Demonstrar uso de iFrames, troca de abas e alertas nativos JS.
# SITE ALVO: https://the-internet.herokuapp.com
# ==============================================================================

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

def testar_janelas_e_frames():
    print("🚀 Inicializando o navegador...")
    driver = webdriver.Chrome()
    driver.maximize_window()

    try:
        url_iframe = "https://the-internet.herokuapp.com/iframe"
        print(f"🌐 Acessando página com iFrame: {url_iframe}")
        driver.get(url_iframe)

        wait = WebDriverWait(driver, 10)

        print("🔄 Alternando foco para o iFrame 'mce_0_ifr'...")
        driver.switch_to.frame("mce_0_ifr")

        corpo_editor = driver.find_element(By.ID, "tinymce")
        print(f"📖 Texto atual dentro do iFrame: '{corpo_editor.text}'")

        corpo_editor.clear()
        corpo_editor.send_keys("Olá alunos! Este texto foi digitado DENTRO de um iFrame usando Selenium 4!")
        time.sleep(2)

        print("🔙 Voltando o foco para a página principal...")
        driver.switch_to.default_content()

        url_windows = "https://the-internet.herokuapp.com/windows"
        print(f"\n🌐 Acessando página de múltiplas janelas: {url_windows}")
        driver.get(url_windows)

        aba_original = driver.current_window_handle
        print(f"🆔 ID da aba original: {aba_original}")

        driver.find_element(By.LINK_TEXT, "Click Here").click()
        time.sleep(1)

        print("🔄 Alternando foco para a nova aba criada...")
        for handle in driver.window_handles:
            if handle != aba_original:
                driver.switch_to.window(handle)
                break

        texto_nova_aba = driver.find_element(By.TAG_NAME, "h3").text
        print(f"✅ Texto encontrado na nova aba: '{texto_nova_aba}'")
        print(f"📌 Título da nova aba: '{driver.title}'")

        print("🛑 Fechando a nova aba e voltando para a inicial...")
        driver.close()
        driver.switch_to.window(aba_original)

        url_alerts = "https://the-internet.herokuapp.com/javascript_alerts"
        print(f"\n🌐 Acessando página de Alertas JS: {url_alerts}")
        driver.get(url_alerts)

        driver.find_element(By.XPATH, "//button[text()='Click for JS Confirm']").click()
        
        wait.until(EC.alert_is_present())
        alerta = driver.switch_to.alert
        print(f"🚨 Alerta detectado com o texto: '{alerta.text}'")

        print("👍 Pressionando 'OK' no alerta...")
        alerta.accept()

        resultado = driver.find_element(By.ID, "result").text
        print(f"✅ Resultado na página: '{resultado}'")

        time.sleep(2)

    except Exception as e:
        print(f"❌ Erro ocorrido: {e}")

    finally:
        print("\n🛑 Encerra o driver...")
        driver.quit()

if __name__ == "__main__":
    testar_janelas_e_frames()
