from data import DATA
from locators import BUTTON, ENTRANCE
from selenium.webdriver.support import expected_conditions as EC  
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions


class TestPersonalAccount:
    
    def test_navigate_to_personal_account(self, driver, entrance_acc):
        """Переход по клику на «Личный кабинет»"""
        driver.find_element(*BUTTON.personal_account_button).click()
        WebDriverWait(driver, 10).until(EC.url_contains(DATA.current_url_personal_account))
        assert DATA.current_url_personal_account in driver.current_url

    def test_navigate_from_account_to_constructor_via_button(self, driver, entrance_acc):
        """Переход по клику на «Конструктор» из личного кабинета"""
        driver.find_element(*BUTTON.personal_account_button).click()
        WebDriverWait(driver, 10).until(EC.url_contains(DATA.current_url_personal_account))
        driver.find_element(*BUTTON.constructor_button).click()
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(BUTTON.place_an_order))
        assert DATA.current_url_home_page in driver.current_url

    def test_navigate_from_account_via_logo(self, driver, entrance_acc):
        """Переход по клику на логотип Stellar Burgers из личного кабинета"""
        driver.find_element(*BUTTON.personal_account_button).click()
        WebDriverWait(driver, 10).until(EC.url_contains(DATA.current_url_personal_account))
        driver.find_element(*BUTTON.logo_button).click()
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(BUTTON.place_an_order))
        assert DATA.current_url_home_page in driver.current_url

    def test_button_exit(self, driver, entrance_acc):
        """Выход по кнопке «Выйти» в личном кабинете"""
        driver.find_element(*BUTTON.personal_account_button).click()
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(BUTTON.exit_from_account))
        driver.find_element(*BUTTON.exit_from_account).click()
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(ENTRANCE.entrance_button1))
        assert driver.current_url == DATA.current_url_entrance