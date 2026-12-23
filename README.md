
# Student Performance Predictor

A machine learning project that predicts a student's mathematics score based on their demographic information and academic performance.

## About the Project

This project focuses on predicting student performance using machine learning. The model takes information such as gender, ethnicity, parental level of education, lunch type, test preparation course, and reading and writing scores as input to estimate a student's mathematics score.

I built this project to understand how a complete machine learning workflow works, starting from data preprocessing and model training to evaluation and deployment.

## Technologies Used

- Python
- NumPy
- Pandas
- Scikit-learn
- Matplotlib
- Seaborn
- XGBoost
- CatBoost
- Flask
- HTML/CSS

## Dataset

The project uses a student performance dataset containing demographic and academic information.

The dataset includes the following features:

- Gender
- Race/Ethnicity
- Parental level of education
- Lunch type
- Test preparation course
- Reading score
- Writing score

The target variable is the student's mathematics score.

## Project Workflow

The project follows these steps:

1. **Data Collection:** Loaded the student performance dataset using Pandas.
2. **Data Analysis:** Explored the dataset to understand the features and their relationships.
3. **Data Preprocessing:** Handled categorical and numerical features using appropriate preprocessing techniques.
4. **Model Training:** Trained and experimented with multiple regression algorithms.
5. **Model Evaluation:** Compared the performance of different models using evaluation metrics.
6. **Model Selection:** Selected the best-performing model based on the evaluation results.
7. **Deployment:** Integrated the trained model with a Flask application to make predictions through a web interface.

## Machine Learning Algorithms

The following regression algorithms were explored during model development:

- Linear Regression
- Decision Tree Regression
- Random Forest Regression
- Gradient Boosting Regression
- AdaBoost Regression
- XGBoost Regression
- CatBoost Regression

Hyperparameter tuning was also performed to improve model performance.

## Project Structure

```text
ml-project-1/
│
├── artifacts/
│   ├── model.pkl
│   └── preprocessor.pkl
│
├── notebook/
│   └── data analysis and model training notebooks
│
├── src/
│   ├── components/
│   ├── pipeline/
│   └── ...
│
├── templates/
│   └── index.html
│
├── app.py
├── requirements.txt
├── setup.py
└── README.md
```

## Running the Project Locally

Follow these steps to run the application on your system.

### 1. Clone the repository

```bash
git clone https://github.com/anitraboral/ml-project-1.git
```

### 2. Navigate to the project directory

```bash
cd ml-project-1
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

Activate it:

**Windows:**
```bash
venv\Scripts\activate
```

**Linux/macOS:**
```bash
source venv/bin/activate
```

### 4. Install the required dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the Flask application

```bash
python app.py
```

Open the local URL displayed in your terminal to access the application.

## Live Demo

The application is deployed on Render:

[Student Performance Predictor – Live Application](https://ml-project-1-4niu.onrender.com)

## Future Improvements

Some improvements that can be explored in the future:

- Experimenting with additional machine learning models.
- Improving prediction accuracy through feature engineering.
- Adding more visualizations to understand student performance.
- Improving the user interface and overall user experience.
- Exploring additional factors that may influence academic performance.

## Author

**Anitra Boral**

- GitHub: [@anitraboral](https://github.com/anitraboral)
