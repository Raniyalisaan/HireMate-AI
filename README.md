# HireMate AI – AI-Powered Recruitment & Career Platform

HireMate AI is a full-stack web application designed to connect job seekers and recruiters through an intelligent recruitment and career development platform.

The platform helps job seekers improve their resumes, discover relevant job opportunities, apply for jobs, and practise interviews using AI-powered tools. Recruiters can publish job openings, manage their listings, and review applications.

## Live Application

- **Frontend:** https://hiremate-ai-frontend-09r0.onrender.com/
- **Backend API:** https://hiremate-ai-backend-test.onrender.com/api/
- **GitHub Repository:** https://github.com/Raniyalisaan/HireMate-AI

## Key Features

### Job Seeker

- User registration and secure login
- Profile creation and management
- Resume upload and management
- AI-powered resume analysis
- AI-based job matching
- Job search and filtering
- Save jobs for later
- Apply for job opportunities
- Track job applications
- AI-powered mock interviews
- Password reset through email

### Recruiter

- Recruiter registration and login
- Recruiter profile management
- Post and manage job openings
- View received applications
- Review candidate resumes
- Update application statuses

## Technologies Used

### Frontend
- React.js
- Vite
- JavaScript
- HTML5
- CSS3
- Axios

### Backend
- Python
- Django
- Django REST Framework
- Django REST Framework Simple JWT

### Database and Storage
- PostgreSQL
- Neon PostgreSQL
- Cloudinary

### Artificial Intelligence
- Google Gemini API

### Email Service
- Gmail API

### Deployment
- Render
- GitHub

## System Architecture

HireMate AI follows a client-server architecture.

1. React provides the user interface.
2. Axios communicates with the Django REST API.
3. Django REST Framework handles authentication, business logic, and API requests.
4. PostgreSQL stores application data.
5. Cloudinary manages uploaded media and resume files.
6. Google Gemini powers AI-based career features.
7. Gmail API handles password reset emails.

## Project Structure

```text
HireMate_AI/
│
├── accounts/
├── jobs/
├── resumes/
├── interviews/
├── HireMate_AI/
│
├── frontend/
│   ├── src/
│   ├── public/
│   ├── package.json
│   └── vite.config.js
│
├── manage.py
├── requirements.txt
├── .env.example
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Raniyalisaan/HireMate-AI.git
cd HireMate-AI
```

### 2. Backend Setup

Create and activate a Python virtual environment.

```bash
python -m venv venv
```

Install backend dependencies.

```bash
pip install -r requirements.txt
```

Configure the required environment variables in your local `.env` file.

The configuration may include:

- Django secret key
- Database connection settings
- Gemini API key
- Cloudinary credentials
- Gmail API credentials
- Frontend URL
- Allowed hosts and CORS settings

Run database migrations.

```bash
python manage.py migrate
```

Start the Django development server.

```bash
python manage.py runserver
```

Backend development URL:

`http://127.0.0.1:8000/`

### 3. Frontend Setup

Open a new terminal.

```bash
cd frontend
npm install
```

Configure the frontend API URL in your environment file.

```env
VITE_API_URL=http://127.0.0.1:8000/api/
```

Start the frontend development server.

```bash
npm run dev
```

Frontend development URL:

`http://localhost:5173/`

## AI Features

HireMate AI integrates Google Gemini to provide intelligent career assistance.

- Resume analysis to identify strengths and areas for improvement.
- Job matching to help users discover relevant opportunities.
- Mock interview question generation and answer evaluation.

## Security

- JWT-based authentication
- Role-based access permissions
- Environment variables for sensitive credentials
- Protected API endpoints
- Secure password reset workflow

**Important:** Never commit `.env` files, API keys, passwords, database credentials, or OAuth tokens to GitHub.

## Future Enhancements

- Advanced recruiter analytics
- AI-powered candidate ranking
- Real-time notifications
- Additional career development tools

## Project Information

**Project Name:** HireMate AI

**Project Type:**  Full Stack Development Project

**Primary Domain:** AI-Powered Recruitment and Career Development

**Repository:** https://github.com/Raniyalisaan/HireMate-AI

---

## Application Screenshots

### Home Page
![Home Page](screenshots/home.png)
![Job Seeker Home](screenshots/jobseeker-home.png)
![Recruiter Home](screenshots/recruiter-home.png)

### Authentication
![Login](screenshots/login.png)
![Register](screenshots/register.png)
![Forgot Password](screenshots/forgot-password.png)

### Job Seeker Features
![Job Seeker Dashboard](screenshots/jobseeker-dashboard.png)
![Resume Management](screenshots/resumes.png)
![Resume Analysis](screenshots/resume-analysis.png)
![AI Job Matching](screenshots/ai-jobmatching.png)
![Job Listings](screenshots/job-list.png)
![Applications](screenshots/applications.png)
![Mock Interview](screenshots/mock-interview.png)

### Recruiter Features
![Recruiter Dashboard](screenshots/recruiter-dashboard.png)
![Post Job](screenshots/post-job.png)
![Posted Jobs](screenshots/posted-jobs.png)
![Received Applications](screenshots/received-applications.png)

### Additional Screens
![Job Seeker Feature Cards](screenshots/jobseeker-featurecard.png)
![Job Seeker Feature Cards 2](screenshots/jobseeker-featurecard%20(2).png)
![Recruiter Feature Cards](screenshots/recruiter-featurecard.png)
![Recruiter Feature Cards 2](screenshots/recruiter-featurecard.png)
![Recruiter Home Page](screenshots/recruiter-homepg.png)
![Job List](screenshots/job-list%20(2).png)
![Logout](screenshots/logout.png)


*HireMate AI – Connecting Talent with Opportunities through AI.*

