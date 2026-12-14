# 🎯 ScoreScope — Student Exam Performance Predictor

An end-to-end machine learning web app that predicts a student's **math exam score** before they take it — from demographics, parental background, and prior reading & writing results — complete with a letter grade, dataset benchmarks, and a personalized study plan.

Built with a full ML pipeline (data ingestion → transformation → model training → prediction) served through a modern Flask UI.

---

## ✨ Features

| Feature                        | What it does                                                                            |
| ------------------------------ | --------------------------------------------------------------------------------------- |
| 🔮 **Score prediction**        | Gradient-boosted model predicts the math score (0–100) from 7 features                  |
| 🎓 **Letter grade & band**     | Score is mapped to A/B/C/D/F with a plain-language performance band                     |
| 📊 **Dataset benchmark**       | Predicted score vs. the dataset average for math, reading, and writing                  |
| 📝 **Personalized study plan** | Rule-based recommendations generated from the student's specific profile                |
| 🎲 **Random student**          | One click fills the form with a plausible profile to demo the model                     |
| 🖥 **Modern dark UI**          | Custom design with Sora / Inter / JetBrains Mono, animated SVG gauge, responsive layout |

## 🧠 The Model

Trained on the classic **Students Exam Performance dataset (1,000 records)** with these features:

- Gender · Race/Ethnicity · Parental education level
- Lunch type (standard / free-reduced) · Test preparation course
- Reading score · Writing score → **target: Math score**

The training pipeline (`notebook/`, `src/components/`) runs EDA, preprocessing (encoding + scaling), and evaluates multiple regressors — picking the best performer, which is serialized to `artifacts/model.pkl`.

## 🚀 Getting Started

```bash
# 1. Clone & enter the project
git clone https://github.com/Mahesh-kumar-acharya/mlproject
cd mlproject

# 2. Create a virtual environment
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # macOS/Linux

# 3. Install dependencies
pip install -r requirements.txt

# 4. (Optional) Retrain the model from scratch
python src/pipeline/train_pipeline.py

# 5. Run the app
python app.py
```

Then open **http://localhost:5000** — hit predict, enter a profile, and see the score card.

### 🐳 Docker

```bash
docker build -t scorescope .
docker run -p 5000:5000 scorescope
```

## 📁 Project Structure

```
mlproject/
├── app.py                          # Flask app + grading, benchmarking & tips logic
├── templates/
│   ├── index.html                  # Landing page
│   └── home.html                   # Predictor UI (form + score card)
├── src/
│   ├── components/
│   │   ├── data_ingestion.py       # Train/test split
│   │   ├── data_transformation.py  # Preprocessing (impute, encode, scale)
│   │   └── model_trainer.py        # Multi-model training & selection
│   ├── pipeline/
│   │   ├── train_pipeline.py       # End-to-end training entry point
│   │   └── predict_pipeline.py     # CustomData + inference pipeline
│   ├── logger.py / execption.py    # Logging & custom exception handling
├── artifacts/                      # model.pkl, preprocessor.pkl, train/test csv
├── notebook/                       # EDA & model training notebooks, raw dataset
├── Dockerfile
└── requirements.txt
```

## 🛠 Tech Stack

**ML:** Python · scikit-learn · XGBoost · CatBoost · pandas · NumPy
**Web:** Flask · Jinja2 · custom CSS (no framework)
**Ops:** Docker · logging & exception modules

## 📸 Screens

1. **Landing page** — hero with gradient headline and CTA
2. **Predictor** — form on the left, animated gauge score card with grade chip, benchmark bars, and study tips on the right

## 📄 License

MIT — free to use, fork, and build on.
