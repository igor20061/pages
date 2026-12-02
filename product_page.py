from base_page import BasePage
from locators import ProductPageLocators


class ProductPage(BasePage):
    def add_product_to_basket(self):
        add_button = self.browser.find_element(*ProductPageLocators.ADD_TO_BASKET_BUTTON)
        add_button.click()

    def get_product_name(self):
        return self.browser.find_element(*ProductPageLocators.PRODUCT_NAME).text

    def get_product_price(self):
        return self.browser.find_element(*ProductPageLocators.PRODUCT_PRICE).text

    def should_be_product_added_to_basket(self, expected_name):
        alert_product_name = self.browser.find_element(*ProductPageLocators.ALERT_PRODUCT_NAME).text
        assert expected_name == alert_product_name, (
            f"Expected product name '{expected_name}' in basket alert, got '{alert_product_name}'"
        )

    def should_be_basket_price_equal_to_product_price(self, expected_price):
        basket_price = self.browser.find_element(*ProductPageLocators.ALERT_BASKET_PRICE).text
        assert expected_price == basket_price, (
            f"Expected basket price '{expected_price}', got '{basket_price}'"
        )

    def should_not_be_success_message(self):
        assert self.is_not_element_present(*ProductPageLocators.SUCCESS_MESSAGE), (
            "Success message is presented, but should not be"
        )

    def should_message_disappear(self):
        assert self.is_disappeared(*ProductPageLocators.SUCCESS_MESSAGE), (
            "Success message did not disappear, but should have"
        )