
import os
from datetime import datetime


def capture_screenshot(driver, test_name):
    """Capture screenshot and save it in reports/screenshots."""

    folder = "reports/screenshots"
    os.makedirs(folder, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    filename = f"{test_name}_{timestamp}.png"
    file_path = os.path.join(folder, filename)

    success = driver.save_screenshot(file_path)

    if success:
        print(f"Screenshot saved: {file_path}")
        return file_path

    print("Screenshot capture failed.")
    return None
