
class IPLActionsPage():
    def __init__(self, page):
        self.page = page
        self.tournament_filter_dropdown = "//div[@title='Click here to change Tournament']/select"
        self.second_ad_iframe = "(//iframe[@title='3rd party ad content'])[1]"
        self.iframe_content = ".ns-uhgf3-e-2.svg-anchor"
    def select_tournament(self, option):
        self.page.select_option(self.tournament_filter_dropdown, value=option)

    def click_on_ad(self):
        self.page.frame_locator(self.second_ad_iframe).locator(self.iframe_content).click()