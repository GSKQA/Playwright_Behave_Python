
from playwright.sync_api import sync_playwright
from behave.model_core import Status
from datetime import datetime
import os

def before_scenario(context, scenario):

    context.playwright = sync_playwright().start()

    context.browser = context.playwright.chromium.launch(
        headless=False
    )

    context.browser_context = context.browser.new_context()
    context.page = context.browser_context.new_page()

    context.timestamp = datetime.now().strftime(
        "%Y%m%d_%H%M%S_%f"
    )

    os.makedirs("test-results", exist_ok=True)

    print(f"Before Scenario: {scenario.name}")
    print(f"Timestamp: {context.timestamp}")


def after_scenario(context, scenario):

    context.browser_context.close()
    context.browser.close()
    context.playwright.stop()


def before_step(context, step):

    print(f"Before Step: {step.keyword} {step.name}")
    print(f"Before Step: {step.keyword} {step.name}")



def after_step(context, step):

    print("========== AFTER STEP STARTED ==========")
    print(f"Step: {step.name}")
    print(f"Status: {step.status}")

    if step.status in (Status.failed, Status.error):
        print("FAILED STEP DETECTED!")
        try:
            os.makedirs("test-results", exist_ok=True)
            screenshot_path = os.path.abspath(f"test-results/{step.name}_failed_{context.timestamp}.png")
            print(f"Screenshot path: {screenshot_path}")
            context.page.screenshot(path=screenshot_path,full_page=True,timeout=10000)
            print("SCREENSHOT SUCCESSFULLY CAPTURED!")
        except Exception as e:
            print(f"SCREENSHOT CAPTURE ERROR: {e}")

    print("========== AFTER STEP COMPLETED ==========")
