from flask import Flask, request, jsonify
from flask_cors import CORS
import pandas as pd
import joblib
import numpy as np
import os

app = Flask(__name__)
CORS(app)

# Load all models at startup
models = {}
scalers = {}
encoders = {}
features = {}

model_path = '../models/'

try:
    # Diabetes
    models['diabetes'] = joblib.load(os.path.join(model_path, 'diabetes_xgb_model.pkl'))
    
    # Thyroid
    models['thyroid'] = joblib.load(os.path.join(model_path, 'thyroid_model.pkl'))
    encoders['thyroid'] = joblib.load(os.path.join(model_path, 'thyroid_encoders.pkl'))
    features['thyroid'] = joblib.load(os.path.join(model_path, 'thyroid_features.pkl'))
    
    # Cardiovascular
    models['cardio'] = joblib.load(os.path.join(model_path, 'cardio_enhanced_model.pkl'))
    scalers['cardio'] = joblib.load(os.path.join(model_path, 'cardio_scaler.pkl'))
    features['cardio'] = joblib.load(os.path.join(model_path, 'cardio_features.pkl'))
    
    # Anemia
    models['anemia'] = joblib.load(os.path.join(model_path, 'anemia_model.pkl'))
    features['anemia'] = joblib.load(os.path.join(model_path, 'anemia_features.pkl'))
    
    # Parkinson's
    models['parkinsons'] = joblib.load(os.path.join(model_path, 'parkinsons_model.pkl'))
    features['parkinsons'] = joblib.load(os.path.join(model_path, 'parkinsons_features.pkl'))
    
    # Lung Cancer
    models['lung_cancer'] = joblib.load(os.path.join(model_path, 'lungcancer_model.pkl'))
    encoders['lung_cancer'] = joblib.load(os.path.join(model_path, 'lungcancer_encoder.pkl'))
    features['lung_cancer'] = joblib.load(os.path.join(model_path, 'lungcancer_features.pkl'))
    
    # Liver Disease
    models['liver'] = joblib.load(os.path.join(model_path, 'liver_model.pkl'))
    
    # Kidney Disease
    models['kidney'] = joblib.load(os.path.join(model_path, 'ckd_xgb_model.joblib'))
    encoders['kidney'] = joblib.load(os.path.join(model_path, 'kidney_encoders.joblib'))
    
    # Heart Disease (optional - will fail gracefully if not present)
    try:
        models['heart_disease'] = joblib.load(os.path.join(model_path, 'heart_model.joblib'))
        encoders['heart_disease'] = joblib.load(os.path.join(model_path, 'label_encoders.pkl'))
    except:
        print("Heart disease model not found - skipping")
    
    print("All models loaded successfully!")
except Exception as e:
    print(f"Error loading models: {e}")

def predict_diabetes(data):
    try:
        patient_data = {
            'Pregnancies': data.get('pregnancies', 0),
            'Glucose': data.get('glucose', 0),
            'BloodPressure': data.get('blood_pressure', 0),
            'SkinThickness': data.get('skin_thickness', 0),
            'Insulin': data.get('insulin', 0),
            'BMI': data.get('bmi', 0),
            'DiabetesPedigreeFunction': data.get('diabetes_pedigree', 0),
            'Age': data.get('age', 0)
        }
        
        input_data = [[patient_data['Pregnancies'], patient_data['Glucose'], 
                      patient_data['BloodPressure'], patient_data['SkinThickness'],
                      patient_data['Insulin'], patient_data['BMI'], 
                      patient_data['DiabetesPedigreeFunction'], patient_data['Age']]]
        
        prediction = models['diabetes'].predict(input_data)[0]
        probability = models['diabetes'].predict_proba(input_data)[0]
        
        return {
            'prediction': 'Diabetes' if prediction == 1 else 'No Diabetes',
            'confidence': float(max(probability)),
            'probability': float(probability[1] if prediction == 1 else probability[0])
        }
    except Exception as e:
        return {'error': str(e)}

