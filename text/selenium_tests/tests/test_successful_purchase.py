from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.wait import WebDriverWait
from locators.locators import LoginPageLocators, ProductPageLocators, PlacingOrderLocators  # Импортируем классы локаторов
from fixtures.fixture_driver import driver
import allure
from allure_commons.types import AttachmentType


@allure.title("Успешное оформление заказа одним товаром")
def test_successful_purchase(driver: WebDriver):
    with allure.step("Вход на сайт"):
        driver.get("https://www.saucedemo.com/")

    # Распаковываем кортеж с помощью *
    with allure.step("Авторизация пользователя с валидными данными"):
        driver.find_element(*LoginPageLocators.USERNAME_INPUT).send_keys("standard_user")
        driver.find_element(*LoginPageLocators.PASSWORD_INPUT).send_keys("secret_sauce")
        driver.find_element(*LoginPageLocators.LOGIN_BUTTON).click()
        driver.implicitly_wait(10)

    with allure.step("Добавление товара в корзину"):
        driver.find_element(*ProductPageLocators.add_bicycle_light).click()
        driver.find_element(*ProductPageLocators.add_to_cart).click()
        driver.implicitly_wait(10)

    with allure.step("Оформление заказа"):
        driver.find_element(*PlacingOrderLocators.button_placing_an_order).click()
        driver.implicitly_wait(10)
        driver.find_element(*PlacingOrderLocators.first_name_input).send_keys("Marina")
        driver.find_element(*PlacingOrderLocators.last_name_input).send_keys("Kirova")
        driver.find_element(*PlacingOrderLocators.post_code_input).send_keys("634030")
        driver.find_element(*PlacingOrderLocators.continue_button).click()
        driver.implicitly_wait(10)
    with allure.step("Заказ оформлен, вывод итогового сообщения"):
        driver.find_element(*PlacingOrderLocators.finish_button).click()
        driver.implicitly_wait(10)
        delivery_text= "Your order has been dispatched, and will arrive just as fast as the pony can get there!"
        assert driver.find_element(*PlacingOrderLocators.order_placed).text == delivery_text, \
            f"Фактический текст сообщения об успешном завершении покупки{delivery_text} не совпадает с ожидаемым {driver.find_element(*PlacingOrderLocators.order_placed).text}"