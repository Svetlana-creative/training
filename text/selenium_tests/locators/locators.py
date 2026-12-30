from selenium.webdriver.common.by import By

class LoginPageLocators:
    """Локаторы для страницы авторизации."""
    USERNAME_INPUT = (By.CSS_SELECTOR, 'input[data-test="username"]') #локатор ввода логина
    PASSWORD_INPUT = (By.CSS_SELECTOR, 'input[data-test="password"]') # локатор ввода пароля
    LOGIN_BUTTON = (By.CSS_SELECTOR, 'input[class="submit-button btn_action"]') # локатор кнопки, чтобы залогиниться
    ERROR_MESSAGE = (By.CSS_SELECTOR, 'div[class="error-message-container error"]') # локатор сообщения об ошибка при вводе некорректных данных


class ProductPageLocators:
    """Локаторы страницы товаров."""
    add_bicycle_light = (By.CSS_SELECTOR, 'button#add-to-cart-sauce-labs-bike-light') # локатор добавления в корзину велосипедного фонарика
    add_black_T_shirt = (By.CSS_SELECTOR, 'button[id="add-to-cart-sauce-labs-bolt-t-shirt"]') # локатор добавления в корзину черной футболки
    add_backpack = (By.CSS_SELECTOR, 'button[id="add-to-cart-sauce-labs-backpack"]') # локатор добавления в корзину рюкзака
    add_to_cart = (By.CSS_SELECTOR, 'a.shopping_cart_link') # локатор кнопки корзины

class DeleteTrashLocators:
    del_bicycle_light = (By.CSS_SELECTOR, 'button#remove-sauce-labs-bike-light')  # локатор удаления из корзины велосипедного фонарика
    del_black_T_shirt = (By.CSS_SELECTOR, 'button#remove-sauce-labs-bolt-t-shirt')  # локатор удаления из корзины черной футболки
    del_backpack = (By.CSS_SELECTOR, 'button#remove-sauce-labs-backpack')  # локатор удаления из корзины рюкзака

class PlacingOrderLocators:
    """Локаторы оформления заказа."""
    button_placing_an_order = (By.CSS_SELECTOR, 'button#checkout') # локатор кнопки оформления заказа
    first_name_input = (By.CSS_SELECTOR, 'input#first-name') # локатор поля ввода имени для доставки
    last_name_input = (By.CSS_SELECTOR, 'input#last-name') # локатор поля ввода фамилии для доставки
    post_code_input = (By.CSS_SELECTOR, 'input#postal-code') # локатор поля ввода индекса для доставки
    message_error=(By.CSS_SELECTOR, 'div [class="error-message-container error"]') # локатор сообщения об ошибке при вводе некорректных данных
    total_cost = (By.CSS_SELECTOR, 'div.summary_total_label') # локатор итоговой стоимости заказа
    continue_button = (By.CSS_SELECTOR, 'input#continue') # локатор кнопки "Продолжить"
    finish_button = (By.CSS_SELECTOR, 'button#finish') # локатор кнопки "Финиш"
    order_placed = (By.CSS_SELECTOR, 'div.complete-text') # локатор надписи "Ваш заказ отправлен"
    back_home_button = (By.CSS_SELECTOR, 'button#back-to-products') # локатор кнопки "Назад домой"

