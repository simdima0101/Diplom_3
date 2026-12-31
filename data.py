class Urls:
    MAIN_PAGE = 'https://stellarburgers.education-services.ru/'
    LOGIN_PAGE = f'{MAIN_PAGE}login'
    FEED_PAGE = f'{MAIN_PAGE}feed'

    API_REGISTER = f'{MAIN_PAGE}api/auth/register'
    API_USER = f'{MAIN_PAGE}api/auth/user'


# Этот номер окно заказа показывает, пока сервер не вернул настоящий
TEMPORARY_ORDER_NUMBER = '9999'
