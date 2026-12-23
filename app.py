
from flask import Flask, request, render_template

from src.pipeline.predict_pipeline import CustomData, PredictPipeline

application = Flask(__name__)

app = application


# Home page
@app.route('/')
def index():
    return render_template('home.html')


# Prediction route
@app.route('/predictdata', methods=['GET', 'POST'])
def predict_datapoint():

    if request.method == 'GET':
        return render_template('home.html')

    try:
        # Get input values from the form
        gender = request.form.get('gender', '').strip()
        ethnicity = request.form.get('ethnicity', '').strip()
        parental_education = request.form.get(
            'parental_level_of_education', ''
        ).strip()
        lunch = request.form.get('lunch', '').strip()
        test_preparation = request.form.get(
            'test_preparation_course', ''
        ).strip()

        reading_score = request.form.get('reading_score', '').strip()
        writing_score = request.form.get('writing_score', '').strip()

        # Check for empty fields
        if not all([
            gender, ethnicity, parental_education,
            lunch, test_preparation,
            reading_score, writing_score
        ]):
            return render_template(
                'home.html',
                error="Please fill in all the fields."
            )

        # Convert scores into numbers
        reading_score = float(reading_score)
        writing_score = float(writing_score)

        # Validate score range
        if not (0 <= reading_score <= 100 and
                0 <= writing_score <= 100):
            return render_template(
                'home.html',
                error="Scores must be between 0 and 100."
            )

        # Create custom data object
        data = CustomData(
            gender=gender,
            race_ethnicity=ethnicity,
            parental_level_of_education=parental_education,
            lunch=lunch,
            test_preparation_course=test_preparation,
            reading_score=reading_score,
            writing_score=writing_score
        )

        pred_df = data.get_data_as_data_frame()

        # Generate prediction
        predict_pipeline = PredictPipeline()
        results = predict_pipeline.predict(pred_df)

        return render_template(
            'home.html',
            results=results[0]
        )

    except (ValueError, TypeError):
        return render_template(
            'home.html',
            error="Please enter valid numerical scores."
        )


if __name__ == "__main__":
    print("Starting Flask server...")
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True,
        use_reloader=False
    )