
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def get_buttons(driver):
    """Find all buttons on the webpage."""

    buttons = driver.find_elements(By.TAG_NAME, "button")

    results = []

    for button in buttons:
        results.append({
            "text": button.text.strip(),
            "enabled": button.is_enabled(),
            "displayed": button.is_displayed()
        })

    return results


def get_forms(driver):
    """Find all forms on the webpage."""

    forms = driver.find_elements(By.TAG_NAME, "form")

    results = []

    for form in forms:
        results.append({
            "action": form.get_attribute("action"),
            "method": form.get_attribute("method"),
            "displayed": form.is_displayed()
        })

    return results


def test_button_click(driver, button):
    """Test whether a button can be clicked."""

    try:
        if button.is_displayed() and button.is_enabled():
            button.click()
            return "CLICK SUCCESSFUL"

        return "BUTTON NOT AVAILABLE"

    except Exception as error:
        return f"CLICK FAILED: {error}"


def test_add_element_button(driver):
    """Test Add Element button functionality."""

    driver.get(
        "https://the-internet.herokuapp.com/add_remove_elements/"
    )

    try:
        add_button = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable(
                (By.XPATH, "//button[text()='Add Element']")
            )
        )

        add_button.click()

        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located(
                (By.CLASS_NAME, "added-manually")
            )
        )

        print("Add Element Test: PASSED")
        print("New element created successfully.")

        return "PASSED"

    except Exception as error:
        print("Add Element Test: FAILED", error)
        return "FAILED"
