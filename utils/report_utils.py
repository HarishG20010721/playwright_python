import os
import time
from playwright.sync_api import Page, Locator

def highlight_screenshot_and_log(page: Page, selector_or_locator, pdf: PDFReport,
                                 step_description, color="red", border=4, duration=1,
                                 screenshot_dir="screenshots"):

    if not os.path.exists(screenshot_dir):
        os.makedirs(screenshot_dir)

    # Highlight element
    if isinstance(selector_or_locator, Locator):
        selector_or_locator.evaluate(
            f"""(element) => {{
                const original = element.style.border;
                element.style.border = '{border}px solid {color}';
                setTimeout(() => {{
                    element.style.border = original;
                }}, {duration*1000});
            }}"""
        )
    else:
        page.eval_on_selector(
            selector_or_locator,
            f"""(element) => {{
                const original = element.style.border;
                element.style.border = '{border}px solid {color}';
                setTimeout(() => {{
                    element.style.border = original;
                }}, {duration*1000});
            }}"""
        )

    time.sleep(duration)

    # Take screenshot
    screenshot_path = f"{screenshot_dir}/{int(time.time())}.png"
    page.screenshot(path=screenshot_path)

    # Add step to PDF
    pdf.add_step(step_description, screenshot_path)
