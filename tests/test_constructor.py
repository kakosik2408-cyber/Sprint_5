from data import DATA
from locators import KON
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait


class TestConstructor:

    def test_navigate_to_buns_section(self, driver):
        """Переход к разделу «Булки»"""
        driver.get(DATA.current_url_home_page)
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(KON.active_tabl))
        assert "Булки" in driver.find_element(*KON.active_tabl).text
    
    def test_navigate_to_sauces_section(self, driver):
        """Переход к разделу «Соусы»"""
        driver.get(DATA.current_url_home_page)
        driver.find_element(*KON.button_sauces).click()
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(KON.active_tabl))
        assert "Соусы" in driver.find_element(*KON.active_tabl).text

    def test_navigate_to_fillings_section(self, driver):
        """Переход к разделу «Начинки»"""
        driver.get(DATA.current_url_home_page)
        driver.find_element(*KON.button_fillings).click()
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(KON.active_tabl))
        assert "Начинки" in driver.find_element(*KON.active_tabl).text
