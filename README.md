# AutoApply AI v3

An intelligent, fully autonomous AI agent that automates the tedious job application process. 

AutoApply AI scrapes thousands of live job listings, uses advanced language models (Mistral AI) to comprehend exactly what the hiring manager is looking for, and intelligently rewrites your CV's experience points to perfectly match the role—all in a sleek, minimalist Single Page Application (SPA).

## 🌟 Key Features

- **High-Speed Scraper:** Powered by a headless Node.js API to scrape LinkedIn job listings without getting blocked.
- **Mistral AI Tailoring:** Completely automated CV rewriting using the advanced `mistral-large-latest` language model.
- **Single Page Application:** A premium, dark-mode, unified UI interface—no page jumps, no clunky refreshes.
- **Batch Processing:** Rate-limit protected queue system to generate 10+ tailored resumes in a single click.
- **Privacy First:** Your API keys stay locally on your machine in a secure `.env` file.

---

## 🚀 Quick Start Setup

### Prerequisites
- Python 3.8+
- Node.js & npm (Required for the high-speed LinkedIn scraper)
- A Mistral AI API Key ([Get one here](https://console.mistral.ai/))

### 1. Clone the Repository
```bash
git clone https://github.com/vishwatejamanda/AutoApply-AI.git
cd AutoApply-AI
```

### 2. Configure Mistral AI
Create a new file named `.env` in the root of the project directory and paste your Mistral API key:
```env
MISTRAL_API_KEY=your_mistral_api_key_here
```

### 3. Install Dependencies
Install both the Python backend dependencies and the Node.js scraper dependencies:
```bash
# Install Python dependencies and CLI tools
pip install -e .
pip install Flask-Session python-dotenv mistralai pandas python-docx spacy

# Download the SpaCy NLP model
python -m spacy download en_core_web_sm

# Install the Node.js LinkedIn scraper
npm install linkedin-jobs-api
```

---

## 💻 Usage

### Launching the Dashboard
Start the local Flask development server:
```bash
job-apply-ai web --debug
```
*Open your browser to `http://localhost:5000`*

### The Workflow
1. **Upload your Master CV:** Drag and drop your `.docx` base resume into the upload zone.
2. **Search Opportunities:** Enter your target role and location. The Node.js scraper will fetch live jobs.
3. **Tailor Resume:** Click "Tailor Resume" on any specific job to have Mistral AI automatically rewrite your CV to match the job description.
4. **Batch Generation:** Click "Tailor All Resumes" to securely queue up and generate optimized CVs for every single job on the list.

## 📁 Project Structure
- `job_apply_ai/ui/` - The Flask SPA server and HTML templates.
- `job_apply_ai/scraper/` - The Node.js and Python hybrid scraping engine.
- `job_apply_ai/cv_modifier/` - The Mistral AI prompt engineering and document rewriting logic.
- `job_apply_ai/outputs/` - Where your finalized `.docx` resumes are saved.

## 🤝 Contributing
Contributions are welcome! Please feel free to submit a Pull Request.
