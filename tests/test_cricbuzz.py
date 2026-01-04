import time

import pytest
from playwright.sync_api import sync_playwright, expect

from pages.ipl_actions_page import IPLActionsPage
from pages.matches_page import MatchesPage


def test_cricBuzz():
    # which works naturally with pytest(similar to selenium style)
    # start method is used to start the sync playwright() otherwise the sync_playwright()
    # wont perform any operations
    '''
    sync_playwright()
    |
    start()
    |
    playwright services starts
    |
    Browser engines becomes available

    :return:
    '''
    playwright = sync_playwright().start()
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    '''
    like a fresh browser profile
    incognito window
    separate session
    No shared cookies, cache, local storage
    
    New_page()
    
    one browser tab
    one web page 
    '''
    page = context.new_page()
    page.goto("https://www.cricbuzz.com/")
    page.get_by_role("link", name="Live Scores").click()
    page.get_by_role("link", name="Live Score |").first.click()
    page.get_by_role("link", name="Teams", exact=True).hover()
    page.get_by_role("link", name="Scorecard").click()
    page.get_by_role("link", name="Squads").click()
    with page.expect_popup() as page1_info:
        page.get_by_role("link", name="Points Table").click()
    page1 = page1_info.value
    page1.get_by_role("link", name="Squads").click()
    page1.get_by_role("link", name="Photos").click()
    page1.get_by_role("link", name="Stats").click()
    page1.get_by_role("link", name="Venues").click()

    # ---------------------
    context.close()
    browser.close()

def test_quick_access(page):
    matches_page = MatchesPage(page)
    ipl_auctions_page = IPLActionsPage(page)
    matches_page.click_on_quick_access()
    time.sleep(5)
    page.wait_for_load_state("load")
    page.wait_for_load_state("domcontentloaded")
    page.wait_for_load_state("networkidle")
    #expect(matches_page.get_page_text()).to_contain_text("IPL Auction 2026")
    assert matches_page.get_page_text() == "IPL Auction 2026"
    ipl_auctions_page.select_tournament("WPL")
    ipl_auctions_page.click_on_ad()
    time.sleep(10)