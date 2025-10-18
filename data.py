import random


class DATA:
    #ссылка главной страницы 
    current_url_home_page = 'https://stellarburgers.education-services.ru/' 
    #ссылка ленты заказов 
    current_url_order_feed = current_url_home_page + 'feed'
    #ссылка формы регестрации
    current_url_form_signup = current_url_home_page + 'register'
    #ссылка формы восстановления пароля 
    current_url_recovery_password = current_url_home_page + 'forgot-password'
    #ссылка формы входа
    current_url_entrance = current_url_home_page + 'login'
    #ссылка личного кабинета
    current_url_personal_account = current_url_home_page + 'account'

    name = 'Анастасия'
    password = '1234567'
    Email = 'nickol4eva.an4.567@yandex.ru'
    
    @staticmethod
    def generate_email():
        return 'nickol4eva.an4s.'+ str(random.randint(100,999)) + '@yandex.ru'

    @staticmethod
    def generate_password():
        return str(random.randint(10000000,99999999))
    @staticmethod
    def generate_name():
        names = ['Ксения', 'Виталя', 'Антон', 'Лиза', 'Валера', 'Никита', 'Андрей']
        return random.choice(names)
    