def predict_thyroid(data):
    try:
        df_input = pd.DataFrame([data])
        
        # Convert boolean columns
        bool_cols = ['query_hypothyroid','query_hyperthyroid','on_thyroxine','on_antithyroid_med',
                     'sick','pregnant','thyroid_surgery','I131_treatment','lithium','goitre','tumor','hypopituitary']
        for col in bool_cols:
            if col in df_input.columns:
                df_input[col] = df_input[col].map({'t': 1, 'f': 0})
        
        # Encode categorical columns
        if 'thyroid' in encoders:
            for col, encoder in encoders['thyroid'].items():
                if col in df_input.columns:
                    try:
                        df_input[col] = encoder.transform(df_input[col])
                    except:
                        df_input[col] = 0
        
        # Ensure all features are present
        if 'thyroid' in features:
            for feature in features['thyroid']:
                if feature not in df_input.columns:
                    df_input[feature] = 0
            df_input = df_input[features['thyroid']]
        
        prediction = models['thyroid'].predict(df_input)[0]
        probability = models['thyroid'].predict_proba(df_input)[0]
        
        return {
            'prediction': 'No Disease' if prediction == 1 else 'Thyroid Disease',
            'confidence': float(max(probability)),
            'probability_no_disease': float(probability[1]),
            'probability_disease': float(probability[0])
        }
    except Exception as e:
        return {'error': str(e)}

def predict_parkinsons(data):
    try:
        input_df = pd.DataFrame([data])
        
        if 'parkinsons' in features:
            for feature in features['parkinsons']:
                if feature not in input_df.columns:
                    input_df[feature] = 0
            input_df = input_df[features['parkinsons']]
        
        prediction = models['parkinsons'].predict(input_df)[0]
        probability = models['parkinsons'].predict_proba(input_df)[0]
        
        return {
            'prediction': 'Parkinsons Disease' if prediction == 1 else 'Healthy',
            'confidence': float(max(probability)),
            'probability_healthy': float(probability[0]),
            'probability_parkinsons': float(probability[1])
        }
    except Exception as e:
        return {'error': str(e)}

def predict_cardio(data):
    try:
        patient_data = {
            'age': data.get('age', 0),
            'gender': data.get('gender', 1),
            'height': data.get('height', 0),
            'weight': data.get('weight', 0),
            'ap_hi': data.get('ap_hi', 0),
            'ap_lo': data.get('ap_lo', 0),
            'cholesterol': data.get('cholesterol', 1),
            'gluc': data.get('gluc', 1),
            'smoke': data.get('smoke', 0),
            'alco': data.get('alco', 0),
            'active': data.get('active', 1)
        }
        
        input_df = pd.DataFrame([patient_data])
        
        if 'bmi' not in input_df.columns:
            height_m = input_df['height'] / 100
            height_m = height_m.replace(0, 1.7)  # Default height if 0
            input_df['bmi'] = input_df['weight'] / (height_m ** 2)
        
        input_df['pulse_pressure'] = input_df['ap_hi'] - input_df['ap_lo']
        input_df['age_bmi'] = input_df['age'] * input_df['bmi']
        input_df['risk_score'] = (input_df['cholesterol'] + input_df['gluc'] + 
                                 input_df['smoke'] + input_df['alco'] - input_df['active'])
        input_df['bp_ratio'] = input_df['ap_hi'] / input_df['ap_lo'].replace(0, 1)
        
        age_val = input_df['age'].iloc[0]
        if age_val <= 40:
            input_df['age_group'] = 0
        elif age_val <= 50:
            input_df['age_group'] = 1
        elif age_val <= 60:
            input_df['age_group'] = 2
        else:
            input_df['age_group'] = 3
        
        if 'cardio' in features:
            for feature in features['cardio']:
                if feature not in input_df.columns:
                    input_df[feature] = 0
            input_df = input_df[features['cardio']]
        
        if 'cardio' in scalers:
            input_scaled = scalers['cardio'].transform(input_df)
        else:
            input_scaled = input_df
        
        prediction = models['cardio'].predict(input_scaled)[0]
        probability = models['cardio'].predict_proba(input_scaled)[0]
        
        return {
            'prediction': 'High Risk - Cardiovascular Disease' if prediction == 1 else 'Low Risk - Healthy',
            'confidence': float(max(probability)),
            'probability': float(probability[1] if prediction == 1 else probability[0])
        }
    except Exception as e:
        return {'error': str(e)}

def predict_anemia(data):
    try:
        blood_data = {
            'Gender': data.get('gender', 0),
            'Hemoglobin': data.get('hemoglobin', 0),
            'MCH': data.get('mch', 0),
            'MCHC': data.get('mchc', 0),
            'MCV': data.get('mcv', 0)
        }
        
        input_df = pd.DataFrame([blood_data])
        
        if 'anemia' in features:
            for feature in features['anemia']:
                if feature not in input_df.columns:
                    input_df[feature] = 0
            input_df = input_df[features['anemia']]
        
        prediction = models['anemia'].predict(input_df)[0]
        probability = models['anemia'].predict_proba(input_df)[0]
        
        return {
            'prediction': 'Anemia Detected' if prediction == 1 else 'No Anemia',
            'confidence': float(max(probability)),
            'probability': float(probability[1] if prediction == 1 else probability[0])
        }
    except Exception as e:
        return {'error': str(e)}

