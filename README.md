# Student Exam Performance Predictor

An end-to-end Machine Learning project that predicts a student's mathematics score based on demographic information and academic performance in reading and writing.

## Project Overview

This project uses Machine Learning regression techniques to predict mathematics scores. It includes data preprocessing, model training, evaluation, and a Flask-based web application for making predictions.

## Features

- Predicts mathematics examination scores.
- Uses student demographic and academic information.
- Implements a machine learning prediction pipeline.
- Includes a Flask web application.
- Provides a user-friendly interface for entering student information.

## Technologies Used

- Python
- NumPy
- Pandas
- Scikit-learn
- Flask
- HTML and CSS

## Project Structure

```text
maths_score_predictor/
│
├── artifacts/
├── notebook/
├── src/
│   ├── components/
│   ├── pipeline/
│   └── exception.py
│
├── templates/
├── app.py
├── requirements.txt
└── README.md
```

*Note: Adjust the structure above to match the actual files and folders in your repository.*

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/anitraboral/maths_score_predictor.git
cd maths_score_predictor
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

Windows:

```bash
venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the application

```bash
python app.py
```

Open your browser and visit:

```text
http://127.0.0.1:5000/
```

## Future Improvements

- Model performance visualization.
- Feature importance analysis.
- Improved user interface.
- Additional model evaluation metrics.
