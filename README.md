# Resume JD Matcher

A full-stack web application that matches resumes to job descriptions using NLP, AI, and RAG techniques. Built with Django, React, and modern web technologies.

## Features

### Core Functionality
- **Resume Parsing**: Accepts PDF, DOCX, and TXT files. Extracts text, skills, contact info, and more.
- **JD Matching**: Uses bi-encoder (sentence-transformers) for semantic similarity and cross-encoder for re-ranking.
- **Skill Gap Analysis**: Shows skills you have (green), learnable (amber), and deeply missing (red), weighted by JD frequency.
- **Bullet Rewriter**: AI-powered (Groq + Llama 3.3 70B) rewriting of resume bullets to match JD language.
- **Persona Simulation**: Generates a hiring manager persona review with interview likelihood score.
- **History Tracking**: Stores all past analyses and shows score evolution over time.
- **Export Pipeline**: Download improved resume analysis as PDF or DOCX.
- **Dark Mode**: Toggle between light and dark themes with persistent state.

## Tech Stack

### Backend
- **Framework**: Django 4.2, Django REST Framework (DRF)
- **Authentication**: Simple JWT
- **CORS**: django-cors-headers
- **NLP**:
  - spaCy 3
  - sentence-transformers (all-MiniLM-L6-v2, cross-encoder/ms-marco-MiniLM-L-6-v2)
  - pdfplumber (PDF text extraction)
  - python-docx (DOCX text extraction)
- **LLM**:
  - Groq API
  - Llama 3.3 70B
  - LangChain
- **Async**: Celery 5, Redis, Flower
- **Database**:
  - SQLite (development)
  - PostgreSQL (production-ready)
- **Export**:
  - reportlab (PDF export)
  - python-docx (DOCX export)
  - WeasyPrint (ready for use)

### Frontend
- **Framework**: React 18, Vite
- **Styling**: Tailwind CSS
- **Routing**: React Router v6
- **State Management**: Zustand (with persist middleware)
- **Data Fetching**: React Query, Axios
- **UI Components**:
  - Framer Motion (animations)
  - Recharts (charts)
  - react-diff-viewer-continued (diff views)
  - react-dropzone (file upload)
  - lucide-react (icons)

## Installation & Setup

### Prerequisites
- Python 3.12+
- Node.js 18+
- Redis (for Celery, optional but recommended)

### Backend Setup

1. Navigate to the backend directory:
```bash
cd backend
```

2. Create and activate a virtual environment:
```bash
python -m venv .venv
# Windows
.venv\Scripts\Activate.ps1
# macOS/Linux
source .venv/bin/activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Set up environment variables (copy `.env.example` to `.env` and update):
```bash
cp .env.example .env
```

Required environment variables:
- `GROQ_API_KEY`: Your Groq API key (get from https://console.groq.com/)
- Optional: `DJANGO_SECRET_KEY`, `ALLOWED_HOSTS`, `CORS_ALLOWED_ORIGINS`, `CELERY_BROKER_URL`, `CELERY_RESULT_BACKEND`

5. Apply database migrations:
```bash
python manage.py migrate
```

6. Start the Django development server:
```bash
python manage.py runserver 127.0.0.1:8000
```

### Frontend Setup

1. Navigate to the frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Start the Vite development server:
```bash
npm run dev
```

## Usage

1. Open your browser and go to http://127.0.0.1:5173/
2. Register an account or login if you already have one
3. Upload a resume (PDF/DOCX/TXT) or paste resume text
4. Paste the job description text
5. Select analysis depth (Quick/Deep/Expert)
6. Click "Run Match Analysis"!
7. View the results, including match score, skill gaps, rewritten bullets, and persona review
8. Toggle dark mode using the button in the sidebar
9. All your data (resumes, analyses, etc.) is saved to your account.

## Project Structure

```
.
├── backend/                # Django backend
│   ├── accounts/           # User authentication app
│   ├── analysis/           # Analysis app (core logic)
│   ├── config/             # Django project config
│   ├── dashboard/          # Dashboard app
│   ├── resumes/            # Resume handling app
│   ├── media/              # Uploaded files (auto-created)
│   ├── .env                # Environment variables
│   ├── .env.example        # Example env file
│   ├── db.sqlite3          # SQLite database (auto-created)
│   ├── manage.py           # Django management script
│   └── requirements.txt    # Python dependencies
├── frontend/               # React frontend
│   ├── src/
│   │   ├── api/            # API client
│   │   ├── components/     # Reusable components
│   │   ├── pages/          # Page components
│   │   ├── store/          # Zustand store
│   │   ├── App.jsx         # Main app component
│   │   ├── main.jsx        # Entry point
│   │   └── styles.css      # Global styles
│   ├── index.html
│   ├── package.json
│   ├── vite.config.js
│   └── tailwind.config.js
└── README.md               # This file
```

## API Endpoints

### Authentication
- `POST /api/auth/register/`: Register a new user
- `POST /api/auth/login/`: Log in a user
- `POST /api/auth/refresh/`: Refresh JWT token

### Resumes
- `POST /api/resumes/upload/`: Upload a resume
- `GET /api/resumes/`: List user's resumes

### Analyses
- `POST /api/analyses/run/`: Run a new analysis
- `GET /api/analyses/history/`: List user's analysis history
- `GET /api/analyses/:id/`: Get analysis details
- `GET /api/analyses/:id/export/pdf/`: Export analysis as PDF
- `GET /api/analyses/:id/export/docx/`: Export analysis as DOCX

### Dashboard
- `GET /api/dashboard/stats/`: Get dashboard stats
- `GET /api/dashboard/improvement/`: Get score improvement timeline

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

MIT License. See LICENSE file for details.

## Acknowledgments

- Unsplash for the hero image
- sentence-transformers library
- Groq for providing fast LLM inference
- All open-source contributors!