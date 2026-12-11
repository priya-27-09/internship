
# Python AI/ML Internship

## Day 1 - Dev Setup, Git & Python Basics

### Completed Tasks
- Python installation
- VS Code setup
- Git and GitHub setup
- Virtual environment creation
- Python variables and data types
- Operators and conditional statements

### Practical Programs
1. First Python Program
2. Data Types
3. Operators
4. Conditions
5. Student Input Program
6. Simple Calculator
7. Greeting Bot

### Technologies Used
- Python 3.13
- VS Code
- Git
- GitHub
## Day 2 – Python Fundamentals

### Topics Covered
- Loops – for loop, while loop, break and continue
- Data Structures – Lists, Dictionaries, Tuples and Sets
- String Methods
- Functions and Parameters
- Nested Lists and Dictionaries
- List Comprehension
- Dictionary Comprehension
- Built-in Functions – len(), sum(), max(), min(), sorted(), map(), filter()

### Practical Tasks

**Task 1: Student Marks Analysis**
- Calculate average marks
- Find highest marks
- Find lowest marks
- Implement using Python functions

**Task 2: Console Chatbot**
- Keyword-based chatbot responses
- Use loops and conditional statements
- Store conversation history using a list of dictionaries
- Exit chatbot using the `bye` command

### Files
- `day2_loops.py`
- `day2_data_structures.py`
- `day2_tuple_set_strings.py`
- `day2_functions.py`
- `day2_nested.py`
- `day2_comprehension.py`
- `student_marks.py`
- `chatbot.py`

# Day 3 – Python AI-ML Internship
## Topics Covered
- Classes and Objects
- Inheritance
- Exception Handling
- File Handling
- JSON and CSV
- Python Modules
- pip and requirements.txt
- Environment Variables (.env)
- Basic Type Hints

## Main Task – ChatBot Development

**Features:**
- Created a ChatBot class.
- Implemented `add_message()` and `get_reply()`.
- Saved and loaded chat history using JSON.
- Handled missing files using `FileNotFoundError`.
- Read student details using CSV.
- Calculated student marks summary.
- Used `.env` to store bot name.

## Libraries Used
- os
- json
- csv
- python-dotenv

## Learning Outcome
Learned Python OOP, exception handling, file handling, JSON, CSV, modules, and environment variables through a chatbot project.

# Day 4 – Python for Data: NumPy & Pandas

## Topics Covered
- Jupyter Notebook and Google Colab
- NumPy Arrays, Indexing & Slicing
- Vectorized Operations & Broadcasting
- Basic Statistics
- Pandas Series and DataFrame
- CSV and Excel File Handling
- Data Cleaning and Filtering
- GroupBy and Aggregation

## Technologies
Python, NumPy, Pandas, Google Colab

## Practical Task
Loaded a CSV dataset using Pandas, handled missing values, added a derived column, performed filtering and grouping, and saved the cleaned dataset as `csv_file.csv`.

# Day 5 – FastAPI Introduction & Routing

## Topics Covered
- REST API and HTTP Methods
- FastAPI and Uvicorn
- GET and POST requests
- Path and Query Parameters
- JSON Request Body
- Swagger UI and ReDoc
- CSV File Handling

## Technologies
Python, FastAPI, Uvicorn, Pydantic

## Run Application
```bash
pip install fastapi uvicorn
uvicorn fastt:app --reload
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Hello World |
| GET | `/health` | Health Check |
| GET | `/students/{id}` | Get Student |
| GET | `/students` | Get Students by Department |
| POST | `/chat` | Chatbot Response |

## API Documentation
- Swagger UI: `http://127.0.0.1:8000/docs`
- ReDoc: `http://127.0.0.1:8000/redoc`

INFO:     127.0.0.1:53498 - "GET / HTTP/1.1" 200 OK
INFO:     127.0.0.1:60976 - "GET /health HTTP/1.1" 200 OK
INFO:     127.0.0.1:64006 - "GET /students/101 HTTP/1.1" 200 OK
INFO:     127.0.0.1:51907 - "GET /students?dept=IT HTTP/1.1" 200 OK
INFO:     127.0.0.1:59731 - "POST /chat HTTP/1.1" 200 OK

## Day 6 – Advanced FastAPI Concepts

**Topics Covered:**
- Pydantic models and request validation
- Response models
- Student API using FastAPI
- Chat API and chat history management
- GET, POST and DELETE HTTP methods
- Async and Await concepts
- CORS middleware
- Dependency Injection using `Depends()`
- Environment variables using `.env`
- Configuration management using `python-dotenv`
- `.gitignore` configuration

**Files Created:**
- `main.py`
- `schemas.py`
- `config.py`
- `.env`
- `.gitignore`
- `routers/students.py`
- `routers/chat.py`

**API Features:**
- Student creation and retrieval
- Chat message handling
- Chat history retrieval and deletion
- Async demonstration endpoint
- College information using dependency injection
- Environment-based application settings

**Testing:**
- Tested API endpoints using FastAPI Swagger UI (`/docs`).

