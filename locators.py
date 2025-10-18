from selenium.webdriver.common.by import By

# Кнопки на главной странице
class BUTTON:
    personal_account_button = (By.XPATH, '//p[text()="Личный Кабинет"]')  # Кнопка "Личный Кабинет"
    logo_button = (By.XPATH, '//div[contains(@class, "AppHeader_header__logo")]')  # Логотип
    order_feed_button = (By.XPATH, '//p[text()="Лента Заказов"]')  # Кнопка "Лента Заказов"
    constructor_button = (By.XPATH, '//p[text()="Конструктор"]')  # Кнопка "Конструктор"
    entrance_in_account = (By.XPATH, '//button[text()="Войти в аккаунт"]')  # Кнопка "Войти в аккаунт"
    exit_from_account = (By.XPATH, '//button[text() = "Выход"]')  # Кнопка "Выход"
    place_an_order = (By.XPATH, '//button[text()="Оформить заказ"]')  # Кнопка "Оформить заказ"

# Форма входа 
class ENTRANCE:
    field_email = (By.XPATH, '(//input[@type="text"])[1]')  # Поле ввода email
    field_password = (By.XPATH, '(//input[@type="password"])[1]')  # Поле ввода пароля
    entrance_button1 = (By.XPATH, '//button[text()="Войти"]')  # Кнопка "Войти"
    signup = (By.XPATH, '//a[text()="Зарегистрироваться"]')  # Ссылка "Зарегистрироваться"
    restore_password = (By.XPATH, '//a[text()="Восстановить пароль"]')  # Ссылка "Восстановить пароль"
    invalid_password = (By.XPATH, '//p[contains(text(), "Некорректный пароль")]')  # Сообщение об ошибке пароля

# Форма регистрации
class SIGNUP:
    field_name = (By.XPATH, '(//input[@type="text"])[1]')  # Поле ввода имени
    field_email = (By.XPATH, '//label[text()="Email"]/following-sibling::input')  # Поле ввода email
    field_password2 = (By.XPATH, '//input[@type="password"]')  # Поле ввода пароля
    button_signup = (By.XPATH, '//button[text()="Зарегистрироваться"]')  # Кнопка "Зарегистрироваться"
    entrance_button2 = (By.XPATH, '//a[text()="Войти"]')  # Ссылка "Войти"
    text_during_dubbing = (By.XPATH, '//p[contains(text(), "Такой пользователь уже существует")]')  # Сообщение о существующем пользователе

# Форма восстановления пароля 
class RESTORE:
    field_email1 = (By.XPATH, '//input[@type="text"]')  # Поле ввода email
    button_restore = (By.XPATH, '//button[text()="Восстановить"]')  # Кнопка "Восстановить"
    entrance_button3 = (By.XPATH, '//a[text()="Войти"]')  # Ссылка "Войти"

# Конструктор 
class KON:
    button_buns = (By.XPATH, '//span[text()="Булки"]/parent::div')  # Кнопка раздела "Булки"
    button_sauces = (By.XPATH, '//span[text()="Соусы"]/parent::div')  # Кнопка раздела "Соусы"
    button_fillings = (By.XPATH, '//span[text()="Начинки"]/parent::div')  # Кнопка раздела "Начинки"
    active_tabl = (By.CSS_SELECTOR, ".tab_tab_type_current__2BEPc")  # Активный раздел конструктора