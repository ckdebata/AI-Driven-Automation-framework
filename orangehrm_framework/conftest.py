from utils.logger import logger
import os
import sys

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), os.pardir))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

import pytest
from playwright.sync_api import sync_playwright

@pytest.fixture(scope="session")
def browser_context():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()

        api_calls = []

        def log_response(response):
            if "/api/" in response.url:
                api_calls.append(response.url)
                logger.info(f"API called: {response.url}")
                logger.info(f"Status: {response.status}")
                try:
                    logger.info(f"Response body: {response.json()}")
                except:
                    logger.info(f"Response text: {response.text()}")

        context.on("response", log_response)

        yield context

        if not api_calls:
            print(" No API called")

        context.close()
        browser.close()