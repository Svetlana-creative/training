from selenium.webdriver.common.by import By


class LoginPageLocators:
    """Локаторы для страницы авторизации."""
    USERNAME_INPUT = (By.CSS_SELECTOR, 'input[data-test="username"]')
    PASSWORD_INPUT = (By.CSS_SELECTOR, 'input[data-test="password"]')
    SUBMIT_BUTTON = (By.CSS_SELECTOR, 'input[class="submit-button btn_action"]')
    ERROR_MESSAGE = (By.CSS_SELECTOR, 'div[class="error-message-container error"]')

class ProductPageLocators:
    """Локаторы страницы товаров."""
    add_bicycle_light = (By.CSS_SELECTOR, 'button#add-to-cart-sauce-labs-bike-light')
    add_black_T_shirt = (By.CSS_SELECTOR, 'button[id="add-to-cart-sauce-labs-bolt-t-shirt"]')
    add_backpack = (By.CSS_SELECTOR, 'button[id="add-to-cart-sauce-labs-backpack"]')
    add_to_cart = (By.CSS_SELECTOR, 'a.shopping_cart_link')

class PlacingOrderLocators:
    """Локаторы корзины."""
    button_placing_an_order = (By.CSS_SELECTOR, 'button#checkout')
    first_name_input = (By.CSS_SELECTOR, 'input#first-name')
    last_name_input = (By.CSS_SELECTOR, 'input#last-name')
    post_code_input = (By.CSS_SELECTOR, 'input#postal-code')
    continue_input = (By.CSS_SELECTOR, 'input#continue')