def predict_lung_cancer(data):
    try:
        input_df = pd.DataFrame([data])
        
        if 'lung_cancer' in features:
            for feature in features['lung_cancer']:
                if feature not in input_df.columns:
                    input_df[feature] = 0
            input_df = input_df[features['lung_cancer']]
        
        prediction = models['lung_cancer'].predict(input_df)[0]
        probability = models['lung_cancer'].predict_proba(input_df)[0]
        
        if 'lung_cancer' in encoders:
            diagnosis = encoders['lung_cancer'].inverse_transform([prediction])[0]
        else:
            diagnosis = 'YES' if prediction == 1 else 'NO'
        
        return {
            'prediction': f'Lung Cancer Risk: {diagnosis}',
            'confidence': float(max(probability)),
            'probability_no_cancer': float(probability[0]),
            'probability_cancer': float(probability[1]),
            'risk_level': 'High' if probability[1] > 0.7 else 'Medium' if probability[1] > 0.3 else 'Low'
        }
    except Exception as e:
        return {'error': str(e)}

def predict_heart_disease(data):
    try:
        if 'heart_disease' not in models:
            return {'error': 'Heart disease model not available'}
            
        input_dict = {
            "age": [data.get('age', 0)],
            "sex": [data.get('sex', 'Male')],
            "dataset": [data.get('dataset', 'Cleveland')],
            "cp": [data.get('cp', 'typical angina')],
            "trestbps": [data.get('trestbps', 120)],
            "chol": [data.get('chol', 200)],
            "fbs": [data.get('fbs', 'False')],
            "restecg": [data.get('restecg', 'normal')],
            "thalch": [data.get('thalch', 150)],
            "exang": [data.get('exang', 'False')],
            "oldpeak": [data.get('oldpeak', 0)],
            "slope": [data.get('slope', 'upsloping')],
            "ca": [data.get('ca', 0)],
            "thal": [data.get('thal', 'normal')],
        }
        
        df_input = pd.DataFrame(input_dict)
        
        if 'heart_disease' in encoders:
            for col in df_input.columns:
                if col in encoders['heart_disease']:
                    df_input[col] = encoders['heart_disease'][col].transform(df_input[col].astype(str))
        
        prob = models['heart_disease'].predict_proba(df_input)[0][1]
        pred = "HEART DISEASE" if prob >= 0.5 else "NO HEART DISEASE"
        
        return {
            'prediction': pred,
            'confidence': float(prob if prob >= 0.5 else 1-prob),
            'probability': float(prob)
        }
    except Exception as e:
        return {'error': str(e)}

def predict_liver(data):
    try:
        # Feature engineering as per notebook
        albumin_to_protein = data.get('albumin', 0) / max(data.get('total_proteins', 1), 0.1)
        bilirubin_ratio = data.get('direct_bilirubin', 0) / max(data.get('total_bilirubin', 1), 0.1)
        
        input_dict = {
            'Age': data.get('age', 0),
            'Gender': 1 if data.get('gender', '').lower() == 'male' else 0,
            'Total_Bilirubin': data.get('total_bilirubin', 0),
            'Direct_Bilirubin': data.get('direct_bilirubin', 0),
            'Alkaline_Phosphotase': data.get('alkaline_phosphotase', 0),
            'Alamine_Aminotransferase': data.get('sgpt', 0),
            'Aspartate_Aminotransferase': data.get('sgot', 0),
            'Total_Protiens': data.get('total_proteins', 0),
            'Albumin': data.get('albumin', 0),
            'Albumin_and_Globulin_Ratio': data.get('ag_ratio', 0),
            'Albumin_to_Protein_Ratio': albumin_to_protein,
            'Bilirubin_Ratio': bilirubin_ratio
        }
        
        df_input = pd.DataFrame([input_dict])
        
        prediction = models['liver'].predict(df_input)[0]
        probability = models['liver'].predict_proba(df_input)[0]
        
        return {
            'prediction': 'Liver Disease' if prediction == 1 else 'No Liver Disease',
            'confidence': float(max(probability)),
            'probability': float(probability[1] if prediction == 1 else probability[0])
        }
    except Exception as e:
        return {'error': str(e)}

