# Disease Prediction System

AI-powered chatbot for predicting multiple diseases using machine learning models.

## Features
- **6 Disease Models**: Diabetes, Thyroid, Cardiovascular, Anemia, Parkinson's, Lung Cancer
- **Interactive Chatbot**: React frontend with form-based input
- **Real-time Predictions**: Flask backend with ML models
- **Confidence Scores**: Probability-based results

## Setup Instructions

### Backend Setup (Using Anaconda)
```bash
# Option 1: Using batch file
cd backend
run_backend.bat

# Option 2: Manual setup
conda activate base
cd backend
pip install flask flask-cors pandas scikit-learn joblib numpy
python app.py
```

### Frontend Setup
```bash
# Option 1: Using batch file
cd frontend
run_frontend.bat

# Option 2: Manual setup
cd frontend
npm install
npm start
```

## Disease Input Formats

### Diabetes
- Pregnancies, Glucose, Blood Pressure, Skin Thickness, Insulin, BMI, Diabetes Pedigree Function, Age

### Thyroid Disease
- Age, Sex (M/F), TSH Level, T3 Level, TT4 Level

### Cardiovascular Disease
- Age, Gender, Height, Weight, Systolic BP, Diastolic BP, Cholesterol Level, Smoking Status

### Anemia
- Gender, Hemoglobin, MCH, MCHC, MCV

### Parkinson's Disease
- Voice measurements: Fundamental Frequency, Jitter, Shimmer, HNR, PPE

### Lung Cancer
- Age, Gender, Smoking, Pollution Exposure, Breathing Issues, Chest Tightness

## Usage
1. Start backend server (port 5000)
2. Start frontend (port 3000)
3. Select disease type
4. Enter patient data
5. Get AI prediction with confidence score

## Models
All models use ensemble methods (RandomForest, XGBoost) with 85-95% accuracy.