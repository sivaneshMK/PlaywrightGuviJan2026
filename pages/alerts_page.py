class AlertPage():
    def __init__(self, page):
        self.page= page
        self.confirm_button = "#confirmButton"
        self.prompt_button = "#promtButton"

    def click_on_clickme_button(self):
        self.page.locator(self.confirm_button).click()

    def click_on_promt_button(self):
        self.page.locator(self.prompt_button).click()

