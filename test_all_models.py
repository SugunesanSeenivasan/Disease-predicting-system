import requests
import json

# Test data for each disease
test_cases = {
    'diabetes': {
        'pregnancies': 2,
        'glucose': 120,
        'blood_pressure': 80,
        'skin_thickness': 20,
        'insulin': 100,
        'bmi': 25.5,
        'diabetes_pedigree': 0.5,
        'age': 35
    },
    'thyroid': {
        'age': 45,
        'sex': 'F',
        'TSH': 2.5,
        'T3': 1.2,
        'TT4': 8.5
    },
    'cardio': {
        'age': 50,
        'gender': 1,
        'height': 170,
        'weight': 70,
        'ap_hi': 120,
        'ap_lo': 80,
        'cholesterol': 1,
        'gluc': 1,
        'smoke': 0,
        'alco': 0,
        'active': 1
    },
    'anemia': {
        'gender': 0,
        'hemoglobin': 12.5,
        'mch': 28.0,
        'mchc': 33.0,
        'mcv': 85.0
    },
    'parkinsons': {
        'MDVP:Fo(Hz)': 150.0,
        'MDVP:Fhi(Hz)': 200.0,
        'MDVP:Flo(Hz)': 100.0,
        'MDVP:Jitter(%)': 0.005,
        'MDVP:Shimmer': 0.03,
        'NHR': 0.02,
        'HNR': 20.0,
        'RPDE': 0.5,
        'DFA': 0.7,
        'spread1': -5.0,
        'spread2': 0.2,
        'D2': 2.5,
        'PPE': 0.15
    },
    'lung_cancer': {
        'AGE': 45,
        'GENDER': 1,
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
    },
    'heart_disease': {
        'age': 55,
        'sex': 'Male',
        'dataset': 'Cleveland',
        'cp': 'typical angina',
        'trestbps': 130,
        'chol': 220,
        'fbs': 'False',
        'restecg': 'normal',
        'thalch': 150,
        'exang': 'False',
        'oldpeak': 1.0,
        'slope': 'upsloping',
        'ca': 0,
        'thal': 'normal'
    },
    'liver': {
        'age': 40,
        'gender': 'Male',
        'total_bilirubin': 1.0,
        'direct_bilirubin': 0.3,
        'alkaline_phosphotase': 200,
        'sgpt': 30,
        'sgot': 25,
        'total_proteins': 7.0,
        'albumin': 4.0,
        'ag_ratio': 1.5
    },
    'kidney': {
        'age': 50,
        'bp': 120,
        'sg': 1.020,
        'al': 0,
        'su': 0,
        'rbc': 'normal',
        'pc': 'normal',
        'pcc': 'notpresent',
        'ba': 'notpresent',
        'bgr': 100,
        'bu': 30,
        'sc': 1.0,
        'sod': 140,
        'pot': 4.0,
        'hemo': 14.0,
        'pcv': 42,
        'wc': 8000,
        'rc': 4.5,
        'htn': 'no',
        'dm': 'no',
        'cad': 'no',
        'appet': 'good',
        'pe': 'no',
        'ane': 'no'
    }
}

def test_model(disease_type, test_data):
    url = 'http://localhost:5000/api/predict'
    payload = {
        'disease_type': disease_type,
        'patient_data': test_data
    }
    
    try:
        response = requests.post(url, json=payload)
        if response.status_code == 200:
            result = response.json()
            print(f"✅ {disease_type.upper()} - SUCCESS")
            print(f"   Prediction: {result.get('prediction', 'N/A')}")
            print(f"   Confidence: {result.get('confidence', 'N/A')}")
            if 'risk_level' in result:
                print(f"   Risk Level: {result['risk_level']}")
            print()
            return True
        else:
            print(f"❌ {disease_type.upper()} - HTTP ERROR: {response.status_code}")
            print(f"   Response: {response.text}")
            print()
            return False
    except Exception as e:
        print(f"❌ {disease_type.upper()} - CONNECTION ERROR: {str(e)}")
        print()
        return False

def main():
    print("🧪 Testing All Disease Prediction Models")
    print("=" * 50)
    
    # Test server connection
    try:
        response = requests.get('http://localhost:5000/api/diseases')
        if response.status_code != 200:
            print("❌ Backend server is not running on http://localhost:5000")
            print("Please start the backend server first.")
            return
    except:
        print("❌ Cannot connect to backend server")
        print("Please start the backend server first.")
        return
    
    print("✅ Backend server is running")
    print()
    
    # Test each model
    success_count = 0
    total_count = len(test_cases)
    
    for disease_type, test_data in test_cases.items():
        if test_model(disease_type, test_data):
            success_count += 1
    
    print("=" * 50)
    print(f"📊 SUMMARY: {success_count}/{total_count} models working correctly")
    
    if success_count == total_count:
        print("🎉 All models are properly integrated!")
    else:
        print("⚠️  Some models need attention.")

if __name__ == "__main__":
    main()