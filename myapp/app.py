from flask import Flask, render_template, request
import joblib
import numpy as np
import pandas as pd

import os

app = Flask(__name__)

# Load your trained model and feature names
model_path = os.path.join(os.path.dirname(__file__), 'model.joblib')
feature_names_path = os.path.join(os.path.dirname(__file__), 'feature_names.joblib')

model = joblib.load(model_path)
feature_names = joblib.load(feature_names_path)

def prepare_features(form_data):
    """Prepare features for prediction based on form input"""
    # Initialize all features with zeros
    features = np.zeros(len(feature_names))
    feature_dict = dict(zip(feature_names, features))
    
    # Fill in the provided values
    feature_dict['Peer pressure'] = float(form_data.get('peer_pressure', 0))
    feature_dict['Academic pressure from your home'] = float(
        form_data.get('home_pressure', 0))
    feature_dict['What would you rate the academic  competition in your student life'] = float(
        form_data.get('competition', 0))
    
    # Academic Stage (one-hot encoding)
    academic_stage = form_data.get('academic_stage', '')
    if academic_stage == 'high school':
        feature_dict['Your Academic Stage_high school'] = 1
    elif academic_stage == 'post-graduate':
        feature_dict['Your Academic Stage_post-graduate'] = 1
    elif academic_stage == 'undergraduate':
        feature_dict['Your Academic Stage_undergraduate'] = 1
    
    # Study Environment (one-hot encoding)
    study_env = form_data.get('study_environment', '')
    if study_env == 'Noisy':
        feature_dict['Study Environment_Noisy'] = 1
    elif study_env == 'Peaceful':
        feature_dict['Study Environment_Peaceful'] = 1
    elif study_env == 'disrupted':
        feature_dict['Study Environment_disrupted'] = 1
    
    # Academic Pressure Score (calculated from peer and home pressure)
    feature_dict['Academic_Pressure_Score'] = (
        feature_dict['Peer pressure'] + feature_dict['Academic pressure from your home']
    ) / 2
    
    # Bad Habits (one-hot encoding)
    bad_habits = form_data.get('bad_habits', '')
    if bad_habits == 'No':
        feature_dict['Do you have any bad habits like smoking, drinking on a daily basis?_No'] = 1
    elif bad_habits == 'Yes':
        feature_dict['Do you have any bad habits like smoking, drinking on a daily basis?_Yes'] = 1
    elif bad_habits == 'prefer not to say':
        feature_dict[
            'Do you have any bad habits like smoking, drinking on a daily basis?_prefer not to say'
        ] = 1
    
    # Coping Strategy (one-hot encoding)
    coping = form_data.get('coping_strategy', '')
    if coping == 'Analyze the situation and handle it with intellect':
        feature_dict[
            'What coping strategy you use as a student?_Analyze the situation and handle it with intellect'
        ] = 1
    elif coping == 'Emotional breakdown (crying a lot)':
        feature_dict[
            'What coping strategy you use as a student?_Emotional breakdown (crying a lot)'
        ] = 1
    elif coping == 'Social support (friends, family)':
        feature_dict[
            'What coping strategy you use as a student?_Social support (friends, family)'
        ] = 1
    
    return list(feature_dict.values())

@app.route('/', methods=['GET', 'POST'])
def index():
    prediction = None
    prediction_proba = None
    
    if request.method == 'POST':
        try:
            features = prepare_features(request.form)
            prediction = model.predict([features])[0]
            prediction_proba_raw = model.predict_proba([features])[0]
            
            # Convert prediction to stress level description 
            # Model has binary classification: 0 = Low stress, 1 = High stress
            stress_levels = {
                0: 'Low Stress Level (1-2)',
                1: 'High Stress Level (3-5)'
            }
            prediction_text = stress_levels.get(prediction, f'Stress Level {prediction}')
            
            # Convert numpy array to list for template rendering
            if prediction_proba_raw is not None:
                prediction_proba = prediction_proba_raw.tolist()
            else:
                prediction_proba = None
            
        except Exception as e:
            prediction_text = f"Error in prediction: {str(e)}"
            prediction_proba = None
    else:
        prediction_text = None
        
    return render_template('index.html',
                           prediction=prediction_text,
                           prediction_proba=prediction_proba)


if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5001))
    app.run(host='0.0.0.0', port=port, debug=False)