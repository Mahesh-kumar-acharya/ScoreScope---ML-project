from flask import Flask, request, render_template
import numpy as np
import pandas as pd

from src.pipeline.predict_pipeline import CustomData, PredictPipleine

application = Flask(__name__)
app = application

# Dataset-wide averages (from stud.csv) used for benchmarking
DATASET_AVG = {"math_score": 66.1, "reading_score": 69.2, "writing_score": 68.1}


def grade_band(score: float) -> tuple[str, str]:
    """Map a numeric score to a letter grade and a short human band."""
    if score >= 90: return "A", "Excellent"
    if score >= 80: return "B", "Strong"
    if score >= 70: return "C", "Proficient"
    if score >= 60: return "D", "Needs work"
    return "F", "At risk"


def build_tips(data: CustomData, score: float) -> list[str]:
    """Simple rule-based recommendations derived from the student's inputs."""
    tips = []
    reading, writing = data.reading_score, data.writing_score

    if reading < 60 or writing < 60:
        weak = "reading" if reading <= writing else "writing"
        tips.append(f"Your {weak} score is below 60 — spend 30 min/day on comprehension practice; it's the strongest predictor of math here.")
    elif score >= 80:
        tips.append("Strong profile. Keep the current routine and aim for exam conditions practice to lock it in.")
    else:
        tips.append("Solid literacy scores — daily short practice sets will convert them into a higher math score.")

    if data.test_preparation_course != "completed":
        tips.append("Students who completed the test-prep course score ~5–8 points higher on average. Enroll in one before the exam.")

    if data.lunch == "free/reduced":
        tips.append("Ask your school about free tutoring / after-school support programs — they meaningfully close the gap.")

    if data.parental_level_of_education in ("high school", "some high school"):
        tips.append("Try supervised study sessions (library, study group or Khan Academy) — independent structured practice works well here.")

    tips.append("Practice at least 3 timed past papers this week; timing loss is the most common cause of losing easy marks.")
    return tips[:4]


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/predictdata', methods=['GET', 'POST'])
def predict_datapoint():
    if request.method == 'GET':
        return render_template('home.html')
    try:
        data = CustomData(
            gender=request.form.get('gender'),
            race_ethnicity=request.form.get('race_ethnicity'),
            parental_level_of_education=request.form.get('parental_level_of_education'),
            lunch=request.form.get('lunch'),
            test_preparation_course=request.form.get('test_preparation_course'),
            reading_score=int(request.form.get('reading_score')),
            writing_score=int(request.form.get('writing_score'))
        )

        pred_df = data.get_data_as_data_frame()
        predict_pipeline = PredictPipleine()
        results = predict_pipeline.predict(pred_df)
        score = float(results[0])

        grade, band = grade_band(score)
        benchmark = [
            ("Predicted math", round(score, 1), DATASET_AVG["math_score"]),
            ("Reading (yours)", data.reading_score, DATASET_AVG["reading_score"]),
            ("Writing (yours)", data.writing_score, DATASET_AVG["writing_score"]),
        ]

        return render_template(
            'home.html',
            results=score,
            grade=grade,
            band=band,
            benchmark=benchmark,
            tips=build_tips(data, score),
        )
    except Exception as e:
        return render_template('home.html', error=f"Prediction failed: {e}")


if __name__ == "__main__":
    app.run(host="0.0.0.0", debug=True)
