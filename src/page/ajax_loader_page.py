import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class AjaxLoaderPage:
    def __init__(self, driver):
        self.driver = driver
        self.url = "https://webdriveruniversity.com/Ajax-Loader/index.html"
        self.boton_click_me = (By.ID, "button1")
        self.modal_content = (By.ID, "myModalClick")

    def navegar(self):
        self.driver.get(self.url)

    def esperar_y_clic_boton(self, timeout=15):
        """
        Método reutilizable: Espera a que el loader desaparezca 
        y el botón sea clicable.
        """
        start_time = time.time()
        
        wait = WebDriverWait(self.driver, timeout)
        boton = wait.until(EC.element_to_be_clickable(self.boton_click_me))
        
        end_time = time.time()
        tiempo_carga = end_time - start_time
        
        boton.click()
        return tiempo_carga

    def es_modal_visible(self):
        """Verifica que el modal aparezca tras el clic."""
        wait = WebDriverWait(self.driver, 10)
        elemento = wait.until(EC.visibility_of_element_located(self.modal_content))
        return elemento.is_displayed()