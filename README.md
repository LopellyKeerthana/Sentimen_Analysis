Sentiment Analysis Using Logistic Regression and NLP

Project Overview

This project focuses on analysing textual data and identifying the sentiment expressed in reviews, comments and other text inputs.

It consists of two main components:

1. Machine Learning Model: A notebook-based sentiment classification model using Natural Language Processing (NLP), TF-IDF and Logistic Regression.
2. Web Application: An interactive Streamlit application that provides text cleaning, sentiment analysis, polarity analysis, subjectivity analysis and CSV file analysis.

The project aims to simplify the process of understanding user opinions and feedback through text analysis.

1. Problem Statement

Manually analysing large volumes of reviews, comments and feedback is time-consuming.

This project aims to automate sentiment analysis using Natural Language Processing and Machine Learning techniques to identify the emotions and opinions expressed in textual data.

The Machine Learning model classifies text into three sentiment categories:

- Positive
- Negative
- Neutral

2. Machine Learning Approach

The Machine Learning component is implemented using Python in Google Colab.

The workflow follows these steps:

1. Dataset Loading: Load the labelled text dataset containing reviews and their corresponding sentiment labels.
2. Text Preprocessing: Clean and prepare the text using the implemented NLP techniques.
3. Feature Extraction: Convert textual data into numerical feature vectors using TF-IDF.
4. Model Training: Train a Logistic Regression classification model using the extracted features.
5. Sentiment Prediction: Predict the sentiment category of new textual inputs.
6. Model Evaluation: Evaluate the model using standard classification metrics.

Algorithm Used

Logistic Regression

Logistic Regression is a supervised Machine Learning classification algorithm used to predict categorical outcomes based on input features.

Feature Extraction

TF-IDF (Term Frequency–Inverse Document Frequency)

TF-IDF converts text into numerical representations by assigning importance scores to words based on their frequency in a document and across the dataset.

3. Web Application – Streamlit

The project also includes an interactive web application developed using Python and Streamlit.

The application provides a simple interface for analysing text and uploaded CSV files.

Application Features

- Text Analysis: Enter textual content and analyse its sentiment.
- Text Cleaning: Clean and preprocess textual input.
- Polarity Analysis: Calculate the polarity score of the entered text.
- Subjectivity Analysis: Measure how subjective or objective the text is.
- CSV Analysis: Upload CSV files and perform sentiment analysis on textual data.

TextBlob Integration

The interactive application's polarity and subjectivity calculations use TextBlob.

TextBlob provides sentiment information through polarity and subjectivity scores.

Note: The TextBlob-based polarity and subjectivity calculations are separate from the notebook-based Logistic Regression model. The application should not be described as using the trained Logistic Regression model unless that model is explicitly integrated into the application.

4. Tools and Technologies

The following tools and libraries are used in the project:

- Python: Main programming language.
- Pandas: Data manipulation and analysis.
- NumPy: Numerical computations.
- NLTK: Natural Language Processing and text preprocessing.
- Scikit-learn: Machine Learning model training, TF-IDF and evaluation.
- TextBlob: Text polarity and subjectivity analysis in the web application.
- Streamlit: Development of the interactive web application.
- Matplotlib: Data visualization.
- Seaborn: Statistical data visualization.
- Google Colab: Notebook development and execution.

5. Model Evaluation

The Logistic Regression model is evaluated using the following metrics:

- Accuracy: Measures the overall percentage of correct predictions.
- Precision: Measures how many predicted positive instances are actually positive for a given class.
- Recall: Measures how many actual instances of a class are correctly identified.
- F1-Score: Represents the balance between precision and recall.
- Confusion Matrix: Shows the correct and incorrect predictions across sentiment classes.

Actual evaluation values will be added based on the results obtained from the project notebook.

6. Future Improvements

- Improve sarcasm and contextual sentiment detection.
- Extend support to regional languages.
- Explore advanced models such as BERT.
- Support real-time sentiment analysis.
- Improve model performance using domain-specific datasets.
- Integrate the trained Machine Learning model directly into the Streamlit application.

7. Repository Structure

The repository is organized into the following structure:

sentiment-analysis/
│
├── ML_Project.ipynb
│
├── app/
│   ├── sentiment.py
│   └── minor.py
│
├── README.md
├── requirements.txt
└── dataset.csv

Project Files

File| Description
ML_Project.ipynb| Notebook containing the Logistic Regression sentiment analysis implementation
app/sentiment.py| Python application component
app/minor.py| Additional application component
README.md| Project documentation
requirements.txt| Required Python libraries
dataset.csv| Dataset used for training and testing, if sharing is permitted

8. Installation and Execution

Step 1: Clone the Repository

git clone https://github.com/YOUR-USERNAME/sentiment-analysis.git

Replace "YOUR-USERNAME" with your GitHub username.

Step 2: Navigate to the Project Directory

cd sentiment-analysis

Step 3: Install Required Libraries

pip install -r requirements.txt

Step 4: Run the Machine Learning Notebook

Open "ML_Project.ipynb" using Google Colab or Jupyter Notebook.

Make sure the dataset is available at the path expected by the notebook.

Execute the notebook cells in order to preprocess the data, train the Logistic Regression model and evaluate its performance.

Step 5: Run the Streamlit Web Application

The application can be launched using Streamlit after confirming the correct entry-point file and execution command.

9. Expected Output

The Machine Learning model predicts one of the following sentiment categories:

- Positive
- Negative
- Neutral

The Streamlit application provides an interactive interface for text analysis, cleaning, polarity and subjectivity calculations, and CSV-based analysis.

---

Developed using Python, Natural Language Processing, Machine Learning and Streamlit.
