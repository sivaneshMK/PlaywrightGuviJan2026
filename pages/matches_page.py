class MatchesPage:

    def __init__(self, page):
        self.page=page

        #locators
        self.matches_tab= "MATCHES"
        self.ipl_quick_access = "IPL Auction"
        self.page_heading = "IPL Auction"

    def click_on_quick_access(self):
        #self.page.get_by_role(role='link', name=self.matches_tab, exact=True).click()
        #self.page.get_by_role(role='link', name=self.ipl_quick_access, exact=True).click()
        self.page.locator("//p[contains(text(),'IPL Auction')]").click()

    def get_page_text(self):
        value =self.page.get_by_role("heading", name=self.page_heading).text_content()
        print(value)
        return value
