from selenium.webdriver.remote.webdriver import WebDriver
from locators.locators import LoginPageLocators, ProductPageLocators, PlacingOrderLocators  # Импортируем классы локаторов
from fixtures.fixture_driver import driver


def test_successful_purchase(driver: WebDriver):
    driver.get("https://www.saucedemo.com/")

    # Распаковываем кортеж с помощью *
    driver.find_element(*LoginPageLocators.USERNAME_INPUT).send_keys("unknown_user")
    driver.find_element(*LoginPageLocators.PASSWORD_INPUT).send_keys("12345")
    driver.find_element(*LoginPageLocators.LOGIN_BUTTON).click()
    driver.implicitly_wait(10)
    message_error="Epic sadface: Username and password do not match any user in this service"
    assert driver.find_element(*LoginPageLocators.ERROR_MESSAGE).text == message_error, \
       f"Ожидаемое сообщение об ошибке {message_error} не совпадает с сообщением на экране {driver.find_element(*LoginPageLocators.ERROR_MESSAGE).text} "