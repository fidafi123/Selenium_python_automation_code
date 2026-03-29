## Pytest HTML Report Generation 

### 1. Purpose

Generate an **HTML test report** and capture **screenshots on test failure** in a Selenium + Pytest automation framework.

---

###  2. Required Library

Install the HTML reporting plugin for pytest.

    pip install pytest-html


This plugin generates a detailed test report after execution.

---

###  3. Basic Command to Generate Report

Run tests with the HTML report option:

    pytest -v --browser chrome --html=reports/report.html


Explanation:

| Option                       | Meaning                               |
| ---------------------------- | ------------------------------------- |
| `-v`                         | Verbose test output                   |
| `--browser chrome`           | Custom argument for selecting browser |
| `--html=reports/report.html` | Stores report inside `reports` folder |

---

### 4. Project Folder Structure

Recommended structure:

```
TestFrameworkDemo
│
├── reports
│     report.html
│
├── screenshots
│     test_case_1.png
│     test_case_2.png
│
├── testcases
├── pages
├── utilities
```

* HTML report → `reports` folder
* Failure screenshots → `screenshots` folder

---

### 5. Pytest Hook for Screenshot on Failure

Add the following hook in `conftest.py`.


    @pytest.hookimpl(hookwrapper=True)
    def pytest_runtest_makereport(item, call):
    
        outcome = yield
        report = outcome.get_result()
    
        extras = getattr(report, "extras", [])
    
        if report.when == "call" and report.failed:
    
            driver = item.instance.driver
    
            screenshot_dir = os.path.join(os.getcwd(), "screenshots")
            os.makedirs(screenshot_dir, exist_ok=True)
    
            file_name = report.nodeid.replace("::", "_").replace("/", "_") + ".png"
    
            destination_file = os.path.join(screenshot_dir, file_name)
    
            driver.save_screenshot(destination_file)
    
            html = '<div><img src="../screenshots/%s" style="width:300px;height:200px;" onclick="window.open(this.src)" align="right"/></div>' % file_name
    
            extras.append(pytest_html.extras.html(html))
    
        report.extras = extras


---

### 6. How Screenshot Path Works

Report location:
    
    reports/report.html

Screenshot location:

    screenshots/image.png

HTML reference used:

    ../screenshots/image.png


`../` moves **one folder up from reports** and then enters the screenshots folder.

---

### 7. Adding Custom Report Title

Add this function in `conftest.py`.

    def pytest_html_report_title(report):
        report.title = "Automation Test Report"


---

### 8. Example Test Run Output

```
pytest -v --browser chrome --html=reports/report.html
```


If a test fails:

* Screenshot is saved in **screenshots folder**
* Screenshot is displayed inside the **HTML report**

---

### 9. Screenshot filename creating folders

Cause:
    
    report.nodeid contains /
Fix:

    file_name = report.nodeid.replace("::", "_").replace("/", "_") + ".png"


---

#### Summary

* Install pytest-html
* Run tests with `--html` option
* Use pytest hook to capture screenshots
* Store reports in `reports/`
* Store screenshots in `screenshots/`
* Use correct relative paths so screenshots appear in the report
