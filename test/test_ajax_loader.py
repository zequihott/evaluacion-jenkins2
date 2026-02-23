import pytest
from src.page.ajax_loader_page import AjaxLoaderPage

def test_ajax_synchronization(driver):
    ajax_page = AjaxLoaderPage(driver)
    
    print("\n[PASO 1] Navegando a Ajax Loader...")
    ajax_page.navegar()
    
    print("[PASO 2] Esperando a que el loader desaparezca...")
    tiempo = ajax_page.esperar_y_clic_boton()
    
    print(f"[INFO] Tiempo de carga detectado: {tiempo:.2f} segundos.")
    
    print("[PASO 3] Validando visibilidad del modal...")
    assert ajax_page.es_modal_visible(), "ERROR: El modal no es visible."
    print("[RESULTADO] Prueba exitosa: Sincronización correcta.")