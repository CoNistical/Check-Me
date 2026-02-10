'''
A script that uses Selenium with undetected-chromedriver to visit a webpage and ensure all dynamic content is loaded.
That way to dont have to visit a potentially malicious website from a regular browser.

All credits to - https://github.com/ultrafunkamsterdam for creating undetected-chromedriver

Things to potentially add:
- Better error handling and logging
- More sophisticated page load detection instead of fixed sleep timer (WebDriverWait?!)
'''

from colorama import Fore, Back, Style, init
import time
import sys
import os
import pyfiglet
import undetected_chromedriver as uc

# Suppress traceback for cleaner output
# Need to find a better way to handle errors later - might need to create function (https://stackoverflow.com/questions/27674602/hide-traceback-unless-a-debug-flag-is-set)
sys.tracebacklimit = 0

def main(URL):
    sleep = time.sleep
   
    driver = None

    options = uc.ChromeOptions()
    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_argument("--incognito")
    options.add_argument("--disable-gpu")
    options.add_argument("--disable-software-rasterizer")
    # Connecting to mitmproxy -- Make sure it is running before you start the script
    options.add_argument("--proxy-server=http://127.0.0.1:8080")
    options.add_argument("--ignore-certificate-errors")
    options.add_argument("--allow-insecure-localhost")
    options.add_argument("--disable-quic")

    # Reduce Chrome noise -- idk if this actually works of not (Thanks GPT I guess?!?!?!!)
    options.add_argument("--disable-background-networking")
    options.add_argument("--disable-sync")
    options.add_argument("--disable-translate")
    options.add_argument("--metrics-recording-only")
    options.add_argument("--disable-default-apps")
    
    # Additional preferences
    prefs = {
        # We have to allow javascript for most websites to load properly -- in the past you could use --disable-javascript but that was removed in newer versions of Chrome.
        "profile.default_content_setting_values.javascript": 1,
    }
    options.add_experimental_option("prefs", prefs)

    try:
        driver = uc.Chrome(options=options, version_main=143)
        # https://chromedevtools.github.io/devtools-protocol/tot/Page/#method-setDownloadBehavior -- preventing downloads
        params = {
            "behavior": "deny",
        }
        driver.execute_cdp_cmd("Browser.setDownloadBehavior", params)
        driver.get(URL)

        # Wait for the entire page to load
        # I should probably implement a better way to check if the page is fully loaded but since we are not fully automating anything this is fine -- FOR NOW!!
        sleep(100)

    finally:
        if driver:
            try:
                driver.quit()
            # This currently does not work - need to figure out why, but it does not affect the functionality of the script
            except OSError:
                print(Fore.RED + "Driver quit failed, continuing...")

if __name__ == "__main__":
    import argparse

    p = argparse.ArgumentParser()
    p.add_argument("--url", "-u", help="URL for the provided website", type=str, required=True)
    ascii_text = pyfiglet.figlet_format("Check-Me", font="poison", width=200)
    print(Fore.MAGENTA + ascii_text)
    print(Fore.WHITE + "[+] Created by: Cody Brandt [+]")
    print(Fore.WHITE + "[+] A sandbox like selenium browser that routes traffic through a proxy [+]")
    a = p.parse_args()
    main(a.url)