def predict_kidney(data):
    try:
        # Feature engineering as per notebook
        al_sc_ratio = data.get('al', 0) / max(data.get('sc', 1), 0.1)
        al_bgr_ratio = data.get('al', 0) / max(data.get('bgr', 1), 0.1)
        pot_sod_ratio = data.get('pot', 0) / max(data.get('sod', 1), 0.1)
        sc_bu_ratio = data.get('sc', 0) / max(data.get('bu', 1), 0.1)
        
        input_dict = {
            'age': data.get('age', 0),
            'bp': data.get('bp', 0),
            'sg': data.get('sg', 0),
            'al': data.get('al', 0),
            'su': data.get('su', 0),
            'rbc': data.get('rbc', 'normal'),
            'pc': data.get('pc', 'normal'),
            'pcc': data.get('pcc', 'notpresent'),
            'ba': data.get('ba', 'notpresent'),
            'bgr': data.get('bgr', 0),
            'bu': data.get('bu', 0),
            'sc': data.get('sc', 0),
            'sod': data.get('sod', 0),
            'pot': data.get('pot', 0),
            'hemo': data.get('hemo', 0),
            'pcv': data.get('pcv', 0),
            'wc': data.get('wc', 0),
            'rc': data.get('rc', 0),
            'htn': data.get('htn', 'no'),
            'dm': data.get('dm', 'no'),
            'cad': data.get('cad', 'no'),
            'appet': data.get('appet', 'good'),
            'pe': data.get('pe', 'no'),
            'ane': data.get('ane', 'no'),
            'al_sc_ratio': al_sc_ratio,
            'al_bgr_ratio': al_bgr_ratio,
            'pot_sod_ratio': pot_sod_ratio,
            'sc_bu_ratio': sc_bu_ratio
        }
        
        df_input = pd.DataFrame([input_dict])
        
        # Encode categorical columns
        if 'kidney' in encoders:
            for col, encoder in encoders['kidney'].items():
                if col in df_input.columns:
                    try:
                        df_input[col] = encoder.transform(df_input[col].astype(str))
                    except:
                        df_input[col] = 0
        
        prediction = models['kidney'].predict(df_input)[0]
        probability = models['kidney'].predict_proba(df_input)[0]
        
        return {
            'prediction': 'Chronic Kidney Disease' if prediction == 1 else 'No Kidney Disease',
            'confidence': float(max(probability)),
            'probability': float(probability[1] if prediction == 1 else probability[0])
        }
    except Exception as e:
        return {'error': str(e)}

