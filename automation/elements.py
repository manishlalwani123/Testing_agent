
from selenium.webdriver.common.by import By


def get_links(driver):
    """Find all links on the current webpage."""
    links = driver.find_elements(By.TAG_NAME, "a")

    results = []

    for link in links:
        results.append({
            "text": link.text.strip(),
            "url": link.get_attribute("href")
        })

    return results


def get_buttons(driver):
    """Find all buttons."""
    buttons = driver.find_elements(By.TAG_NAME, "button")

    results = []

    for button in buttons:
        results.append({
            "text": button.text.strip(),
            "type": button.get_attribute("type")
        })

    return results


def get_input_fields(driver):
    """Find all input fields."""
    inputs = driver.find_elements(By.TAG_NAME, "input")

    results = []

    for field in inputs:
        results.append({
            "type": field.get_attribute("type"),
            "name": field.get_attribute("name"),
            "placeholder": field.get_attribute("placeholder")
        })

    return results


def get_forms(driver):
    """Find all forms."""
    forms = driver.find_elements(By.TAG_NAME, "form")

    return len(forms)
