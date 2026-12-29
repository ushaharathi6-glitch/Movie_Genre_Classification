# 🎬 CineSense – AI Movie Genre Classification

### CODTECH Machine Learning Internship – Task 3

## 📌 Project Information

| Field | Details |
|---|---|
| Intern Name | Basina Harathi |
| Intern ID | CIS153 |
| Internship Domain | Machine Learning |
| Project Name | Movie Genre Classification |
| Task Number | Task 3 |
| Internship Duration | [6 weeks] |
| Project Level | Intermediate |
| Status | Completed |

## 📖 Project Overview

CineSense is an AI-powered Movie Genre Classification application that predicts the genre of a movie based on its textual description or plot summary.

The application uses Natural Language Processing (NLP) and Machine Learning techniques to understand movie descriptions and classify them into appropriate genres.

It provides a user-friendly web interface where users can enter movie details and receive predicted genres.

## 🎯 Project Objectives

- Build a machine learning model to classify movie genres.
- Apply Natural Language Processing techniques to movie descriptions.
- Preprocess and clean textual data.
- Train and evaluate a classification model.
- Develop a frontend interface for user interaction.
- Connect the frontend with the backend for real-time predictions.

## 🛠️ Technologies Used

**Programming Language**
- Python

**Machine Learning & NLP**
- Scikit-learn
- Pandas
- NumPy
- TF-IDF Vectorization
- Natural Language Processing

**Backend**
- Flask
- Python

**Frontend**
- HTML5
- CSS3
- JavaScript

**Development Tools**
- Visual Studio Code
- Git & GitHub

## ⚙️ Project Workflow

1. **Dataset Collection:** Collect movie descriptions and their corresponding genres.
2. **Data Preprocessing:** Clean the text by removing unnecessary characters, punctuation and stopwords.
3. **Feature Extraction:** Convert textual descriptions into numerical features using TF-IDF Vectorization.
4. **Model Training:** Train a machine learning classification model using the processed dataset.
5. **Model Evaluation:** Evaluate the model using appropriate classification metrics.
6. **Backend Integration:** Load the trained model into the Flask backend.
7. **Frontend Development:** Create an interactive web interface using HTML, CSS and JavaScript.
8. **Prediction:** Users enter a movie description and receive the predicted genre.

## 🏗️ Project Architecture

```text
              USER
                |
                v
        FRONTEND (HTML/CSS/JS)
                |
                v
          FLASK BACKEND
                |
                v
       TEXT PREPROCESSING
                |
                v
        TF-IDF VECTORIZER
                |
                v
       TRAINED ML MODEL
                |
                v
       GENRE PREDICTION
                |
                v
       DISPLAY RESULTS
```

## 📂 Project Structure

```text
Movie_Genre_Classification/
│
├── backend/
│   ├── app.py
│   ├── model/
│   ├── requirements.txt
│   └── [other backend files]
│
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── script.js
│
├── dataset/
│   └── movie_dataset.csv
│
├── screenshots/
│   ├── homepage.png
│   ├── classifier.png
│   └── prediction.png
│
└── README.md
```

*Adjust the folder structure to match your actual project files before uploading.*

## 🚀 Features

- Interactive and user-friendly web interface.
- Movie description-based genre prediction.
- Machine Learning-powered classification.
- NLP-based text processing.
- Frontend and backend integration.
- Displays prediction results to users.

## ▶️ How to Run the Project

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the Project

```bash
cd Movie_Genre_Classification
```

### 3. Install Dependencies

```bash
pip install -r backend/requirements.txt
```

### 4. Start the Backend

Navigate to the backend folder:

```bash
cd backend
python app.py
```

### 5. Open the Frontend

Open `frontend/index.html` using Live Server in Visual Studio Code.

### 6. Test the Application

Enter a movie description in the classifier and click the prediction button to view the predicted genre.

## 📸 Screenshots

### 1. Homepage

![CineSense Homepage](screenshots/homepage.png)

### 2. AI Movie Classifier

![Movie Classifier](screenshots/classifier.png)

### 3. Prediction Output

![Prediction Result](screenshots/prediction.png)

## 📊 Expected Output

**Sample Movie Description:**

"A young man discovers extraordinary powers and fights against evil forces to save the world."

**Expected Prediction:**

The model predicts a suitable movie genre based on the description.

*Note: Actual predictions depend on the trained model and dataset.*

## 📚 Learning Outcomes

Through this project, I gained practical experience in:

- Understanding Machine Learning classification.
- Working with text-based datasets.
- Applying NLP and TF-IDF vectorization.
- Training and integrating ML models.
- Developing Flask-based backend applications.
- Connecting frontend and backend components.
- Building an end-to-end Machine Learning application.

## 🔮 Future Enhancements

- Integrate movie poster fetching using a movie database API.
- Improve classification accuracy using advanced NLP models.
- Support multiple genre predictions.
- Add movie recommendations based on predicted genres.
- Display movie information and ratings.

## 👩‍💻 Developed By

**Basina Harathi**

Machine Learning Intern – CODTECH

**Project:** Movie Genre Classification 

---

⭐ This project was developed as part of the CODTECH Machine Learning Internship.

**Learn • Build • Innovate 🚀**