@app.route('/api/predict', methods=['POST'])
def predict():
    try:
        data = request.get_json()
        disease_type = data.get('disease_type')
        patient_data = data.get('patient_data')
        
        if not disease_type or not patient_data:
            return jsonify({'error': 'Missing disease_type or patient_data'}), 400
        
        if disease_type == 'diabetes':
            result = predict_diabetes(patient_data)
        elif disease_type == 'thyroid':
            result = predict_thyroid(patient_data)
        elif disease_type == 'cardio':
            result = predict_cardio(patient_data)
        elif disease_type == 'anemia':
            result = predict_anemia(patient_data)
        elif disease_type == 'parkinsons':
            result = predict_parkinsons(patient_data)
        elif disease_type == 'lung_cancer':
            result = predict_lung_cancer(patient_data)
        elif disease_type == 'heart_disease':
            result = predict_heart_disease(patient_data)
        elif disease_type == 'liver':
            result = predict_liver(patient_data)
        elif disease_type == 'kidney':
            result = predict_kidney(patient_data)
        else:
            return jsonify({'error': 'Invalid disease type'}), 400
        
        return jsonify(result)
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/diseases', methods=['GET'])
def get_diseases():
    diseases = [
        {
            'id': 'diabetes',
            'name': 'Diabetes',
            'fields': [
                {'name': 'pregnancies', 'type': 'number', 'label': 'Pregnancies'},
                {'name': 'glucose', 'type': 'number', 'label': 'Glucose Level'},
                {'name': 'blood_pressure', 'type': 'number', 'label': 'Blood Pressure'},
                {'name': 'skin_thickness', 'type': 'number', 'label': 'Skin Thickness'},
                {'name': 'insulin', 'type': 'number', 'label': 'Insulin'},
                {'name': 'bmi', 'type': 'number', 'label': 'BMI'},
                {'name': 'diabetes_pedigree', 'type': 'number', 'label': 'Diabetes Pedigree Function'},
                {'name': 'age', 'type': 'number', 'label': 'Age'}
            ]
        },
        {
            'id': 'thyroid',
            'name': 'Thyroid Disease',
            'fields': [
                {'name': 'age', 'type': 'number', 'label': 'Age'},
                {'name': 'sex', 'type': 'select', 'label': 'Sex', 'options': ['M', 'F']},
                {'name': 'on_thyroxine', 'type': 'select', 'label': 'On Thyroxine', 'options': ['t', 'f']},
                {'name': 'query_on_thyroxine', 'type': 'select', 'label': 'Query on Thyroxine', 'options': ['t', 'f']},
                {'name': 'on_antithyroid_med', 'type': 'select', 'label': 'On Antithyroid Medication', 'options': ['t', 'f']},
                {'name': 'sick', 'type': 'select', 'label': 'Sick', 'options': ['t', 'f']},
                {'name': 'pregnant', 'type': 'select', 'label': 'Pregnant', 'options': ['t', 'f']},
                {'name': 'thyroid_surgery', 'type': 'select', 'label': 'Thyroid Surgery', 'options': ['t', 'f']},
                {'name': 'I131_treatment', 'type': 'select', 'label': 'I131 Treatment', 'options': ['t', 'f']},
                {'name': 'query_hypothyroid', 'type': 'select', 'label': 'Query Hypothyroid', 'options': ['t', 'f']},
                {'name': 'query_hyperthyroid', 'type': 'select', 'label': 'Query Hyperthyroid', 'options': ['t', 'f']},
                {'name': 'lithium', 'type': 'select', 'label': 'Lithium', 'options': ['t', 'f']},
                {'name': 'goitre', 'type': 'select', 'label': 'Goitre', 'options': ['t', 'f']},
                {'name': 'tumor', 'type': 'select', 'label': 'Tumor', 'options': ['t', 'f']},
                {'name': 'hypopituitary', 'type': 'select', 'label': 'Hypopituitary', 'options': ['t', 'f']},
                {'name': 'psych', 'type': 'select', 'label': 'Psych', 'options': ['t', 'f']},
                {'name': 'TSH_measured', 'type': 'select', 'label': 'TSH Measured', 'options': [{'value': 1, 'label': 'Yes'}, {'value': 0, 'label': 'No'}]},
                {'name': 'TSH', 'type': 'number', 'label': 'TSH Level'},
                {'name': 'T3_measured', 'type': 'select', 'label': 'T3 Measured', 'options': [{'value': 1, 'label': 'Yes'}, {'value': 0, 'label': 'No'}]},
                {'name': 'T3', 'type': 'number', 'label': 'T3 Level'},
                {'name': 'TT4_measured', 'type': 'select', 'label': 'TT4 Measured', 'options': [{'value': 1, 'label': 'Yes'}, {'value': 0, 'label': 'No'}]},
                {'name': 'TT4', 'type': 'number', 'label': 'TT4 Level'},
                {'name': 'T4U_measured', 'type': 'select', 'label': 'T4U Measured', 'options': [{'value': 1, 'label': 'Yes'}, {'value': 0, 'label': 'No'}]},
                {'name': 'T4U', 'type': 'number', 'label': 'T4U Level'},
                {'name': 'FTI_measured', 'type': 'select', 'label': 'FTI Measured', 'options': [{'value': 1, 'label': 'Yes'}, {'value': 0, 'label': 'No'}]},
                {'name': 'FTI', 'type': 'number', 'label': 'FTI Level'}
            ]
        },
        {
            'id': 'cardio',
            'name': 'Cardiovascular Disease',
            'fields': [
                {'name': 'age', 'type': 'number', 'label': 'Age'},
                {'name': 'gender', 'type': 'select', 'label': 'Gender', 'options': [{'value': 1, 'label': 'Female'}, {'value': 2, 'label': 'Male'}]},
                {'name': 'height', 'type': 'number', 'label': 'Height (cm)'},
                {'name': 'weight', 'type': 'number', 'label': 'Weight (kg)'},
                {'name': 'ap_hi', 'type': 'number', 'label': 'Systolic BP'},
                {'name': 'ap_lo', 'type': 'number', 'label': 'Diastolic BP'},
                {'name': 'cholesterol', 'type': 'select', 'label': 'Cholesterol', 'options': [{'value': 1, 'label': 'Normal'}, {'value': 2, 'label': 'Above Normal'}, {'value': 3, 'label': 'Well Above Normal'}]},
                {'name': 'gluc', 'type': 'select', 'label': 'Glucose', 'options': [{'value': 1, 'label': 'Normal'}, {'value': 2, 'label': 'Above Normal'}, {'value': 3, 'label': 'Well Above Normal'}]},
                {'name': 'smoke', 'type': 'select', 'label': 'Smoking', 'options': [{'value': 0, 'label': 'No'}, {'value': 1, 'label': 'Yes'}]},
                {'name': 'alco', 'type': 'select', 'label': 'Alcohol', 'options': [{'value': 0, 'label': 'No'}, {'value': 1, 'label': 'Yes'}]},
                {'name': 'active', 'type': 'select', 'label': 'Physical Activity', 'options': [{'value': 0, 'label': 'No'}, {'value': 1, 'label': 'Yes'}]}
            ]
        },
        {
            'id': 'anemia',
            'name': 'Anemia',
            'fields': [
                {'name': 'gender', 'type': 'select', 'label': 'Gender', 'options': [{'value': 0, 'label': 'Female'}, {'value': 1, 'label': 'Male'}]},
                {'name': 'hemoglobin', 'type': 'number', 'label': 'Hemoglobin (g/dL)'},
                {'name': 'mch', 'type': 'number', 'label': 'MCH (pg)'},
                {'name': 'mchc', 'type': 'number', 'label': 'MCHC (g/dL)'},
                {'name': 'mcv', 'type': 'number', 'label': 'MCV (fL)'}
            ]
        },
        {
            'id': 'parkinsons',
            'name': 'Parkinsons Disease',
            'fields': [
                {'name': 'MDVP:Fo(Hz)', 'type': 'number', 'label': 'Average vocal fundamental frequency'},
                {'name': 'MDVP:Fhi(Hz)', 'type': 'number', 'label': 'Maximum vocal fundamental frequency'},
                {'name': 'MDVP:Flo(Hz)', 'type': 'number', 'label': 'Minimum vocal fundamental frequency'},
                {'name': 'MDVP:Jitter(%)', 'type': 'number', 'label': 'Jitter percentage'},
                {'name': 'MDVP:Jitter(Abs)', 'type': 'number', 'label': 'Absolute jitter'},
                {'name': 'MDVP:RAP', 'type': 'number', 'label': 'Relative average perturbation'},
                {'name': 'MDVP:PPQ', 'type': 'number', 'label': 'Five-point period perturbation quotient'},
                {'name': 'Jitter:DDP', 'type': 'number', 'label': 'Average absolute difference of differences'},
                {'name': 'MDVP:Shimmer', 'type': 'number', 'label': 'Shimmer'},
                {'name': 'MDVP:Shimmer(dB)', 'type': 'number', 'label': 'Shimmer in dB'},
                {'name': 'Shimmer:APQ3', 'type': 'number', 'label': '3-point amplitude perturbation quotient'},
                {'name': 'Shimmer:APQ5', 'type': 'number', 'label': '5-point amplitude perturbation quotient'},
                {'name': 'MDVP:APQ', 'type': 'number', 'label': '11-point amplitude perturbation quotient'},
                {'name': 'Shimmer:DDA', 'type': 'number', 'label': 'Average absolute differences between consecutive differences'},
                {'name': 'NHR', 'type': 'number', 'label': 'Noise-to-harmonics ratio'},
                {'name': 'HNR', 'type': 'number', 'label': 'Harmonics-to-noise ratio'},
                {'name': 'RPDE', 'type': 'number', 'label': 'Recurrence period density entropy'},
                {'name': 'DFA', 'type': 'number', 'label': 'Detrended fluctuation analysis'},
                {'name': 'spread1', 'type': 'number', 'label': 'Nonlinear measure 1'},
                {'name': 'spread2', 'type': 'number', 'label': 'Nonlinear measure 2'},
                {'name': 'D2', 'type': 'number', 'label': 'Correlation dimension'},
                {'name': 'PPE', 'type': 'number', 'label': 'Pitch period entropy'}
            ]
        },
        {
            'id': 'lung_cancer',
            'name': 'Lung Cancer',
            'fields': [
                {'name': 'AGE', 'type': 'number', 'label': 'Age'},
                {'name': 'GENDER', 'type': 'select', 'label': 'Gender', 'options': [{'value': 0, 'label': 'Female'}, {'value': 1, 'label': 'Male'}]},
                {'name': 'SMOKING', 'type': 'select', 'label': 'Smoking', 'options': [{'value': 0, 'label': 'No'}, {'value': 1, 'label': 'Yes'}]},
                {'name': 'FINGER_DISCOLORATION', 'type': 'select', 'label': 'Finger Discoloration', 'options': [{'value': 0, 'label': 'No'}, {'value': 1, 'label': 'Yes'}]},
                {'name': 'MENTAL_STRESS', 'type': 'select', 'label': 'Mental Stress', 'options': [{'value': 0, 'label': 'No'}, {'value': 1, 'label': 'Yes'}]},
                {'name': 'EXPOSURE_TO_POLLUTION', 'type': 'select', 'label': 'Pollution Exposure', 'options': [{'value': 0, 'label': 'No'}, {'value': 1, 'label': 'Yes'}]},
                {'name': 'LONG_TERM_ILLNESS', 'type': 'select', 'label': 'Long Term Illness', 'options': [{'value': 0, 'label': 'No'}, {'value': 1, 'label': 'Yes'}]},
                {'name': 'ENERGY_LEVEL', 'type': 'number', 'label': 'Energy Level (0-100)'},
                {'name': 'IMMUNE_WEAKNESS', 'type': 'select', 'label': 'Immune Weakness', 'options': [{'value': 0, 'label': 'No'}, {'value': 1, 'label': 'Yes'}]},
                {'name': 'BREATHING_ISSUE', 'type': 'select', 'label': 'Breathing Issues', 'options': [{'value': 0, 'label': 'No'}, {'value': 1, 'label': 'Yes'}]},
                {'name': 'ALCOHOL_CONSUMPTION', 'type': 'select', 'label': 'Alcohol Consumption', 'options': [{'value': 0, 'label': 'No'}, {'value': 1, 'label': 'Yes'}]},
                {'name': 'THROAT_DISCOMFORT', 'type': 'select', 'label': 'Throat Discomfort', 'options': [{'value': 0, 'label': 'No'}, {'value': 1, 'label': 'Yes'}]},
                {'name': 'OXYGEN_SATURATION', 'type': 'number', 'label': 'Oxygen Saturation (%)'},
                {'name': 'CHEST_TIGHTNESS', 'type': 'select', 'label': 'Chest Tightness', 'options': [{'value': 0, 'label': 'No'}, {'value': 1, 'label': 'Yes'}]},
                {'name': 'FAMILY_HISTORY', 'type': 'select', 'label': 'Family History', 'options': [{'value': 0, 'label': 'No'}, {'value': 1, 'label': 'Yes'}]},
                {'name': 'SMOKING_FAMILY_HISTORY', 'type': 'select', 'label': 'Smoking Family History', 'options': [{'value': 0, 'label': 'No'}, {'value': 1, 'label': 'Yes'}]},
                {'name': 'STRESS_IMMUNE', 'type': 'select', 'label': 'Stress Immune', 'options': [{'value': 0, 'label': 'No'}, {'value': 1, 'label': 'Yes'}]}
            ]
        },
        {
            'id': 'heart_disease',
            'name': 'Heart Disease',
            'fields': [
                {'name': 'age', 'type': 'number', 'label': 'Age'},
                {'name': 'sex', 'type': 'select', 'label': 'Sex', 'options': ['Male', 'Female']},
                {'name': 'dataset', 'type': 'select', 'label': 'Dataset', 'options': ['Cleveland', 'Hungarian', 'Switzerland', 'VA Long Beach']},
                {'name': 'cp', 'type': 'select', 'label': 'Chest Pain Type', 'options': ['typical angina', 'atypical angina', 'non-anginal', 'asymptomatic']},
                {'name': 'trestbps', 'type': 'number', 'label': 'Resting Blood Pressure'},
                {'name': 'chol', 'type': 'number', 'label': 'Cholesterol'},
                {'name': 'fbs', 'type': 'select', 'label': 'Fasting Blood Sugar > 120', 'options': ['True', 'False']},
                {'name': 'restecg', 'type': 'select', 'label': 'Resting ECG', 'options': ['normal', 'lv hypertrophy', 'st-t abnormality']},
                {'name': 'thalch', 'type': 'number', 'label': 'Max Heart Rate'},
                {'name': 'exang', 'type': 'select', 'label': 'Exercise Induced Angina', 'options': ['True', 'False']},
                {'name': 'oldpeak', 'type': 'number', 'label': 'ST Depression'},
                {'name': 'slope', 'type': 'select', 'label': 'Slope', 'options': ['upsloping', 'flat', 'downsloping']},
                {'name': 'ca', 'type': 'number', 'label': 'Number of Major Vessels'},
                {'name': 'thal', 'type': 'select', 'label': 'Thalassemia', 'options': ['normal', 'fixed defect', 'reversable defect']}
            ]
        },
        {
            'id': 'liver',
            'name': 'Liver Disease',
            'fields': [
                {'name': 'age', 'type': 'number', 'label': 'Age'},
                {'name': 'gender', 'type': 'select', 'label': 'Gender', 'options': ['Male', 'Female']},
                {'name': 'total_bilirubin', 'type': 'number', 'label': 'Total Bilirubin (mg/dL)'},
                {'name': 'direct_bilirubin', 'type': 'number', 'label': 'Direct Bilirubin (mg/dL)'},
                {'name': 'alkaline_phosphotase', 'type': 'number', 'label': 'Alkaline Phosphotase (IU/L)'},
                {'name': 'sgpt', 'type': 'number', 'label': 'SGPT/ALT (IU/L)'},
                {'name': 'sgot', 'type': 'number', 'label': 'SGOT/AST (IU/L)'},
                {'name': 'total_proteins', 'type': 'number', 'label': 'Total Proteins (g/dL)'},
                {'name': 'albumin', 'type': 'number', 'label': 'Albumin (g/dL)'},
                {'name': 'ag_ratio', 'type': 'number', 'label': 'Albumin/Globulin Ratio'}
            ]
        },
        {
            'id': 'kidney',
            'name': 'Kidney Disease',
            'fields': [
                {'name': 'age', 'type': 'number', 'label': 'Age'},
                {'name': 'bp', 'type': 'number', 'label': 'Blood Pressure (mmHg)'},
                {'name': 'sg', 'type': 'number', 'label': 'Specific Gravity'},
                {'name': 'al', 'type': 'number', 'label': 'Albumin (0-5)'},
                {'name': 'su', 'type': 'number', 'label': 'Sugar (0-5)'},
                {'name': 'rbc', 'type': 'select', 'label': 'Red Blood Cells', 'options': ['normal', 'abnormal']},
                {'name': 'pc', 'type': 'select', 'label': 'Pus Cell', 'options': ['normal', 'abnormal']},
                {'name': 'pcc', 'type': 'select', 'label': 'Pus Cell Clumps', 'options': ['present', 'notpresent']},
                {'name': 'ba', 'type': 'select', 'label': 'Bacteria', 'options': ['present', 'notpresent']},
                {'name': 'bgr', 'type': 'number', 'label': 'Blood Glucose Random (mg/dL)'},
                {'name': 'bu', 'type': 'number', 'label': 'Blood Urea (mg/dL)'},
                {'name': 'sc', 'type': 'number', 'label': 'Serum Creatinine (mg/dL)'},
                {'name': 'sod', 'type': 'number', 'label': 'Sodium (mEq/L)'},
                {'name': 'pot', 'type': 'number', 'label': 'Potassium (mEq/L)'},
                {'name': 'hemo', 'type': 'number', 'label': 'Hemoglobin (g/dL)'},
                {'name': 'pcv', 'type': 'number', 'label': 'Packed Cell Volume (%)'},
                {'name': 'wc', 'type': 'number', 'label': 'White Blood Cell Count'},
                {'name': 'rc', 'type': 'number', 'label': 'Red Blood Cell Count'},
                {'name': 'htn', 'type': 'select', 'label': 'Hypertension', 'options': ['yes', 'no']},
                {'name': 'dm', 'type': 'select', 'label': 'Diabetes Mellitus', 'options': ['yes', 'no']},
                {'name': 'cad', 'type': 'select', 'label': 'Coronary Artery Disease', 'options': ['yes', 'no']},
                {'name': 'appet', 'type': 'select', 'label': 'Appetite', 'options': ['good', 'poor']},
                {'name': 'pe', 'type': 'select', 'label': 'Pedal Edema', 'options': ['yes', 'no']},
                {'name': 'ane', 'type': 'select', 'label': 'Anemia', 'options': ['yes', 'no']}
            ]
        }
    ]
    return jsonify(diseases)

if __name__ == '__main__':
    app.run(debug=True, port=5000)