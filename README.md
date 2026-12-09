# AI Website Testing Agent

An AI-powered website testing tool built with **Python, Selenium, Requests, and Google Gemini AI**. It allows users to enter a website URL, scan webpage elements, check links, and generate AI-powered test cases.

## 🚀 Project Overview

The AI Website Testing Agent aims to simplify website testing by combining browser automation with AI-based test case generation.

Users can enter a website URL, and the application scans the webpage to identify important elements and generate relevant testing scenarios.

## ✨ Features Implemented

### 1. Dynamic Website URL Input
- Users can enter their own website URL.
- Supports HTTP and HTTPS websites.
- Opens the entered website using Selenium Chrome WebDriver.

### 2. Website Scanning
- Detects website title.
- Extracts webpage links.
- Identifies buttons.
- Detects HTML forms.
- Extracts input fields.

### 3. Broken Link Detection
- Checks detected links using Python Requests.
- Identifies working links.
- Detects broken links.
- Reports request errors.
- Generates a CSV report.

### 4. Button Detection
- Identifies buttons on webpages.
- Checks button visibility.
- Checks whether buttons are enabled.

### 5. Form Detection
- Extracts form actions.
- Identifies form methods.
- Checks form visibility.

### 6. Screenshot Capture
- Automatically captures website screenshots.
- Stores screenshots in the reports directory.

### 7. Gemini AI Integration
- Integrates Google Gemini API.
- Analyzes detected website elements.
- Generates website-specific test cases.
- Supports positive, negative, validation and UI test scenarios.

### 8. Report Generation
- Exports link-testing results into CSV.
- Saves AI-generated test cases in a text file.
- Stores screenshots for later inspection.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Selenium | Browser automation |
| Google Gemini AI | AI test case generation |
| Requests | HTTP link validation |
| Pandas | Data analysis (planned usage) |
| CSV | Test result export |
| python-dotenv | Environment variable management |
| Chrome WebDriver | Browser automation |

## 📁 Project Structure

```text
AI-Website-Testing-Agent/
│
├── ai/
│   ├── __init__.py
│   └── gemini_client.py
│
├── automation/
│   ├── __init__.py
│   ├── browser.py
│   ├── elements.py
│   ├── navigation.py
│   ├── forms.py
│   ├── waits.py
│   └── screenshots.py
│
├── tests/
│   └── __init__.py
│
├── utils/
│   ├── __init__.py
│   └── helpers.py
│
├── reports/
│   ├── screenshots/
│   ├── logs/
│   ├── link_test_results.csv
│   └── ai_test_cases.txt
│
├── app.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

## ⚙️ Installation and Setup

### Prerequisites

- Python 3.9 or later
- Google Chrome
- Git
- Google Gemini API key

### Step 1: Clone the repository

```bash
git clone https://github.com/manishlalwani123/Testing_agent.git
```

### Step 2: Navigate to the project

```bash
cd Testing_agent
```

### Step 3: Create a virtual environment

```bash
python -m venv venv
```

### Step 4: Activate the virtual environment

**Windows CMD:**

```cmd
venv\Scripts\activate
```

### Step 5: Install dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 6: Configure Gemini API

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Get your API key from:

https://aistudio.google.com/app/apikey

Never upload your `.env` file or expose your API key publicly.

### Step 7: Run the application

```bash
python app.py
```

Enter a website URL when prompted.

Example:

```text
Enter website URL: https://the-internet.herokuapp.com/
```

The application will scan the website, check links, detect webpage elements, capture a screenshot and request test cases from Gemini AI.

## 📊 Generated Reports

The application currently generates:

| File | Description |
|---|---|
| `link_test_results.csv` | Link checking results |
| `ai_test_cases.txt` | Gemini-generated test cases |
| `reports/screenshots/` | Website screenshots |

## 🔐 Security

- API keys are stored in environment variables.
- `.env` is excluded through `.gitignore`.
- Virtual environments are excluded from version control.
- Only test websites that you own or have permission to inspect.
- Avoid submitting forms or triggering destructive actions during automated testing.

## 🗺️ Upcoming Features

The following features are planned for future versions:

- [ ] Streamlit web dashboard.
- [ ] Automatic button clicking and validation.
- [ ] Automated form testing with valid and invalid inputs.
- [ ] More comprehensive navigation testing.
- [ ] Screenshot comparison and visual regression testing.
- [ ] Actual PASS/FAIL reporting for executed test cases.
- [ ] AI-powered failure analysis.
- [ ] HTML test reports with screenshots and error details.
- [ ] Test execution history.
- [ ] Downloadable reports.
- [ ] More robust handling of dynamic websites.

## 🎯 Project Goal

The goal is to build a reliable AI-powered website testing platform that helps developers and testers identify website issues, automate repetitive testing tasks and generate useful test reports.

## 👨‍💻 Author

**Manish Lalwani**

GitHub: https://github.com/manishlalwani123

---

*This project is currently under development. Features listed under Upcoming Features are planned and are not yet implemented.*
