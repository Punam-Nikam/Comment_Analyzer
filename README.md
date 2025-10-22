# Comment-Analyzer

An AI-based web application that provides insights from a large number of comments from social media platforms like Twitter, YouTube, Instagram, etc.  
It also provides the most recommended suggestions or advice from users to creators.

---

# Comment Analyzer with AI (Django + Gemini)

A Django web application that analyzes user comments using **Google Gemini AI**.  
It categorizes comments as **positive, negative, or neutral** and extracts advice or recommendations from them.  
This project demonstrates how AI can be integrated into web applications for natural language analysis.

---

## 🚀 Features
- Upload or input comments for analysis.  
- Get counts of **positive**, **negative**, and **neutral** comments.  
- Extract useful **user advice or recommendations**.  
- Powered by **Google Gemini API** for AI processing.  
- Simple and user-friendly web interface.  

---

## 💻 Tech Stack
- **Backend:** Django (Python)  
- **Frontend:** HTML, CSS, Django Templates  
- **AI Integration:** Google Gemini API  
- **Database:** SQLite (default)  

---

## 📦 Installation

1. **Clone the repository**
*bash-
git clone https://github.com/yourusername/your-repo-name.git
cd your-repo-name
Install dependencies

*bash-

pip install -r requirements.txt
Apply database migrations

*bash-

python manage.py migrate
Run the server

*bash-

python manage.py runserver
Open in your browser

http://127.0.0.1:8000/
Optional: Create and activate a virtual environment before installing dependencies for a cleaner setup.

📝 Usage
Enter a comment or upload a text file.

Click Analyze.

View the results showing positive, negative, and neutral counts.

Get advice or suggestions extracted from the comments. Done!!

⚙️ Configuration
Add your Google Gemini API key in your Django settings or .env file.
Make sure .env is listed in .gitignore to avoid uploading secrets to GitHub.

