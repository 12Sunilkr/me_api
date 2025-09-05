# 🚀 API Portfolio – Sunil Kumar

A personal portfolio project built with **Django REST Framework** and a simple **frontend with animations**.  
This project exposes my **Profile, Skills, Projects, and Work Experience** through an API and also displays them in a clean animated UI.

---

## 📌 Features
- Django REST Framework API
- Endpoints for: Profile, Skills, Projects, Work
- Swagger/OpenAPI docs at `/docs/`
- Frontend (`index.html`) with fade-in animations
- Responsive card layout

---

## 🛠️ Tech Stack
- **Backend:** Django, Django REST Framework, drf-spectacular
- **Frontend:** HTML, CSS, JavaScript (Fetch API)
- **Database:** SQLite (default, can be replaced)

---

## ⚙️ Installation
```bash
# Clone repo
git clone https://github.com/12Sunilkr/api-portfolio.git
cd api-portfolio

# Create virtual environment
python -m venv venv
venv\Scripts\activate   # Windows
source venv/bin/activate  # Mac/Linux

# Install dependencies
pip install -r requirements.txt

# Run migrations
python manage.py migrate

# Load seed data
python manage.py loaddata seed

# Start server
python manage.py runserver

| Endpoint         | Description      |
| ---------------- | ---------------- |
| `/api/`          | API Root         |
| `/api/profile/`  | Profile data     |
| `/api/skills/`   | Skills list      |
| `/api/projects/` | Projects list    |
| `/api/work/`     | Work experience  |
| `/docs/`         | Swagger API Docs |

Frontend

File: templates/index.html

Fetches data from API using JavaScript

Displays:

Profile

Skills

Projects

Work

Includes fade-in animations for smooth UI

👤 Author

Sunil Kumar

GitHub: 12Sunilkr

LinkedIn: Sunil Kumar

