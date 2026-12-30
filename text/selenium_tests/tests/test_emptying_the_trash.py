import time
from selenium.webdriver.remote.webdriver import WebDriver
from locators.locators import LoginPageLocators, ProductPageLocators, DeleteTrashLocators, PlacingOrderLocators  # Импортируем классы локаторов
from fixtures.fixture_driver import driver

def test_successful_purchase(driver: WebDriver):
    driver.get("https://www.saucedemo.com/")

    # Распаковываем кортеж с помощью *
    driver.find_element(*LoginPageLocators.USERNAME_INPUT).send_keys("standard_user")
    driver.find_element(*LoginPageLocators.PASSWORD_INPUT).send_keys("secret_sauce")
    driver.find_element(*LoginPageLocators.LOGIN_BUTTON).click()
    driver.implicitly_wait(10)
    driver.find_element(*ProductPageLocators.add_bicycle_light).click()
    driver.find_element(*ProductPageLocators.add_black_T_shirt).click()
    driver.find_element(*ProductPageLocators.add_to_cart).click()
    driver.implicitly_wait(10)
    remove_buttons = driver.find_elements(*DeleteTrashLocators.empty_trash)
    for btn in remove_buttons:
        if "Remove" in btn.text:
            btn.click()
            time.sleep(0.3)

    driver.find_element(*PlacingOrderLocators.button_placing_an_order).click()
    driver.implicitly_wait(10)
    driver.find_element(*PlacingOrderLocators.first_name_input).send_keys("Marina")
    driver.find_element(*PlacingOrderLocators.last_name_input).send_keys("Kirova")
    driver.find_element(*PlacingOrderLocators.post_code_input).send_keys("634030")
    driver.find_element(*PlacingOrderLocators.continue_button).click()
    driver.implicitly_wait(10)
    assert driver.find_element(*PlacingOrderLocators.total_cost).text == "Total: $0.00",\
        f"Фактическая итоговая сумма в корзине {"Total: $0.00"} не совпадает с ожидаемой {driver.find_element(*PlacingOrderLocators.total_cost).text} "
