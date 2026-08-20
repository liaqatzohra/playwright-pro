# Playwright + BDD Test Automation Framework

Professional test automation framework using Playwright, pytest-bdd (Behavior Driven Development), and Docker.

## 🎯 Features

✅ **BDD Testing** - Write tests in human language (Gherkin)
✅ **Page Object Model** - Professional code organization
✅ **10+ Automated Tests** - 4 features with multiple scenarios
✅ **Docker Support** - Run anywhere, consistent environment
✅ **GitHub Actions CI/CD** - Automated testing on push
✅ **Beautiful Reports** - HTML test reports with screenshots
✅ **Professional Structure** - Production-ready code

## 🚀 Quick Start

### Local Setup

```bash
# Clone repo
git clone https://github.com/yourusername/playwright-pro.git
cd playwright-pro

# Create virtual environment
python -m venv .venv
source .venv/bin/activate  # Mac/Linux
# OR
.venv\Scripts\activate  # Windows

# Install dependencies
pip install -r requirements.txt
playwright install

# Run tests
pytest features/ -v

# View report
open reports/report.html
```

### Docker Setup

```bash
# Build Docker image
docker build -t playwright-tests:latest .

# Run tests
docker run playwright-tests:latest

# View reports (mounted locally)
docker run -v $(pwd)/reports:/app/reports playwright-tests:latest
```

### Docker Compose

```bash
# Build and run
docker-compose up

# Tests run automatically, reports in ./reports
```

## 📁 Project Structure
playwright-pro/

├── features/                 # BDD Feature files (Gherkin)

│   ├── login.feature

│   ├── search.feature

│   ├── profile.feature

│   └── navigation.feature

│

├── steps/                    # Step Definitions (Python)

│   ├── login_steps.py

│   ├── search_steps.py

│   ├── profile_steps.py

│   └── navigation_steps.py

│

├── pages/                    # Page Object Model

│   ├── base_page.py

│   ├── login_page.py

│   ├── search_page.py

│   └── profile_page.py

│

├── utils/                    # Utilities

│   ├── constants.py          # URLs, selectors

│   └── helpers.py            # Helper functions

│

├── conftest.py               # Pytest fixtures

├── pytest.ini                # Pytest config

├── requirements.txt          # Dependencies

├── .env                      # Environment variables

├── Dockerfile                # Docker config

├── docker-compose.yml        # Docker Compose

├── .github/workflows/tests.yml # GitHub Actions

└── reports/                  # Generated reports

## 🧪 Tests Included

### Feature 1: Login (3 scenarios)
- User visits login page
- User can access login page
- Login page has all required fields

### Feature 2: Search (3 scenarios)
- User can access GitHub homepage
- User can see search box
- User can interact with search box

### Feature 3: Profile (2 scenarios)
- User can navigate to GitHub
- User can verify GitHub page loads

### Feature 4: Navigation (2 scenarios)
- User can navigate to login
- GitHub logo is visible

**Total: 10 Scenarios = 10 Automated Tests**

## 🔧 Running Tests

```bash
# Run all tests
pytest -v

# Run specific feature
pytest features/login.feature -v

# Run with headful browser (see window)
# Edit .env: HEADLESS=false
pytest -v       or     pytest --headed

# Generate HTML report
pytest features/ -v --html=reports/report.html --self-contained-html
```

## 📊 Test Reports

```bash
# View HTML report
open reports/report.html

# Screenshots on failure
# Located in: reports/screenshots/
```

## 🐳 Docker

```bash
# Build image
docker build -t playwright-tests:latest .

# Run tests
docker run playwright-tests:latest

# With volume mounting
docker run -v $(pwd)/reports:/app/reports playwright-tests:latest

# Docker Compose
docker-compose up
```

## 🔄 GitHub Actions CI/CD

Tests run automatically on:
- Push to main/develop branch
- Pull requests to main/develop

See `.github/workflows/tests.yml` for configuration.

Reports uploaded as artifacts after each run.

## 📚 Technologies

- **Playwright** - Modern browser automation
- **pytest** - Testing framework
- **pytest-bdd** - BDD support (Gherkin)
- **Docker** - Containerization
- **GitHub Actions** - CI/CD automation
- **Python 3.13** - Programming language

## 🎓 Best Practices Implemented

✅ Page Object Model - Organized, maintainable code
✅ BDD - Human-readable tests
✅ DRY Principle - Reusable components
✅ Environment Configuration - Easy setup
✅ Professional Structure - Industry standard
✅ CI/CD Integration - Automated testing
✅ Error Handling - Screenshots on failure
✅ Documentation - Clear README

## 📝 Configuration

Edit `.env` to customize:

```bash
BASE_URL=https://github.com
TEST_USERNAME=octocat
TEST_PASSWORD=password123
HEADLESS=false  # Set to true for CI/CD
```

## 🚦 Status

✅ **Functional** - All tests passing
✅ **Production Ready** - Professional code
✅ **Containerized** - Docker support
✅ **Automated** - GitHub Actions CI/CD
✅ **Documented** - Complete documentation

## 📄 License

MIT License

## 👨‍💻 Author

**Zohra Liaqat**
- GitHub: [@yourusername](https://github.com/yourusername)
- LinkedIn: [Your Profile](https://linkedin.com/in/yourprofile)

---

**Ready for jobs! This is portfolio-quality code! 🚀**# playwright-pro
