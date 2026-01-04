'''
page.

autowait(implicit wait)
-------------------------
element to appear
element to be visible
element to be enabled
element to be stable

locator_based wait
-------------------
wait_for(state="visible")
wait_for(state="hidden")
wait_for(state="attached")
wait_for(state="detached")

navigation wait
----------------
wait_for_load_state("load")
wait_for_load_state("domcontentloaded")
wait_for_load_state("networkidle")

URL wait
----------
wait_for_url("/home/search")

time based wait
---------------
wait_for_timeout(3000)

Assertion wait
--------------
expect(matches_page.get_page_text()).to_contain_text("IPL Auction 2026")
auto retry until timeout

Frame wait
------------
wait_for_selector("iframe#id value")


'''