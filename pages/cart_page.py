from locators.cart_locators import (
    CartLocators
)


class CartPage:

    def __init__(
        self,
        page
    ):

        self.page = page

    def open_cart(
        self
    ):

        self.page.locator(
            CartLocators.CART_ICON
        ).click()