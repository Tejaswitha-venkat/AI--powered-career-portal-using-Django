AI-Powered Career Portal using Django

An intelligent career platform built using Django that helps users discover relevant job opportunities, upload and analyze resumes using AI, and get job recommendations based on their skills and experience.
This portal can be used by students, job seekers, recruiters, and training institutions.

🚀 Features
👤 User Features

User registration & login

Upload resumes in PDF/DOCX

AI-powered resume parsing (skills, experience, education extraction)

Resume-Job matching score

Personalized job recommendations

Browse & apply for jobs

Track applications on dashboard

🧑‍💼 Recruiter Features

Recruiter login

Post new jobs

Manage applicants

View candidate scoring / matching

🤖 AI / ML Features

NLP-based resume extraction

Skill detection & categorization

Job description similarity matching

ML/LLM-based recommendation engine

🏗️ Project Structure
AI-powered-career-portal-using-Django/
│
├── career_portal/           # Django project settings
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── users/                   # User management (register, login)
│   ├── models.py
│   ├── views.py
│   └── forms.py
│
├── jobs/                    # Job posting & application
│   ├── models.py
│   ├── views.py
│   ├── recommender.py       # AI recommendation logic
│   └── utils.py
│
├── resumes/                 # Resume upload & AI parsing
│   ├── ai_parser.py         # NLP Resume parser
│   ├── extract.py
│   ├── models.py
│   └── views.py
│
├── templates/               # HTML files
│
├── static/                  # CSS, JS, images
│
├── media/                   # Uploaded resumes
│
├── requirements.txt
├── manage.py
└── README.md

⚙️ Installation & Setup
1️⃣ Clone the Repository
git clone https://github.com/Tejaswitha-venkat/AI--powered-career-portal-using-Django.git
cd AI--powered-career-portal-using-Django

2️⃣ Create & Activate Virtual Environment
python -m venv env
source env/bin/activate   # On Windows: env\Scripts\activate

3️⃣ Install Dependencies
pip install -r requirements.txt

4️⃣ Run Database Migrations
python manage.py makemigrations
python manage.py migrate

5️⃣ Create Superuser
python manage.py createsuperuser

6️⃣ Run the Server
python manage.py runserver


Visit:
👉 http://127.0.0.1:8000/

🧠 AI / NLP Components
Resume Parser (NLP)

The AI module extracts:

Skills

Experience duration

Education

Bio summary

Certifications

Possible libraries used:

spaCy

NLTK

PyPDF2 / pdfminer

OpenAI / HuggingFace LLM (optional)

Job Recommendation Engine

Uses:

TF-IDF Job-Resume similarity

Keywords matching

Skill-experience weight scoring

📊 Database Design
Users Table

Username

Email

Role (job seeker / recruiter)

Resume link

Skills

Jobs Table

Job title

Description

Required skills

Recruiter

Applications Table

Candidate

Job

Score

Status

🧪 Sample Workflows
🔹 1. Job Seeker Flow

Register/Login

Upload resume

AI parses and extracts skills

System suggests recommended jobs

User applies for jobs

Tracking via dashboard

🔹 2. Recruiter Flow

Login

Post new job

Receive applicants

View AI scores / matches

📦 Requirements

Example (modify to match your repo):

Django==4.2
spacy
scikit-learn
numpy
pandas
pdfminer.six
python-docx


🤝 Contributing

Pull requests are welcome!

📜 License

MIT License 



If you want, I can also:
