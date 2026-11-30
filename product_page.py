from base_page import BasePage
from locators import ProductPageLocators


class ProductPage(BasePage):
    def add_product_to_basket(self):
        add_button = self.browser.find_element(*ProductPageLocators.ADD_TO_BASKET_BUTTON)
        add_button.click()

    def should_be_product_added_to_basket(self):
        product_name = self.browser.find_element(*ProductPageLocators.PRODUCT_NAME).text
        alert_product_name = self.browser.find_element(*ProductPageLocators.ALERT_PRODUCT_NAME).text
        assert product_name == alert_product_name, (
            f"Expected product name '{product_name}' in basket alert, got '{alert_product_name}'"
        )

    def should_be_basket_price_equal_to_product_price(self):
        product_price = self.browser.find_element(*ProductPageLocators.PRODUCT_PRICE).text
        basket_price = self.browser.find_element(*ProductPageLocators.ALERT_BASKET_PRICE).text
        assert product_price == basket_price, (
            f"Expected basket price '{product_price}', got '{basket_price}'"
        )