## Day 7 – Databases with FastAPI & API Testing

**Topics Covered:**
- Relational database concepts: Tables, Primary Keys and SQL operations
- SQLite database using Python `sqlite3`
- SQL queries: CREATE, INSERT, SELECT, UPDATE and DELETE
- Parameterized queries to prevent SQL injection
- FastAPI Student CRUD API
- Chat message storage using SQLite
- FastAPI dependency injection using `Depends()`
- ORM overview: SQLAlchemy and SQLModel
- API testing using Pytest and TestClient
- Logging and friendly error responses

**Files Created:**
- `day7_main.py`
- `database.py`
- `test_day7.py`
- `day7.db` (generated database)

**API Features:**
- Create, view, update and delete students
- Store and retrieve chat messages
- Database connection management
- Error handling and validation

**Testing:** 5 Pytest test cases implemented.

## Day 8 – Exploratory Data Analysis (EDA)

### Topics Covered
- Loading the Iris dataset using Pandas
- Dataset inspection using head(), shape, info(), and describe()
- Checking missing values
- Species count analysis
- Data visualization using Matplotlib and Seaborn
- Line plot, bar chart, histogram, and scatter plot
- Correlation matrix and heatmap
- Outlier detection using IQR
- Categorical and numerical feature analysis
- One-hot encoding
- Feature scaling using StandardScaler

### Dataset Details
- Dataset: Iris
- Total records: 150
- Total columns: 5
- Flower species: Setosa, Versicolor, Virginica
- Missing values: 0
- Outliers detected in sepal width: 4

### Files
- `day8_eda.py` – EDA implementation
- `day8_analysis.ipynb` – EDA notebook (if created)

### Result
Successfully completed Exploratory Data Analysis, data visualization,
outlier detection, encoding, and feature scaling.

## Day 9 – Machine Learning I: Regression with Scikit-learn

### Topics Covered
- Features (X) and Target (y)
- Train/Test Split
- Linear Regression
- Model training using `fit()` and prediction using `predict()`
- Polynomial Regression
- Evaluation Metrics: MAE, MSE, RMSE and R²
- Baseline Model Comparison
- Overfitting and Underfitting
- Actual vs Predicted Visualization

### Practical Implementation
- Created a student marks dataset using Pandas.
- Trained a Linear Regression model using Scikit-learn.
- Implemented Polynomial Regression.
- Evaluated model performance using regression metrics.
- Compared Linear Regression with a mean-based baseline.
- Generated an Actual vs Predicted graph.

### Linear Regression Results

| Metric | Result |
|---|---:|
| MAE | 0.5345 |
| MSE | 0.3482 |
| RMSE | 0.5901 |
| R² Score | 0.9993 |

### Baseline Comparison

| Metric | Linear Regression | Baseline |
|---|---:|---:|
| MAE | 0.5345 | 22.50 |
| RMSE | 0.5901 | 22.5014 |

### Files
- `day9_regression.py` – Regression implementation
- `day9_actual_vs_predicted.png` – Actual vs Predicted graph

### Result
Successfully implemented Linear and Polynomial Regression, evaluated model performance and compared the model against a baseline.

## Day 10 – Machine Learning II: Classification & Model Evaluation

### Topics Covered
- Classification using Iris dataset
- Logistic Regression
- Decision Tree Classifier
- Random Forest Classifier
- Accuracy, Precision, Recall and F1-score
- Confusion Matrix
- 5-Fold Cross-Validation
- Hyperparameter Tuning using GridSearchCV

### Model Performance

| Model | Accuracy |
|---|---:|
| Logistic Regression | 96.67% |
| Decision Tree | 93.33% |
| Random Forest | 90.00% |

### Cross-Validation Results
- Logistic Regression: 97.33%
- Decision Tree: 95.33%
- Random Forest: 96.67%

### Best Model
Logistic Regression achieved the highest test accuracy of 96.67%.

### Files
- `day10_classification.py` – Classification implementation
- `day10_confusion_matrix.png` – Confusion matrix visualization

### Result
Successfully trained and evaluated three classification models, performed cross-validation and completed hyperparameter tuning using GridSearchCV.

## Day 11 – Unsupervised Learning, Pipelines & FastAPI Model Serving

### Topics Covered
- Feature scaling using `StandardScaler`
- Scikit-learn Pipeline
- Saving and loading models with `joblib`
- FastAPI prediction endpoint
- Pydantic input validation
- K-Means clustering
- Elbow method for selecting the number of clusters

### Model Results
- Iris classification pipeline: 93.33% test accuracy
- K-Means: 3 clusters created with 53, 50 and 47 samples
- FastAPI prediction endpoint tested through Swagger UI
- Missing and invalid input validation tested successfully

### Files
- `day11_pipeline.py` – Trains and saves the ML pipeline
- `model.joblib` – Saved trained pipeline
- `day11_api.py` – FastAPI prediction API
- `day11_kmeans.py` – K-Means clustering and elbow method
- `day11_elbow_method.png` – Elbow method plot

