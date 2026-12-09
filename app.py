
import os
import json
from urllib.parse import urlparse

from automation.browser import create_browser
from automation.elements import get_links, get_input_fields
from automation.navigation import check_all_links
from automation.forms import get_buttons, get_forms
from automation.screenshots import capture_screenshot
from utils.helpers import save_results_to_csv
from ai.gemini_client import ask_gemini


# 1. GET WEBSITE URL
website_url = input("\nEnter website URL: ").strip()

if not website_url:
    print("Please enter a website URL.")
    raise SystemExit

if not urlparse(website_url).scheme:
    website_url = "https://" + website_url

parsed_url = urlparse(website_url)

if parsed_url.scheme not in ("http", "https") or not parsed_url.netloc:
    print("Invalid URL. Please enter a valid HTTP or HTTPS URL.")
    raise SystemExit


driver = create_browser()

try:
    # 2. OPEN WEBSITE
    print("\nOpening website:", website_url)
    driver.get(website_url)

    print("Website Title:", driver.title)

    # 3. DETECT LINKS
    print("\n--- LINK DETECTION ---")
    links = get_links(driver)
    print("Total Links:", len(links))

    # 4. CHECK LINKS
    print("\n--- LINK TESTING ---")
    link_results = check_all_links(links)

    working = sum(
        1 for result in link_results
        if result["status"] == "WORKING"
    )

    broken = sum(
        1 for result in link_results
        if result["status"] == "BROKEN"
    )

    errors = sum(
        1 for result in link_results
        if result["status"] == "ERROR"
    )

    print("Working:", working)
    print("Broken:", broken)
    print("Errors:", errors)

    save_results_to_csv(link_results)

    # 5. DETECT BUTTONS
    print("\n--- BUTTON DETECTION ---")
    buttons = get_buttons(driver)
    print(json.dumps(buttons, indent=4))

    # 6. DETECT FORMS
    print("\n--- FORM DETECTION ---")
    forms = get_forms(driver)
    print(json.dumps(forms, indent=4))

    # 7. DETECT INPUT FIELDS
    print("\n--- INPUT FIELD DETECTION ---")
    input_fields = get_input_fields(driver)
    print(json.dumps(input_fields, indent=4))

    # 8. SCREENSHOT
    print("\n--- SCREENSHOT ---")
    capture_screenshot(driver, "website_scan")

    # 9. PREPARE WEBSITE DATA FOR GEMINI
    website_data = {
        "url": website_url,
        "title": driver.title,
        "links": links,
        "buttons": buttons,
        "forms": forms,
        "input_fields": input_fields,
        "link_test_summary": {
            "working": working,
            "broken": broken,
            "errors": errors
        }
    }

finally:
    driver.quit()
    print("\nBrowser Closed Successfully.")


# 10. GEMINI AI ANALYSIS
print("\n--- GEMINI WEBSITE TEST GENERATION ---")

prompt = f"""
You are an expert software testing engineer.

Analyze this actual website scanning data:

{json.dumps(website_data, indent=2)}

Generate relevant test cases based on the detected elements.

Include:
1. Test Case ID
2. Test Scenario
3. Test Steps
4. Expected Result
5. Priority

Cover:
- Navigation and links
- Buttons
- Forms and input validation
- Login or registration only if relevant elements exist
- Basic UI checks

Do not invent features that are not supported by the detected data.
Clearly mark assumptions where necessary.

Generate at least 5 useful test cases.
"""

ai_response = ask_gemini(prompt)

print("\n--- AI GENERATED TEST CASES ---")
print(ai_response)

os.makedirs("reports", exist_ok=True)

with open(
    "reports/ai_test_cases.txt",
    "w",
    encoding="utf-8"
) as file:
    file.write(str(ai_response))

print("\nAI Test Cases saved to reports/ai_test_cases.txt")
