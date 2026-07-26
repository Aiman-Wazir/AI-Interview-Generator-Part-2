# 🤖 AI Interview Generator - Full Stack

An AI-powered interview preparation platform that generates customized technical interview questions based on user inputs such as job role, skills, experience level, and difficulty.

This project is **Part 2 of the AI Interview Generator**, where the initial AI model developed in Google Colab is transformed into a complete full-stack web application using **FastAPI backend and a frontend interface**.

---

# 📌 Project Overview

Technical interview preparation requires practicing questions that match a specific role and skill set. Generic question lists often fail to provide personalized preparation.

The **AI Interview Generator** solves this problem by using Artificial Intelligence and Natural Language Processing techniques to generate relevant interview questions automatically.

Users can provide:

- Target job role
- Required skills
- Experience level
- Interview difficulty

The system processes the input and generates customized interview questions.

---

# ✨ Features

## 🧠 AI-Powered Question Generation

- Generates technical interview questions automatically
- Creates role-specific questions
- Produces questions based on provided skills
- Supports different difficulty levels
- Uses NLP-based generation techniques


## 🌐 Full Stack Application

- Interactive frontend interface
- FastAPI backend API
- AI model integration
- Real-time question generation


## ⚡ Backend Features

- REST API architecture
- Request validation
- Modular backend structure
- AI service integration
- Fast response handling


## 🎯 Interview Customization

Users can customize interviews according to:

- Software Engineering
- Machine Learning
- Data Science
- Artificial Intelligence
- Web Development
- Other technical domains

---

# 🏗️ System Architecture


```
                User
                 |
                 |
          Frontend Interface
                 |
                 |
          FastAPI Backend
                 |
                 |
        AI Generation Pipeline
                 |
                 |
          Generated Questions

```


---

# 📂 Project Structure


```
AI-Interview-Generator-Part-2/

│
├── backend/
│   │
│   ├── app.py
│   ├── model.py
│   ├── schemas.py
│   ├── prompt_builder.py
│   ├── llama_service.py
│   ├── requirements.txt
│   │
│   ├── data/
│   │   └── question_bank.csv
│   │
│   └── models/
│
│
├── frontend/
│   │
│   ├── index.html
│   ├── style.css
│   └── script.js
│
│
├── notebook/
│   └── model_training.ipynb
│
│
├── .gitignore
│
└── README.md

```

---

# 🛠️ Technologies Used


## Programming Language

- Python


## Backend

- FastAPI
- Uvicorn
- Pydantic


## Artificial Intelligence

- Natural Language Processing
- Transformers
- Hugging Face Models
- Prompt Engineering


## Machine Learning

- Model Training
- Data Processing
- AI Model Integration


## Frontend

- HTML5
- CSS3
- JavaScript


## Development Tools

- Google Colab
- Jupyter Notebook
- Git
- GitHub

---

# 🔄 Workflow


```
User Input

    ↓

Frontend sends request

    ↓

FastAPI receives data

    ↓

Prompt Builder creates AI prompt

    ↓

AI Model generates questions

    ↓

Response returned to frontend

    ↓

Questions displayed to user

```

---

# 🚀 Installation & Setup


## 1. Clone Repository


```bash
git clone https://github.com/Aiman-Wazir/AI-Interview-Generator-Part-2.git
```


Navigate to project folder:


```bash
cd AI-Interview-Generator-Part-2
```


---

# Backend Setup


## 2. Create Virtual Environment


```bash
python -m venv venv
```


Activate environment:


### Windows

```bash
venv\Scripts\activate
```


---

## 3. Install Dependencies


```bash
pip install -r backend/requirements.txt
```


---

## 4. Run Backend Server


Navigate to backend folder:


```bash
cd backend
```


Start FastAPI:


```bash
uvicorn app:app --reload
```


Backend will run at:


```
http://127.0.0.1:8000
```


API Documentation:


```
http://127.0.0.1:8000/docs
```


---

# Frontend Setup


Open the frontend folder:


```
frontend/
```


Run:

```
index.html
```


or use Live Server extension in VS Code.


---

# 🧪 Example Input


```
Role:
Machine Learning Engineer


Skills:
Python, Machine Learning, Deep Learning


Experience:
Entry Level


Difficulty:
Medium

```


---

# Example Output


```
1. Explain the difference between supervised and unsupervised learning.

2. How does gradient descent optimize a machine learning model?

3. Explain how you would handle missing values in a dataset.

```

---

# 📊 Model Development


The initial AI model was developed and tested using Google Colab.

Development process included:

- Dataset collection
- Data preprocessing
- Model experimentation
- Prompt design
- Model testing
- Backend integration


The trained model was later integrated into a production-style web application.

---

# 📁 Dataset


The project uses an interview question dataset for generating relevant technical questions.


The complete dataset is not included in this repository because it exceeds GitHub's file size limitations.


Future improvements:

- Use external dataset storage
- Connect dataset through cloud storage
- Add dynamic question collection

---

# 🔐 Security Considerations


- API keys are stored using environment variables
- Sensitive configuration files are excluded using `.gitignore`
- Large model files are not uploaded directly


---

# 🚧 Current Status


This project is actively under development.


## Completed

✅ AI model training  
✅ Question generation pipeline  
✅ FastAPI backend  
✅ Frontend integration  
✅ API communication  


## Future Improvements

- Add user authentication
- Add interview history
- Add AI answer evaluation
- Add voice-based interviews
- Add resume-based question generation
- Deploy application on cloud platforms
- Improve generated question accuracy


---

# 🌟 Future Vision


The goal of this project is to develop a complete AI interview preparation platform that helps students and professionals practice personalized technical interviews.

Future versions will include:

- AI interviewer simulation
- Real-time feedback
- Resume analysis
- Skill assessment
- Personalized learning recommendations


---

# 👩‍💻 Author


**Aiman Wazir**

Machine Learning & AI Developer


---

# ⭐ Acknowledgements


- Hugging Face Community
- Open-source AI research
- FastAPI Documentation
- Machine Learning Community


---

# 📜 License


This project is licensed under the MIT License.