### Result
Successfully trained and saved a classification pipeline, served predictions through FastAPI, tested input validation, and performed K-Means clustering.

## Day 12 – NLP Basics & Text Classification

### Topics Covered
- Natural Language Processing (NLP)
- Text cleaning and preprocessing
- Tokenisation
- Bag of Words and TF-IDF
- Naive Bayes classification
- Spam detection
- Model evaluation: Precision, Recall and F1-score
- FastAPI model serving

### Dataset
- Dataset: UCI SMS Spam Collection
- Total messages: 5,572
- Ham messages: 4,825
- Spam messages: 747

### Model Performance
- Algorithm: Multinomial Naive Bayes
- TF-IDF features: 8,341
- Accuracy: 96.41%
- Spam Precision: 100%
- Spam Recall: 73%
- Spam F1-score: 84%

### FastAPI
Created a `POST /classify-text` endpoint that:
- Accepts SMS text as input
- Performs text cleaning and TF-IDF transformation
- Predicts HAM or SPAM
- Returns prediction and confidence
- Validates input using Pydantic

### Files Created
- `day12_nlp.py`
- `day12_api.py`
- `day12_spam_model.joblib`

### Result
Successfully trained and evaluated an SMS spam classifier and integrated it with FastAPI.

## Day 13 – Generative AI & LLM Chatbot

### Objective
Build an AI-powered chatbot using the Google Gemini API, FastAPI, SQLite, and HTML, CSS, and JavaScript.

### Technologies Used
- Python
- Google Gemini API
- FastAPI
- SQLite
- HTML, CSS, JavaScript
- Uvicorn

### Features
- AI-powered chatbot using Gemini.
- System prompt and prompt engineering.
- Conversation history stored in SQLite.
- Streaming AI responses.
- Rule-based fallback when Gemini is unavailable.
- Interactive chatbot webpage.

### Files Created
- `day13_chatbot.py` – Gemini chatbot experiments.
- `day13_api.py` – FastAPI chatbot backend.
- `chat.html` – Chatbot frontend.

### API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Home |
| POST | `/chat` | AI chatbot |
| POST | `/chat/stream` | Streaming chatbot |
| GET | `/chat-ui` | Chatbot webpage |

### Run the Project

```bash
python -m uvicorn day13_api:app --reload --port 8005
```

Open the API documentation:

```text
http://127.0.0.1:8005/docs
```

Open the chatbot webpage:

```text
http://127.0.0.1:8005/chat-ui
```

### Result
Successfully developed and tested an AI chatbot with Gemini API integration, SQLite conversation history, streaming responses, and a web-based chat interface.

### Security
- Store the Gemini API key in `.env`.
- Keep `.env` excluded through `.gitignore`.
- Never upload API keys to GitHub.

## Day 14 – RAG-Based Knowledge Chatbot

### Objective
Build a Retrieval-Augmented Generation (RAG) chatbot that answers questions using custom documents.

### Features
- Loads 5 TXT knowledge documents.
- Splits documents into 52 text chunks.
- Uses TF-IDF and cosine similarity for document retrieval.
- Uses Gemini API to generate context-based answers.
- Displays source filenames with answers.
- Returns a not-found response when relevant information is unavailable.
- Provides a FastAPI `/ask` endpoint.

### Technologies
- Python
- FastAPI
- Google Gemini API
- Scikit-learn
- TF-IDF
- Cosine Similarity

### API Endpoints
- `GET /` – Home
- `GET /health` – API health and document statistics
- `POST /ask` – Ask questions using RAG

### Testing
Successfully tested relevant and unrelated questions using Swagger UI.

### Run the Project
```bash
uvicorn day14_rag:app --reload --port 8014
```

Swagger UI: `http://127.0.0.1:8014/docs`

# Student Help AI Assistant

## Overview
A student support system combining Retrieval-Augmented Generation (RAG), Machine Learning prediction, and SQLite chat history using FastAPI.

## Features
- RAG-based student question answering using Gemini AI.
- Document retrieval using TF-IDF and cosine similarity.
- Iris flower species prediction using a trained ML model.
- SQLite database for chat history.
- FastAPI REST API.
- HTML, CSS and JavaScript frontend.
- Automated testing using Pytest.

## Technologies
Python, FastAPI, Gemini API, Scikit-learn, TF-IDF, SQLite, HTML, CSS, JavaScript, Pytest.

## Project Structure
```text
day15_final_project/
├── main.py
├── db.py
├── schemas.py
├── routers/
├── services/
├── models/
├── static/
└── tests/
```

## Setup
1. Activate the Python virtual environment.
2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Configure `GEMINI_API_KEY` in the root `.env` file.
4. Start the application:

```bash
uvicorn main:app --app-dir day15_final_project --port 8015
```

5. Open `http://127.0.0.1:8015/`.

## API Endpoints
- GET `/health`
- POST `/chat`
- GET `/history`
- POST `/predict`

## Testing
Run:

```bash
pytest day15_final_project/tests -v
```

Test result: 4 passed.

## Project Status
Completed and tested locally as part of the 15-day Python and AI/ML internship.
