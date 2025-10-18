from data import DATA
from locators import SIGNUP, BUTTON, ENTRANCE
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait


class TestSignup:
    """Тесты регистрации"""
    
    def test_successful_signup(self, driver):
        """Успешная регистрация"""
        driver.get(DATA.current_url_home_page)
        driver.find_element(*BUTTON.personal_account_button).click()
        driver.find_element(*ENTRANCE.signup).click()
        
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(SIGNUP.entrance_button2))
        
        driver.find_element(*SIGNUP.field_name).send_keys(DATA.generate_name())
        driver.find_element(*SIGNUP.field_email).send_keys(DATA.generate_email())
        driver.find_element(*SIGNUP.field_password2).send_keys(DATA.generate_password())
        driver.find_element(*SIGNUP.button_signup).click()
        
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(ENTRANCE.entrance_button1))
        assert driver.current_url == DATA.current_url_entrance
    
    def test_registration_empty_password(self, driver):
        """Тест регистрации с пустым паролем"""  
        driver.get(DATA.current_url_form_signup)
        
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(SIGNUP.button_signup))
        
        driver.find_element(*SIGNUP.field_name).send_keys(DATA.generate_name())
        driver.find_element(*SIGNUP.field_email).send_keys(DATA.generate_email())
        # Пароль не заполняем
        
        driver.find_element(*SIGNUP.button_signup).click()
        
        assert DATA.current_url_form_signup in driver.current_url

    def test_registration_empty_name(self, driver):
        """Тест регистрации с пустым именем"""
        driver.get(DATA.current_url_form_signup)
        
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(SIGNUP.button_signup))
        
        driver.find_element(*SIGNUP.field_email).send_keys(DATA.generate_email())
        driver.find_element(*SIGNUP.field_password2).send_keys(DATA.generate_password())
        driver.find_element(*SIGNUP.button_signup).click()
        
        assert DATA.current_url_form_signup in driver.current_url

    def test_registration_empty_email(self, driver):
        """Тест регистрации с пустым Email"""
        driver.get(DATA.current_url_form_signup)
        
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(SIGNUP.button_signup))
        
        driver.find_element(*SIGNUP.field_name).send_keys(DATA.generate_name())
        driver.find_element(*SIGNUP.field_password2).send_keys(DATA.generate_password())
        driver.find_element(*SIGNUP.button_signup).click()
        
        assert DATA.current_url_form_signup in driver.current_url

    def test_registration_short_password(self, driver):
        """Тест регистрации с паролем меньше 6 символов"""
        driver.get(DATA.current_url_form_signup)
        
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(SIGNUP.button_signup))
        
        driver.find_element(*SIGNUP.field_name).send_keys(DATA.generate_name())
        driver.find_element(*SIGNUP.field_email).send_keys(DATA.generate_email())
        driver.find_element(*SIGNUP.field_password2).send_keys('1' * 5)
        driver.find_element(*SIGNUP.button_signup).click()
        
        assert DATA.current_url_form_signup in driver.current_url

    def test_registration_existing_user(self, driver):
        """Тест регистрации с данными существующего аккаунта"""
        driver.get(DATA.current_url_form_signup)
        
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(SIGNUP.button_signup))
        
        driver.find_element(*SIGNUP.field_name).send_keys(DATA.name)
        driver.find_element(*SIGNUP.field_email).send_keys(DATA.Email)
        driver.find_element(*SIGNUP.field_password2).send_keys(DATA.password)
        driver.find_element(*SIGNUP.button_signup).click()
        
        assert DATA.current_url_form_signup in driver.current_url
    
    def test_registration_invalid_email(self, driver):
        """Тест регистрации с невалидным Email"""
        driver.get(DATA.current_url_form_signup)
        
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(SIGNUP.button_signup))
        
        driver.find_element(*SIGNUP.field_name).send_keys(DATA.generate_name())
        driver.find_element(*SIGNUP.field_email).send_keys('invalid-email')
        driver.find_element(*SIGNUP.field_password2).send_keys(DATA.generate_password())
        driver.find_element(*SIGNUP.button_signup).click()
        
        assert DATA.current_url_form_signup in driver.current_url