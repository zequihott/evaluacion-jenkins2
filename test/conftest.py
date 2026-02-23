import pytest
from selenium import webdriver
from selenium.webdriver.edge.service import Service
import os

@pytest.fixture
def driver():
    driver_path = os.path.join(os.getcwd(), "msedgedriver.exe")
    service = Service(driver_path)
    
    driver = webdriver.Edge(service=service)
    driver.maximize_window()
    
    yield driver
    
    driver.quit()