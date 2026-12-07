# 🛒 SauceDemo E-Commerce Automation Testing Project

## 📌 Project Overview

This project focuses on automating the functional testing of the SauceDemo E-Commerce website using **Python, Selenium WebDriver, and Pytest**.

The main objective is to validate the functionality of an e-commerce application, including login, product listing, product sorting, shopping cart, checkout, order completion, and logout.

This project contains **40 test cases covering 15 different modules** to ensure the basic functionality of the application works as expected.

🌐 **Application Under Test:** https://www.saucedemo.com/

---

## 🎯 Project Objectives

- Automate the main functionalities of an e-commerce website.
- Validate positive and negative test scenarios.
- Perform functional and end-to-end testing.
- Understand Selenium WebDriver automation.
- Execute test cases using Pytest.
- Generate test execution reports.

---

## 🛠️ Tools & Technologies Used

| Tool / Technology | Purpose |
|---|---|
| Python | Programming Language |
| Selenium WebDriver | Browser Automation |
| Pytest | Test Framework |
| Google Chrome | Web Browser |
| VS Code | Code Editor |
| HTML | Test Execution Reports |
| Git & GitHub | Version Control |

---

## 📂 Project Structure

```text
SauceDemo-Automation-Testing/
│
├── test_cases/
│   └── test_saucedemo.py
│
├── reports/
│   └── report.html
│
├── screenshots/
│
├── requirements.txt
│
├── README.md
│
└── .gitignore
```

---

## 🧪 Test Case Coverage

A total of **40 test cases** are included in this project across 15 modules.

| S.No. | Module | Test Cases |
|---|---|---:|
| 1 | Login Module | 5 |
| 2 | Product Listing | 3 |
| 3 | Product Sorting | 3 |
| 4 | Product Details | 2 |
| 5 | Shopping Cart | 4 |
| 6 | Checkout Information | 4 |
| 7 | Checkout Overview | 3 |
| 8 | Order Completion | 2 |
| 9 | Logout | 2 |
| 10 | Reset App State | 2 |
| 11 | Navigation | 2 |
| 12 | UI Testing | 2 |
| 13 | Security Testing | 2 |
| 14 | End-to-End Testing | 2 |
| 15 | Different User Types | 2 |
| | **Total** | **40** |

### 🔍 Major Functionalities Tested

- Login with valid and invalid credentials.
- Locked-out user validation.
- Product name and price verification.
- Product sorting (A-Z and Z-A).
- Product sorting by price.
- Add and remove products from cart.
- Checkout information validation.
- Checkout price and tax calculation.
- Order completion and confirmation.
- Logout and login again.
- Reset application state.
- Navigation between pages.
- Session and basic security checks.
- Complete end-to-end shopping workflow.

---

## 🔑 Test Credentials

SauceDemo provides predefined demo accounts.

**Standard User**

```text
Username: standard_user
Password: secret_sauce
```

**Other Test Users**

```text
problem_user
performance_glitch_user
locked_out_user
```

Password for the demo accounts:

```text
secret_sauce
```

---

## ⚙️ Installation & Setup

### Step 1: Install Python

Download Python from:

https://www.python.org/downloads/

Verify installation:

```bash
python --version
```

### Step 2: Install VS Code

Download Visual Studio Code:

https://code.visualstudio.com/

Install the Python extension in VS Code.

### Step 3: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

Navigate to the project folder:

```bash
cd SauceDemo-Automation-Testing
```

### Step 4: Install Required Libraries

```bash
pip install -r requirements.txt
```

### Step 5: Run Automation Test Cases

```bash
pytest -v
```

To run a particular test file:

```bash
pytest -v test_cases/test_saucedemo.py
```

---

## 📊 Test Execution Report

To generate an HTML test execution report, install the Pytest HTML plugin:

```bash
pip install pytest-html
```

Run:

```bash
pytest -v --html=reports/report.html --self-contained-html
```

The HTML report will contain:

- Total test cases executed.
- Passed test cases.
- Failed test cases.
- Skipped test cases.
- Execution details.

---

## 📸 Screenshots

Screenshots of test execution results and automation workflows can be added here.

---

## 📈 Learning Outcomes

Through this project, I gained practical knowledge of:

- Python programming for automation testing.
- Selenium WebDriver commands.
- Locating web elements using ID, CSS Selector and Class Name.
- Handling dropdowns using Selenium Select.
- Using explicit waits.
- Writing assertions.
- Creating and executing test cases using Pytest.
- Performing functional, negative and end-to-end testing.
- Generating HTML test reports.

---

## 🚀 Future Enhancements

- Implement Page Object Model (POM).
- Add automatic screenshots on test failures.
- Generate advanced HTML test reports.
- Implement data-driven testing.
- Integrate the project with Jenkins.
- Add CI/CD automation using GitHub Actions.

---

## 👨‍💻 Author

**Name:** Your Name

**Role:** Aspiring Software Tester | Automation Testing Learner

**Skills:** Python | Selenium | Pytest | Manual Testing

---

## ⭐ Conclusion

This project demonstrates the practical implementation of web automation testing using Python, Selenium WebDriver, and Pytest.

It helped me understand how to automate real-world e-commerce workflows and validate application functionality through structured test cases.

**Thank you for visiting my project!**
