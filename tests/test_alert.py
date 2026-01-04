import time

from pages.alerts_page import AlertPage


def test_alert_popup(page1):
    alert_page = AlertPage(page1)
    #page1.on("dialog", lambda dialog: dialog.accept())
    page1.on("dialog", lambda dialog: dialog.accept("sivanesh"))
    alert_page.click_on_clickme_button()
    alert_page.click_on_promt_button()
    page1.screenshot(path="abcd.png", full_page=True)
    '''
    utility
    try to give dynamic file name with time stamp
    create step or function to attach the screen shot into a report
    '''
    time.sleep(5)

    '''
    difference
    on
    ---
    it will be applicable for all the alerts 
    that means it will be active after the alert is handled
    that means if your accept the alert using on 
    the same action is performed on the next alert automatically.
    
    once
    
    '''
