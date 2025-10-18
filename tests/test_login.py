from data import DATA
from locators import BUTTON, ENTRANCE, SIGNUP, RESTORE
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait


class TestLogin:
    
    def test_login_via_main_page_button(self, driver):
        """Вход по кнопке «Войти в аккаунт» на главной"""
        driver.get(DATA.current_url_home_page)
        
        driver.find_element(*BUTTON.entrance_in_account).click()
        
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(ENTRANCE.entrance_button1))
        
        driver.find_element(*ENTRANCE.field_email).send_keys(DATA.Email)
        driver.find_element(*ENTRANCE.field_password).send_keys(DATA.password)
        
        button = driver.find_element(*ENTRANCE.entrance_button1)
        driver.execute_script("arguments[0].click();", button)
        print("Клик выполнен через JavaScript")
        
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(BUTTON.place_an_order))
        assert DATA.current_url_home_page in driver.current_url

    def test_login_via_personal_account_button(self, driver):
        """Вход через кнопку «Личный кабинет»"""
        driver.get(DATA.current_url_home_page)
        
        driver.find_element(*BUTTON.personal_account_button).click()
        
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(ENTRANCE.entrance_button1))
        
        driver.find_element(*ENTRANCE.field_email).send_keys(DATA.Email)
        driver.find_element(*ENTRANCE.field_password).send_keys(DATA.password)
        driver.find_element(*ENTRANCE.entrance_button1).click()
        
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(BUTTON.place_an_order))
        assert DATA.current_url_home_page in driver.current_url

    def test_login_via_registration_form(self, driver):
        """Вход через кнопку в форме регистрации"""
        driver.get(DATA.current_url_form_signup)
        
        driver.find_element(*SIGNUP.entrance_button2).click()
        
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(ENTRANCE.entrance_button1))
        
        driver.find_element(*ENTRANCE.field_email).send_keys(DATA.Email)
        driver.find_element(*ENTRANCE.field_password).send_keys(DATA.password)
        driver.find_element(*ENTRANCE.entrance_button1).click()
        
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(BUTTON.place_an_order))
        assert DATA.current_url_home_page in driver.current_url

    def test_login_via_password_recovery_form(self, driver):
        """Вход через кнопку в форме восстановления пароля"""
        driver.get(DATA.current_url_entrance)
        
        driver.find_element(*ENTRANCE.restore_password).click()
        
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(RESTORE.button_restore))
        
        driver.find_element(*RESTORE.entrance_button3).click()
        
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(ENTRANCE.entrance_button1))
        
        driver.find_element(*ENTRANCE.field_email).send_keys(DATA.Email)
        driver.find_element(*ENTRANCE.field_password).send_keys(DATA.password)
        driver.find_element(*ENTRANCE.entrance_button1).click()
        
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(BUTTON.place_an_order))
        assert DATA.current_url_home_page in driver.current_url