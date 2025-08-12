# Student Academic Stress Prediction App

A Flask web application that predicts student academic stress levels based on various factors using machine learning.

## Features

- Predicts stress levels from 1-5 based on multiple factors
- User-friendly web interface
- Real-time predictions using a trained Random Forest model
- Confidence levels for predictions

## Model Features

The model uses the following features to predict stress levels:

1. **Peer Pressure** (1-5 scale)
2. **Academic Pressure from Home** (1-5 scale)
3. **Academic Competition Level** (1-5 scale)
4. **Academic Stage** (High School, Undergraduate, Post-Graduate)
5. **Study Environment** (Peaceful, Noisy, Disrupted)
6. **Bad Habits** (Smoking/Drinking habits)
7. **Coping Strategy** (Analytical, Emotional, Social Support)

## Installation

1. Clone or download this repository
2. Navigate to the project directory
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

1. Start the Flask application:
   ```bash
   python app.py
   ```

2. Open your web browser and go to `http://127.0.0.1:5000`

3. Fill in the form with your information and click "Predict Stress Level"

## Model Information

- **Algorithm**: Random Forest Classifier
- **Accuracy**: ~60% on test data
- **ROC AUC**: 0.74
- **Dataset**: Academic Stress dataset with 121 samples

## Project Structure

```
myapp/
├── app.py                    # Main Flask application
├── model.joblib              # Trained Random Forest model
├── feature_names.joblib      # Feature names for the model
├── academicStress.csv        # Dataset used for training
├── requirements.txt          # Python dependencies
├── templates/
│   └── index.html           # HTML template
├── static/
│   └── style.css           # CSS styling
└── student-academic-stress-real-world-d-deep-patel.ipynb  # Jupyter notebook with model training
```

## Model Training

The model was trained using a Jupyter notebook (`student-academic-stress-real-world-d-deep-patel.ipynb`) which includes:

- Data exploration and visualization
- Feature engineering and encoding
- Model comparison (Logistic Regression vs Random Forest)
- Model evaluation and selection
- Model serialization using joblib

## Technologies Used

- **Backend**: Flask
- **Machine Learning**: scikit-learn, pandas, numpy
- **Frontend**: HTML, CSS, JavaScript
- **Model Serialization**: joblib

## License

This project is for educational purposes.
