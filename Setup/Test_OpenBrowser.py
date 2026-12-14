from playwright.sync_api import Page
import time

def test_Openbrowser(page : Page):
    page.goto("https://www.google.com")
    print("google application is opened successfully")
    time.sleep(5)



