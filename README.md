#  ACEest Fitness

A simple **Flask-based fitness tracker API** which demonstrates the below functions:
This is a simple Flask-powered fitness tracker API showcasing:

✅ Building APIs using Flask

✅ Writing unit tests with Pytest

✅ Packaging the app with Docker

✅ Automating builds/tests using GitHub Actions

✅ Practicing Git/GitHub workflows (commits, branches, CI/CD, docs)
---

## 📂 Project Structure

aceest-fitness/
- `app.py` → Flask web application (API)
- `ACEest_Fitness.py` → Tkinter GUI application (provided file)
- `requirements.txt` → Python dependencies
- `test_app.py` → Pytest unit tests for Flask
- `test_ACEest_Fitness.py` → Pytest unit tests for Tkinter GUI
- `Dockerfile` → Container image definition
- `.github/workflows/aceest.yml` → GitHub Actions CI/CD workflow
- `README.md` → Documentation
- `report_flask.html` → Pytest HTML report for Flask
- `report_GUI.html` → Pytest HTML report for Tkinter GUI

---

## 🚀 Getting Started (Local Development)

### 1. Clone the repository
```bash
git clone https://github.com/2025ht66019/aceest-fitness.git
cd aceest-fitness
```

### 2. Create a virtual environment & install dependencies
``` bash
python -m venv .venv
source .venv/bin/activate    # macOS/Linux
# OR .venv\Scripts\activate  # Windows
pip install -r requirements.txt
```
![Venv setup](Screenshots/Venv_setup.png)
### 3. Run the Flask app
``` bash
python app.py
# Flask will start at http://127.0.0.1:5000
```
![Flask web app](Screenshots/Flask_web_app.png)
``` bash
python ACEest_fitness.py
# Tinker GUI will open
```
![Entry in GUI logged report](Screenshots/Entry_in_GUI_logged_report.png)

### 🧪 Running Tests
We use Pytest for unit testing.

pytest ACEest_fitness.py --html=report_GUI.html
![GUI html](Screenshots/GUI_html_report.png)
pytest app.py --html=report_flask.html
![Flask html report](Screenshots/Flask_html_report.png)

Sample test coverage:
- Add/List/Delete workouts
- Validation checks
![test case passing report](Screenshots/test_case_passing_report.png)

### 🐳 Docker Setup
1. Build the Docker image
**docker build -t aceest-fitness .**
2. Run a container
**docker run -p 5000:5000 aceest-fitness**
3. Test API endpoints
![docker image and container status](Screenshots/docker_image_and_container_status.png)

### ⚙️ CI/CD with GitHub Actions
The repo includes a GitHub Actions workflow (.github/workflows/aceest.yml) that runs automatically:

On every push or PR →

🏗️ Build Docker image

🧪 Run Pytest inside the container
