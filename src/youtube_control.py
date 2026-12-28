
import subprocess
import re
from urllib.parse import urlencode
from playwright.sync_api import sync_playwright


playwright = None
browser = None
page = None


def get_page():

    global playwright, browser, page

    if browser is None or not browser.is_connected():

        playwright = sync_playwright().start()

        browser = playwright.chromium.launch(
            headless=False
        )

        page = browser.new_page()

    if page is None or page.is_closed():
        page = browser.new_page()

    return page


def control_youtube(text):

    text = text.lower().strip()

    if "open youtube" in text:

        tab = get_page()
        tab.goto("https://www.youtube.com/")

        return "Opening YouTube."

    if "youtube" in text and "play" in text:

        query = re.sub(
            r"\b(play|on|youtube)\b",
            "",
            text
        ).strip(" .?!")

        if not query:
            return "Which song would you like?"

        url = (
            "https://www.youtube.com/results?"
            + urlencode({"search_query": query})
        )

        try:

            tab = get_page()

            tab.goto(
                url,
                wait_until="domcontentloaded"
            )

            video = tab.locator(
                "ytd-video-renderer a#video-title"
            ).first

            video.wait_for(
                state="visible",
                timeout=15000
            )

            title = video.get_attribute("title") or query

            video.click()

            tab.wait_for_url(
                "**/watch?**",
                timeout=15000
            )

            print("Selected video:", title)

            return f"Opening {title} on YouTube."

        except Exception as error:

            print("YouTube error:", error)

            return "Unable to start YouTube playback."

    return None
