import pandas as pd
import joblib

def predict_lung_cancer(patient_data):
    model = joblib.load('lungcancer_model.pkl')
    encoder = joblib.load('lungcancer_encoder.pkl')
    features = joblib.load('lungcancer_features.pkl')
    
    input_df = pd.DataFrame([patient_data])
    
    for feature in features:
        if feature not in input_df.columns:
            input_df[feature] = 0
    
    input_df = input_df[features]
    
    prediction = model.predict(input_df)[0]
    probability = model.predict_proba(input_df)[0]
    
    diagnosis = encoder.inverse_transform([prediction])[0]
    
    return {
        'diagnosis': diagnosis,
        'confidence': max(probability),
        'probability_no_cancer': probability[0],
        'probability_cancer': probability[1],
        'risk_level': 'High' if probability[1] > 0.7 else 'Medium' if probability[1] > 0.3 else 'Low'
    }

# Test cases
low_risk_patient = {
    'AGE': 35,
    'GENDER': 0,
    'SMOKING': 0,
    'FINGER_DISCOLORATION': 0,
    'MENTAL_STRESS': 0,
    'EXPOSURE_TO_POLLUTION': 0,
    'LONG_TERM_ILLNESS': 0,
    'ENERGY_LEVEL': 75.0,
    'IMMUNE_WEAKNESS': 0,
    'BREATHING_ISSUE': 0,
    'ALCOHOL_CONSUMPTION': 0,
    'THROAT_DISCOMFORT': 0,
    'OXYGEN_SATURATION': 98.0,
    'CHEST_TIGHTNESS': 0,
    'FAMILY_HISTORY': 0,
    'SMOKING_FAMILY_HISTORY': 0,
    'STRESS_IMMUNE': 0
}

high_risk_patient = {
    'AGE': 65,
    'GENDER': 1,
    'SMOKING': 1,
    'FINGER_DISCOLORATION': 1,
    'MENTAL_STRESS': 1,
    'EXPOSURE_TO_POLLUTION': 1,
    'LONG_TERM_ILLNESS': 1,
    'ENERGY_LEVEL': 45.0,
    'IMMUNE_WEAKNESS': 1,
    'BREATHING_ISSUE': 1,
    'ALCOHOL_CONSUMPTION': 1,
    'THROAT_DISCOMFORT': 1,
    'OXYGEN_SATURATION': 92.0,
    'CHEST_TIGHTNESS': 1,
    'FAMILY_HISTORY': 1,
    'SMOKING_FAMILY_HISTORY': 1,
    'STRESS_IMMUNE': 1
}

print("Testing Low Risk Patient:")
result = predict_lung_cancer(low_risk_patient)
print(f"Diagnosis: {result['diagnosis']}")
print(f"Confidence: {result['confidence']:.3f}")
print(f"Risk Level: {result['risk_level']}")
print(f"Probability No Cancer: {result['probability_no_cancer']:.3f}")
print(f"Probability Cancer: {result['probability_cancer']:.3f}")

print("\nTesting High Risk Patient:")
result = predict_lung_cancer(high_risk_patient)
print(f"Diagnosis: {result['diagnosis']}")
print(f"Confidence: {result['confidence']:.3f}")
print(f"Risk Level: {result['risk_level']}")
print(f"Probability No Cancer: {result['probability_no_cancer']:.3f}")
print(f"Probability Cancer: {result['probability_cancer']:.3f}")