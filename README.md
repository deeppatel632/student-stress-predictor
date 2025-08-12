# Student Academic Stress Prediction System


Link ---> https://student-stress-predictor-0s5m.onrender.com 
Blog Link ---> https://medium.com/@deepatel632/a-deep-dive-into-the-anatomy-of-academic-stress-255ca9cad6e1


A complete machine learning project for predicting student academic stress levels using Flask web application.

## Project Structure

```
stu_strss_pred_app/
├── README.md                 # This file
├── requirements.txt          # Main project dependencies
├── data/
│   └── academicStress.csv   # Dataset
├── models/
│   ├── model.joblib         # Trained Random Forest model
│   └── feature_names.joblib # Feature names for the model
├── notebooks/
│   └── student-academic-stress-real-world-d-deep-patel.ipynb  # Model training notebook
└── myapp/                   # Flask web application
    ├── app.py              # Main Flask application
    ├── requirements.txt    # App-specific dependencies
    ├── README.md          # App documentation
    ├── templates/
    │   └── index.html     # HTML template
    └── static/
        └── style.css      # CSS styling
```

## Features

- **Machine Learning Model**: Random Forest classifier with 60% accuracy
- **Web Interface**: User-friendly Flask web application
- **Real-time Predictions**: Instant stress level predictions
- **Confidence Scores**: Probability distributions for each prediction
- **Responsive Design**: Mobile-friendly interface

## Installation & Setup

1. **Clone/Download the project**
   ```bash
   cd stu_strss_pred_app
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the Flask application**
   ```bash
   cd myapp
   python app.py
   ```

4. **Open your browser**
   - Navigate to `http://127.0.0.1:5000`
   - Fill in the form and get predictions

## Model Information

### Input Features
1. **Peer Pressure** (1-5 scale)
2. **Academic Pressure from Home** (1-5 scale) 
3. **Academic Competition Level** (1-5 scale)
4. **Academic Stage** (High School, Undergraduate, Post-Graduate)
5. **Study Environment** (Peaceful, Noisy, Disrupted)
6. **Bad Habits** (Yes/No/Prefer not to say)
7. **Coping Strategy** (Analytical, Emotional, Social Support)

### Output
- **Stress Level**: 1-5 scale (1=Low, 5=Extreme)
- **Confidence**: Probability distribution across all levels

### Model Performance
- **Algorithm**: Random Forest Classifier
- **Accuracy**: ~60% on test data
- **ROC AUC**: 0.74
- **Dataset Size**: 121 samples

## Usage Example

1. Open the web application
2. Fill in your information:
   - Peer Pressure: 3
   - Home Pressure: 4
   - Competition: 5
   - Academic Stage: Undergraduate
   - Study Environment: Noisy
   - Bad Habits: No
   - Coping Strategy: Social Support
3. Click "Predict Stress Level"
4. View your predicted stress level and confidence scores

## Development

### Training a New Model
1. Open the Jupyter notebook in `notebooks/`
2. Run all cells to train the model
3. The model will be saved to `models/` directory
4. Restart the Flask app to use the new model

### Modifying the Web Interface
- Edit templates in `myapp/templates/`
- Update styling in `myapp/static/style.css`
- Modify the Flask app logic in `myapp/app.py`

## Technologies Used

- **Backend**: Flask (Python)
- **ML Libraries**: scikit-learn, pandas, numpy
- **Frontend**: HTML5, CSS3
- **Model Persistence**: joblib
- **Data Analysis**: Jupyter Notebook

## License

This project is for educational and research purposes.

## Contributing

Feel free to fork this project and submit pull requests for improvements.
