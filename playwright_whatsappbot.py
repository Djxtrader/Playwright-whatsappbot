from playwright.sync_api import sync_playwright
import pandas as pd
import os
import time
import urllib.parse

AUTH_FILE = "auth/auth.json"

os.makedirs("auth", exist_ok=True)

contacts = pd.read_excel("Whatsapp.xlsx")

print("\n===== Contacts Loaded =====")
print(contacts)
print("============================\n")

with sync_playwright() as p:

    browser = p.chromium.launch(headless=False)

    if os.path.exists(AUTH_FILE):
        context = browser.new_context(storage_state=AUTH_FILE)
    else:
        context = browser.new_context()

    page = context.new_page()
    page.goto("https://web.whatsapp.com")

    def wait_for_login(timeout_ms=120000):
        """Try several known selectors since WhatsApp changes its DOM often."""
        selectors = [
            "#side",                                  # main chat panel, stable for years
            'div[aria-label="Chat list"]',
            'div[data-testid="chat-list"]',
            'div[contenteditable="true"][data-tab="3"]',  # search box
        ]
        print("Waiting for login... scan the QR code now if prompted.")
        start = time.time()
        while (time.time() - start) * 1000 < timeout_ms:
            for sel in selectors:
                if page.locator(sel).count() > 0:
                    print(f"Login detected via selector: {sel}")
                    return True
            time.sleep(1)
        return False

    logged_in = wait_for_login()

    if not logged_in:
        page.screenshot(path="debug_login_timeout.png")
        print("Could not confirm login. Saved debug_login_timeout.png — check it to see what's on screen.")
        browser.close()
        raise SystemExit("Login not detected. Aborting.")

    # Save session only if this was a fresh login
    if not os.path.exists(AUTH_FILE):
        context.storage_state(path=AUTH_FILE)
        print("Login saved! You won't need to scan again next time.")

    print("WhatsApp Ready!\n")

    for index, row in contacts.iterrows():
        name = row["Name"]
        number = str(row["contact"]).strip()
        message = str(row["Message"])

        if not number.startswith("91"):
            number = "91" + number

        encoded_message = urllib.parse.quote(message)
        url = f"https://web.whatsapp.com/send?phone={number}&text={encoded_message}"

        print(f"Sending to {name} ({number})...")
        page.goto(url)

        try:
            page.wait_for_selector('div[contenteditable="true"][data-tab="10"]', timeout=20000)
            time.sleep(2)
            page.keyboard.press("Enter")
            time.sleep(3)
            print(f"✅ Sent to {name}")
        except Exception as e:
            page.screenshot(path=f"debug_fail_{name}.png")
            print(f"❌ Failed to send to {name}: {e} (see debug_fail_{name}.png)")

    print("\nAll messages processed!")
    input("Press Enter to Close...")
    browser.close()

