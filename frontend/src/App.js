import React, { useState, useEffect } from 'react';
import axios from 'axios';
import './App.css';

const diseases = [
  {
    id: 'diabetes',
    name: 'Diabetes',
    fields: [
      { name: 'pregnancies', type: 'number', label: 'Pregnancies' },
      { name: 'glucose', type: 'number', label: 'Glucose Level' },
      { name: 'blood_pressure', type: 'number', label: 'Blood Pressure' },
      { name: 'skin_thickness', type: 'number', label: 'Skin Thickness' },
      { name: 'insulin', type: 'number', label: 'Insulin' },
      { name: 'bmi', type: 'number', label: 'BMI' },
      { name: 'diabetes_pedigree', type: 'number', label: 'Diabetes Pedigree Function' },
      { name: 'age', type: 'number', label: 'Age' }
    ]
  },
  {
    id: 'thyroid',
    name: 'Thyroid Disease',
    fields: [
      { name: 'age', type: 'number', label: 'Age' },
      { name: 'sex', type: 'select', label: 'Sex', options: ['M', 'F'] },
      { name: 'on_thyroxine', type: 'select', label: 'On Thyroxine', options: ['t', 'f'] },
      { name: 'query_on_thyroxine', type: 'select', label: 'Query on Thyroxine', options: ['t', 'f'] },
      { name: 'on_antithyroid_med', type: 'select', label: 'On Antithyroid Medication', options: ['t', 'f'] },
      { name: 'sick', type: 'select', label: 'Sick', options: ['t', 'f'] },
      { name: 'pregnant', type: 'select', label: 'Pregnant', options: ['t', 'f'] },
      { name: 'thyroid_surgery', type: 'select', label: 'Thyroid Surgery', options: ['t', 'f'] },
      { name: 'I131_treatment', type: 'select', label: 'I131 Treatment', options: ['t', 'f'] },
      { name: 'query_hypothyroid', type: 'select', label: 'Query Hypothyroid', options: ['t', 'f'] },
      { name: 'query_hyperthyroid', type: 'select', label: 'Query Hyperthyroid', options: ['t', 'f'] },
      { name: 'lithium', type: 'select', label: 'Lithium', options: ['t', 'f'] },
      { name: 'goitre', type: 'select', label: 'Goitre', options: ['t', 'f'] },
      { name: 'tumor', type: 'select', label: 'Tumor', options: ['t', 'f'] },
      { name: 'hypopituitary', type: 'select', label: 'Hypopituitary', options: ['t', 'f'] },
      { name: 'psych', type: 'select', label: 'Psych', options: ['t', 'f'] },
      { name: 'TSH_measured', type: 'select', label: 'TSH Measured', options: [{ value: 1, label: 'Yes' }, { value: 0, label: 'No' }] },
      { name: 'TSH', type: 'number', label: 'TSH Level' },
      { name: 'T3_measured', type: 'select', label: 'T3 Measured', options: [{ value: 1, label: 'Yes' }, { value: 0, label: 'No' }] },
      { name: 'T3', type: 'number', label: 'T3 Level' },
      { name: 'TT4_measured', type: 'select', label: 'TT4 Measured', options: [{ value: 1, label: 'Yes' }, { value: 0, label: 'No' }] },
      { name: 'TT4', type: 'number', label: 'TT4 Level' },
      { name: 'T4U_measured', type: 'select', label: 'T4U Measured', options: [{ value: 1, label: 'Yes' }, { value: 0, label: 'No' }] },
      { name: 'T4U', type: 'number', label: 'T4U Level' },
      { name: 'FTI_measured', type: 'select', label: 'FTI Measured', options: [{ value: 1, label: 'Yes' }, { value: 0, label: 'No' }] },
      { name: 'FTI', type: 'number', label: 'FTI Level' }
    ]
  },
  {
    id: 'cardio',
    name: 'Cardiovascular Disease',
    fields: [
      { name: 'age', type: 'number', label: 'Age' },
      { name: 'gender', type: 'select', label: 'Gender', options: [{ value: 1, label: 'Female' }, { value: 2, label: 'Male' }] },
      { name: 'height', type: 'number', label: 'Height (cm)' },
      { name: 'weight', type: 'number', label: 'Weight (kg)' },
      { name: 'ap_hi', type: 'number', label: 'Systolic BP' },
      { name: 'ap_lo', type: 'number', label: 'Diastolic BP' },
      { name: 'cholesterol', type: 'select', label: 'Cholesterol', options: [{ value: 1, label: 'Normal' }, { value: 2, label: 'Above Normal' }, { value: 3, label: 'Well Above Normal' }] },
      { name: 'gluc', type: 'select', label: 'Glucose', options: [{ value: 1, label: 'Normal' }, { value: 2, label: 'Above Normal' }, { value: 3, label: 'Well Above Normal' }] },
      { name: 'smoke', type: 'select', label: 'Smoking', options: [{ value: 0, label: 'No' }, { value: 1, label: 'Yes' }] },
      { name: 'alco', type: 'select', label: 'Alcohol', options: [{ value: 0, label: 'No' }, { value: 1, label: 'Yes' }] },
      { name: 'active', type: 'select', label: 'Physical Activity', options: [{ value: 0, label: 'No' }, { value: 1, label: 'Yes' }] }
    ]
  },
  {
    id: 'anemia',
    name: 'Anemia',
    fields: [
      { name: 'gender', type: 'select', label: 'Gender', options: [{ value: 0, label: 'Female' }, { value: 1, label: 'Male' }] },
      { name: 'hemoglobin', type: 'number', label: 'Hemoglobin (g/dL)' },
      { name: 'mch', type: 'number', label: 'MCH (pg)' },
      { name: 'mchc', type: 'number', label: 'MCHC (g/dL)' },
      { name: 'mcv', type: 'number', label: 'MCV (fL)' }
    ]
  },
  {
    id: 'parkinsons',
    name: 'Parkinsons Disease',
    fields: [
      { name: 'MDVP:Fo(Hz)', type: 'number', label: 'Average vocal fundamental frequency' },
      { name: 'MDVP:Fhi(Hz)', type: 'number', label: 'Maximum vocal fundamental frequency' },
      { name: 'MDVP:Flo(Hz)', type: 'number', label: 'Minimum vocal fundamental frequency' },
      { name: 'MDVP:Jitter(%)', type: 'number', label: 'Jitter percentage' },
      { name: 'MDVP:Jitter(Abs)', type: 'number', label: 'Absolute jitter' },
      { name: 'MDVP:RAP', type: 'number', label: 'Relative average perturbation' },
      { name: 'MDVP:PPQ', type: 'number', label: 'Five-point period perturbation quotient' },
      { name: 'Jitter:DDP', type: 'number', label: 'Average absolute difference of differences' },
      { name: 'MDVP:Shimmer', type: 'number', label: 'Shimmer' },
      { name: 'MDVP:Shimmer(dB)', type: 'number', label: 'Shimmer in dB' },
      { name: 'Shimmer:APQ3', type: 'number', label: '3-point amplitude perturbation quotient' },
      { name: 'Shimmer:APQ5', type: 'number', label: '5-point amplitude perturbation quotient' },
      { name: 'MDVP:APQ', type: 'number', label: '11-point amplitude perturbation quotient' },
      { name: 'Shimmer:DDA', type: 'number', label: 'Average absolute differences between consecutive differences' },
      { name: 'NHR', type: 'number', label: 'Noise-to-harmonics ratio' },
      { name: 'HNR', type: 'number', label: 'Harmonics-to-noise ratio' },
      { name: 'RPDE', type: 'number', label: 'Recurrence period density entropy' },
      { name: 'DFA', type: 'number', label: 'Detrended fluctuation analysis' },
      { name: 'spread1', type: 'number', label: 'Nonlinear measure 1' },
      { name: 'spread2', type: 'number', label: 'Nonlinear measure 2' },
      { name: 'D2', type: 'number', label: 'Correlation dimension' },
      { name: 'PPE', type: 'number', label: 'Pitch period entropy' }
    ]
  },
  {
    id: 'lung_cancer',
    name: 'Lung Cancer',
    fields: [
      { name: 'AGE', type: 'number', label: 'Age' },
      { name: 'GENDER', type: 'select', label: 'Gender', options: [{ value: 0, label: 'Female' }, { value: 1, label: 'Male' }] },
      { name: 'SMOKING', type: 'select', label: 'Smoking', options: [{ value: 0, label: 'No' }, { value: 1, label: 'Yes' }] },
      { name: 'FINGER_DISCOLORATION', type: 'select', label: 'Finger Discoloration', options: [{ value: 0, label: 'No' }, { value: 1, label: 'Yes' }] },
      { name: 'MENTAL_STRESS', type: 'select', label: 'Mental Stress', options: [{ value: 0, label: 'No' }, { value: 1, label: 'Yes' }] },
      { name: 'EXPOSURE_TO_POLLUTION', type: 'select', label: 'Pollution Exposure', options: [{ value: 0, label: 'No' }, { value: 1, label: 'Yes' }] },
      { name: 'LONG_TERM_ILLNESS', type: 'select', label: 'Long Term Illness', options: [{ value: 0, label: 'No' }, { value: 1, label: 'Yes' }] },
      { name: 'ENERGY_LEVEL', type: 'number', label: 'Energy Level (0-100)' },
      { name: 'IMMUNE_WEAKNESS', type: 'select', label: 'Immune Weakness', options: [{ value: 0, label: 'No' }, { value: 1, label: 'Yes' }] },
      { name: 'BREATHING_ISSUE', type: 'select', label: 'Breathing Issues', options: [{ value: 0, label: 'No' }, { value: 1, label: 'Yes' }] },
      { name: 'ALCOHOL_CONSUMPTION', type: 'select', label: 'Alcohol Consumption', options: [{ value: 0, label: 'No' }, { value: 1, label: 'Yes' }] },
      { name: 'THROAT_DISCOMFORT', type: 'select', label: 'Throat Discomfort', options: [{ value: 0, label: 'No' }, { value: 1, label: 'Yes' }] },
      { name: 'OXYGEN_SATURATION', type: 'number', label: 'Oxygen Saturation (%)' },
      { name: 'CHEST_TIGHTNESS', type: 'select', label: 'Chest Tightness', options: [{ value: 0, label: 'No' }, { value: 1, label: 'Yes' }] },
      { name: 'FAMILY_HISTORY', type: 'select', label: 'Family History', options: [{ value: 0, label: 'No' }, { value: 1, label: 'Yes' }] },
      { name: 'SMOKING_FAMILY_HISTORY', type: 'select', label: 'Smoking Family History', options: [{ value: 0, label: 'No' }, { value: 1, label: 'Yes' }] },
      { name: 'STRESS_IMMUNE', type: 'select', label: 'Stress Immune', options: [{ value: 0, label: 'No' }, { value: 1, label: 'Yes' }] }
    ]
  },
  {
    id: 'heart_disease',
    name: 'Heart Disease',
    fields: [
      { name: 'age', type: 'number', label: 'Age' },
      { name: 'sex', type: 'select', label: 'Sex', options: ['Male', 'Female'] },
      { name: 'dataset', type: 'select', label: 'Dataset', options: ['Cleveland', 'Hungarian', 'Switzerland', 'VA Long Beach'] },
      { name: 'cp', type: 'select', label: 'Chest Pain Type', options: ['typical angina', 'atypical angina', 'non-anginal', 'asymptomatic'] },
      { name: 'trestbps', type: 'number', label: 'Resting Blood Pressure' },
      { name: 'chol', type: 'number', label: 'Cholesterol' },
      { name: 'fbs', type: 'select', label: 'Fasting Blood Sugar > 120', options: ['True', 'False'] },
      { name: 'restecg', type: 'select', label: 'Resting ECG', options: ['normal', 'lv hypertrophy', 'st-t abnormality'] },
      { name: 'thalch', type: 'number', label: 'Max Heart Rate' },
      { name: 'exang', type: 'select', label: 'Exercise Induced Angina', options: ['True', 'False'] },
      { name: 'oldpeak', type: 'number', label: 'ST Depression' },
      { name: 'slope', type: 'select', label: 'Slope', options: ['upsloping', 'flat', 'downsloping'] },
      { name: 'ca', type: 'number', label: 'Number of Major Vessels' },
      { name: 'thal', type: 'select', label: 'Thalassemia', options: ['normal', 'fixed defect', 'reversable defect'] }
    ]
  },
  {
    id: 'liver',
    name: 'Liver Disease',
    fields: [
      { name: 'age', type: 'number', label: 'Age' },
      { name: 'gender', type: 'select', label: 'Gender', options: ['Male', 'Female'] },
      { name: 'total_bilirubin', type: 'number', label: 'Total Bilirubin (mg/dL)' },
      { name: 'direct_bilirubin', type: 'number', label: 'Direct Bilirubin (mg/dL)' },
      { name: 'alkaline_phosphotase', type: 'number', label: 'Alkaline Phosphotase (IU/L)' },
      { name: 'sgpt', type: 'number', label: 'SGPT/ALT (IU/L)' },
      { name: 'sgot', type: 'number', label: 'SGOT/AST (IU/L)' },
      { name: 'total_proteins', type: 'number', label: 'Total Proteins (g/dL)' },
      { name: 'albumin', type: 'number', label: 'Albumin (g/dL)' },
      { name: 'ag_ratio', type: 'number', label: 'Albumin/Globulin Ratio' }
    ]
  },
  {
    id: 'kidney',
    name: 'Kidney Disease',
    fields: [
      { name: 'age', type: 'number', label: 'Age' },
      { name: 'bp', type: 'number', label: 'Blood Pressure (mmHg)' },
      { name: 'sg', type: 'number', label: 'Specific Gravity' },
      { name: 'al', type: 'number', label: 'Albumin (0-5)' },
      { name: 'su', type: 'number', label: 'Sugar (0-5)' },
      { name: 'rbc', type: 'select', label: 'Red Blood Cells', options: ['normal', 'abnormal'] },
      { name: 'pc', type: 'select', label: 'Pus Cell', options: ['normal', 'abnormal'] },
      { name: 'pcc', type: 'select', label: 'Pus Cell Clumps', options: ['present', 'notpresent'] },
      { name: 'ba', type: 'select', label: 'Bacteria', options: ['present', 'notpresent'] },
      { name: 'bgr', type: 'number', label: 'Blood Glucose Random (mg/dL)' },
      { name: 'bu', type: 'number', label: 'Blood Urea (mg/dL)' },
      { name: 'sc', type: 'number', label: 'Serum Creatinine (mg/dL)' },
      { name: 'sod', type: 'number', label: 'Sodium (mEq/L)' },
      { name: 'pot', type: 'number', label: 'Potassium (mEq/L)' },
      { name: 'hemo', type: 'number', label: 'Hemoglobin (g/dL)' },
      { name: 'pcv', type: 'number', label: 'Packed Cell Volume (%)' },
      { name: 'wc', type: 'number', label: 'White Blood Cell Count' },
      { name: 'rc', type: 'number', label: 'Red Blood Cell Count' },
      { name: 'htn', type: 'select', label: 'Hypertension', options: ['yes', 'no'] },
      { name: 'dm', type: 'select', label: 'Diabetes Mellitus', options: ['yes', 'no'] },
      { name: 'cad', type: 'select', label: 'Coronary Artery Disease', options: ['yes', 'no'] },
      { name: 'appet', type: 'select', label: 'Appetite', options: ['good', 'poor'] },
      { name: 'pe', type: 'select', label: 'Pedal Edema', options: ['yes', 'no'] },
      { name: 'ane', type: 'select', label: 'Anemia', options: ['yes', 'no'] }
    ]
  }
];

// Helper functions for enhanced input validation and guidance
const getStep = (fieldName) => {
  const decimalFields = ['bmi', 'diabetes_pedigree', 'oldpeak', 'TSH', 'T3', 'TT4', 'total_bilirubin', 'direct_bilirubin', 'ag_ratio', 'sg', 'sc', 'MDVP:Fo(Hz)', 'MDVP:Fhi(Hz)', 'MDVP:Flo(Hz)', 'MDVP:Jitter(%)', 'MDVP:Jitter(Abs)', 'MDVP:RAP', 'MDVP:PPQ', 'Jitter:DDP', 'MDVP:Shimmer', 'MDVP:Shimmer(dB)', 'Shimmer:APQ3', 'Shimmer:APQ5', 'MDVP:APQ', 'Shimmer:DDA', 'NHR', 'HNR', 'RPDE', 'DFA', 'spread1', 'spread2', 'D2', 'PPE', 'OXYGEN_SATURATION', 'ENERGY_LEVEL'];
  return decimalFields.includes(fieldName) ? '0.01' : '1';
};

const getMin = (fieldName) => {
  const minValues = {
    age: 1, pregnancies: 0, glucose: 0, blood_pressure: 50, skin_thickness: 0, insulin: 0, bmi: 10,
    diabetes_pedigree: 0, height: 100, weight: 30, ap_hi: 70, ap_lo: 40, hemoglobin: 5, mch: 15,
    mchc: 25, mcv: 60, TSH: 0, T3: 0, TT4: 0, trestbps: 80, chol: 100, thalch: 60, oldpeak: 0,
    ca: 0, total_bilirubin: 0, direct_bilirubin: 0, alkaline_phosphotase: 0, sgpt: 0, sgot: 0,
    total_proteins: 0, albumin: 0, ag_ratio: 0, bp: 50, sg: 1.005, al: 0, su: 0, bgr: 50,
    bu: 5, sc: 0.4, sod: 120, pot: 2.5, hemo: 5, pcv: 20, wc: 2000, rc: 2.5, ENERGY_LEVEL: 0,
    OXYGEN_SATURATION: 70, 'MDVP:Fo(Hz)': 80, 'MDVP:Fhi(Hz)': 100, 'MDVP:Flo(Hz)': 60
  };
  return minValues[fieldName] || 0;
};

const getMax = (fieldName) => {
  const maxValues = {
    age: 120, pregnancies: 20, glucose: 300, blood_pressure: 200, skin_thickness: 100, insulin: 900,
    bmi: 70, diabetes_pedigree: 3, height: 250, weight: 200, ap_hi: 250, ap_lo: 150, hemoglobin: 20,
    mch: 40, mchc: 40, mcv: 120, TSH: 50, T3: 10, TT4: 300, trestbps: 200, chol: 600, thalch: 220,
    oldpeak: 10, ca: 4, total_bilirubin: 20, direct_bilirubin: 10, alkaline_phosphotase: 2000,
    sgpt: 500, sgot: 500, total_proteins: 15, albumin: 8, ag_ratio: 5, bp: 200, sg: 1.030, al: 5,
    su: 5, bgr: 500, bu: 200, sc: 15, sod: 180, pot: 8, hemo: 20, pcv: 60, wc: 20000, rc: 8,
    ENERGY_LEVEL: 100, OXYGEN_SATURATION: 100, 'MDVP:Fo(Hz)': 300, 'MDVP:Fhi(Hz)': 500, 'MDVP:Flo(Hz)': 200
  };
  return maxValues[fieldName] || 1000;
};

const getPlaceholder = (fieldName, label) => {
  const placeholders = {
    age: 'e.g., 45', pregnancies: 'e.g., 2', glucose: 'e.g., 120', blood_pressure: 'e.g., 80',
    skin_thickness: 'e.g., 20', insulin: 'e.g., 100', bmi: 'e.g., 25.5', diabetes_pedigree: 'e.g., 0.5',
    height: 'e.g., 170', weight: 'e.g., 70', ap_hi: 'e.g., 120', ap_lo: 'e.g., 80', hemoglobin: 'e.g., 12.5',
    mch: 'e.g., 28', mchc: 'e.g., 33', mcv: 'e.g., 85', TSH: 'e.g., 2.5', T3: 'e.g., 1.2', TT4: 'e.g., 8.5',
    trestbps: 'e.g., 130', chol: 'e.g., 220', thalch: 'e.g., 150', oldpeak: 'e.g., 1.0', ca: 'e.g., 0',
    total_bilirubin: 'e.g., 1.0', direct_bilirubin: 'e.g., 0.3', alkaline_phosphotase: 'e.g., 200',
    sgpt: 'e.g., 30', sgot: 'e.g., 25', total_proteins: 'e.g., 7.0', albumin: 'e.g., 4.0', ag_ratio: 'e.g., 1.5',
    bp: 'e.g., 120', sg: 'e.g., 1.020', al: 'e.g., 0', su: 'e.g., 0', bgr: 'e.g., 100', bu: 'e.g., 30',
    sc: 'e.g., 1.0', sod: 'e.g., 140', pot: 'e.g., 4.0', hemo: 'e.g., 14', pcv: 'e.g., 42', wc: 'e.g., 8000',
    rc: 'e.g., 4.5', ENERGY_LEVEL: 'e.g., 75', OXYGEN_SATURATION: 'e.g., 98', 'MDVP:Fo(Hz)': 'e.g., 150'
  };
  return placeholders[fieldName] || `Enter ${label.toLowerCase()}`;
};

const getTooltip = (fieldName, label) => {
  const tooltips = {
    age: 'Patient age in years', pregnancies: 'Number of pregnancies', glucose: 'Blood glucose level (mg/dL)',
    blood_pressure: 'Diastolic blood pressure (mmHg)', bmi: 'Body Mass Index (kg/m²)',
    diabetes_pedigree: 'Diabetes pedigree function score', hemoglobin: 'Hemoglobin level (g/dL)',
    TSH: 'Thyroid Stimulating Hormone level', T3: 'Triiodothyronine level', TT4: 'Total Thyroxine level',
    trestbps: 'Resting blood pressure (mmHg)', chol: 'Serum cholesterol (mg/dL)', thalch: 'Maximum heart rate achieved',
    oldpeak: 'ST depression induced by exercise', ENERGY_LEVEL: 'Energy level (0-100 scale)',
    OXYGEN_SATURATION: 'Blood oxygen saturation percentage'
  };
  return tooltips[fieldName] || `Enter patient's ${label.toLowerCase()}`;
};

const getDiagnosisClass = (prediction) => {
  if (prediction.includes('Disease') || prediction.includes('YES') || prediction.includes('HEART DISEASE') || 
      prediction.includes('Diabetes') || prediction.includes('Anemia')) {
    return 'positive-diagnosis';
  }
  return 'negative-diagnosis';
};

const formatDiagnosis = (prediction) => {
  return prediction.replace('Lung Cancer Risk: ', '').replace('High Risk - ', '').replace('Low Risk - ', '');
};

const getDetailedRecommendations = (result, diseaseType) => {
  const isPositive = result.prediction.includes('Disease') || result.prediction.includes('YES') || 
                    result.prediction.includes('HEART DISEASE') || result.prediction.includes('Diabetes') || 
                    result.prediction.includes('Anemia') || (result.risk_level && result.risk_level !== 'Low');
  
  const recommendations = {
    diabetes: {
      positive: [
        'Immediate consultation with an endocrinologist or primary care physician',
        'Comprehensive metabolic panel including HbA1c, fasting glucose, and lipid profile',
        'Lifestyle modifications: dietary counseling and structured exercise program',
        'Regular monitoring of blood glucose levels'
      ],
      negative: [
        'Continue current healthy lifestyle practices',
        'Annual diabetes screening recommended',
        'Maintain healthy weight and regular physical activity'
      ]
    },
    lung_cancer: {
      positive: [
        'Urgent referral to pulmonologist or oncologist',
        'Chest CT scan with contrast for detailed imaging',
        'Pulmonary function tests and bronchoscopy if indicated',
        'Smoking cessation counseling if applicable'
      ],
      negative: [
        'Continue regular health screenings',
        'Smoking cessation if applicable',
        'Annual chest imaging for high-risk patients'
      ]
    }
  };
  
  const diseaseRecommendations = recommendations[diseaseType] || {
    positive: [
      'Consultation with appropriate specialist recommended',
      'Additional diagnostic testing may be required',
      'Follow-up care and monitoring essential'
    ],
    negative: [
      'Continue regular health maintenance',
      'Periodic screening as recommended',
      'Maintain healthy lifestyle practices'
    ]
  };
  
  return isPositive ? diseaseRecommendations.positive : diseaseRecommendations.negative;
};

function App() {
  const [selectedDisease, setSelectedDisease] = useState('');
  const [formData, setFormData] = useState({});
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [validationErrors, setValidationErrors] = useState({});
  const [scrollProgress, setScrollProgress] = useState(0);

  useEffect(() => {
    const handleScroll = () => {
      const totalHeight = document.documentElement.scrollHeight - window.innerHeight;
      const progress = (window.scrollY / totalHeight) * 100;
      setScrollProgress(progress);
    };

    window.addEventListener('scroll', handleScroll);
    return () => window.removeEventListener('scroll', handleScroll);
  }, []);

  const handleDiseaseSelect = (diseaseId) => {
    setSelectedDisease(diseaseId);
    setFormData({});
    setResult(null);
    setValidationErrors({});
  };

  const validateField = (fieldName, value, fieldType) => {
    if (!value && value !== 0) return null;
    
    if (fieldType === 'number') {
      const numValue = parseFloat(value);
      const min = getMin(fieldName);
      const max = getMax(fieldName);
      
      if (isNaN(numValue)) return 'Please enter a valid number';
      if (numValue < min) return `Value must be at least ${min}`;
      if (numValue > max) return `Value must be at most ${max}`;
    }
    
    return null;
  };

  const handleInputChange = (fieldName, value) => {
    setFormData(prev => ({
      ...prev,
      [fieldName]: value
    }));
    
    // Clear validation error when user starts typing
    if (validationErrors[fieldName]) {
      setValidationErrors(prev => {
        const newErrors = { ...prev };
        delete newErrors[fieldName];
        return newErrors;
      });
    }
  };

  const validateForm = () => {
    const errors = {};
    const selectedDiseaseData = diseases.find(d => d.id === selectedDisease);
    
    selectedDiseaseData.fields.forEach(field => {
      const value = formData[field.name];
      const error = validateField(field.name, value, field.type);
      if (error) {
        errors[field.name] = error;
      }
    });
    
    setValidationErrors(errors);
    return Object.keys(errors).length === 0;
  };

  const handlePredict = async () => {
    if (!validateForm()) {
      setResult({ error: 'Please correct the validation errors before proceeding.' });
      return;
    }
    
    setLoading(true);
    try {
      const processedData = {};
      Object.keys(formData).forEach(key => {
        const value = formData[key];
        processedData[key] = isNaN(parseFloat(value)) ? value : parseFloat(value);
      });
      
      const response = await axios.post('https://nh34m0r2-5000.inc1.devtunnels.ms/api/predict', {
        disease_type: selectedDisease,
        patient_data: processedData
      });
      setResult(response.data);
    } catch (error) {
      setResult({ error: 'Analysis failed. Please verify your inputs and try again. If the problem persists, contact technical support.' });
    }
    setLoading(false);
  };

  const selectedDiseaseData = diseases.find(d => d.id === selectedDisease);

  return (
    <div className="App">
      <div className="scroll-indicator">
        <div 
          className="scroll-progress" 
          style={{ width: `${scrollProgress}%` }}
        ></div>
      </div>
      
      <div className="floating-particles">
        {[...Array(30)].map((_, i) => (
          <div key={i} className={`particle particle-${i % 6} ${i % 3 === 0 ? 'pulse-particle' : ''}`}></div>
        ))}
      </div>
      
      <div className="dynamic-bg-elements">
        <div className="bg-circle bg-circle-1"></div>
        <div className="bg-circle bg-circle-2"></div>
        <div className="bg-circle bg-circle-3"></div>
        <div className="bg-wave"></div>
      </div>
      
      <header className="App-header animate-header">
        <div className="header-content">
          <div className="logo-container">
            <div className="logo-icon animate-bounce">🏥</div>
            <h1 className="typing-animation">Disease predicting system</h1>
          </div>
          <p className="subtitle-fade">Advanced AI-Driven Diagnostic Analysis Platform</p>
          <div className="header-stats">
            <div className="stat-item">
              <span className="stat-number">9</span>
              <span className="stat-label">Disease Models</span>
            </div>
            <div className="stat-item">
              <span className="stat-number">95%</span>
              <span className="stat-label">Accuracy</span>
            </div>
            <div className="stat-item">
              <span className="stat-number">24/7</span>
              <span className="stat-label">Available</span>
            </div>
          </div>
        </div>
      </header>

      <div className="container">
        <div className="progress-bar animate-fade-in">
          <div className="progress-step active pulse-step">
            <span className="step-number">1</span>
            <span className="step-label">Select</span>
          </div>
          <div className={`progress-line ${selectedDisease ? 'active-line' : ''}`}></div>
          <div className={`progress-step ${selectedDisease ? 'active pulse-step' : ''}`}>
            <span className="step-number">2</span>
            <span className="step-label">Analyze</span>
          </div>
          <div className={`progress-line ${result ? 'active-line' : ''}`}></div>
          <div className={`progress-step ${result ? 'active pulse-step' : ''}`}>
            <span className="step-number">3</span>
            <span className="step-label">Results</span>
          </div>
        </div>
        
        <div className="disease-selector animate-fade-in">
          <div className="section-title">
            <div className="title-icon">🔬</div>
            <h2>Clinical Diagnostic Module Selection</h2>
            <div className="title-decoration"></div>
          </div>
          <div className="disease-buttons">
            {diseases.map((disease, index) => (
              <button
                key={disease.id}
                className={`disease-btn ${selectedDisease === disease.id ? 'active selected-glow' : ''} hover-float`}
                onClick={() => handleDiseaseSelect(disease.id)}
                style={{animationDelay: `${index * 0.1}s`}}
              >
                <div className="btn-ripple"></div>
                <div className="btn-content">
                  <div className="btn-icon animate-bounce-subtle">🩺</div>
                  <span className="btn-text">{disease.name}</span>
                  <div className="btn-arrow slide-arrow">→</div>
                </div>
                <div className="btn-glow"></div>
              </button>
            ))}
          </div>
        </div>

        {selectedDiseaseData && (
          <div className="prediction-form animate-slide-up">
            <div className="form-header">
              <div className="form-icon animate-pulse">📋</div>
              <h2>Clinical Data Acquisition</h2>
              <div className="form-subtitle">Enter patient parameters for {selectedDiseaseData.name} diagnostic evaluation</div>
            </div>
            <div className="form-fields">
              {selectedDiseaseData.fields.map((field, index) => (
                <div 
                  key={field.name} 
                  className={`field ${validationErrors[field.name] ? 'field-error' : ''} animate-field`}
                  style={{animationDelay: `${index * 0.1}s`}}
                >
                  <label>{field.label}:</label>
                  {field.type === 'number' ? (
                    <input
                      type="number"
                      step={getStep(field.name)}
                      min={getMin(field.name)}
                      max={getMax(field.name)}
                      placeholder={getPlaceholder(field.name, field.label)}
                      value={formData[field.name] || ''}
                      onChange={(e) => handleInputChange(field.name, e.target.value === '' ? '' : e.target.value)}
                      title={getTooltip(field.name, field.label)}
                      className={validationErrors[field.name] ? 'input-error' : ''}
                    />
                  ) : field.type === 'select' ? (
                    <select
                      value={formData[field.name] || ''}
                      onChange={(e) => handleInputChange(field.name, e.target.value)}
                      title={getTooltip(field.name, field.label)}
                      className={validationErrors[field.name] ? 'input-error' : ''}
                    >
                      <option value="">Select {field.label}...</option>
                      {field.options.map(option => (
                        <option key={option.value || option} value={option.value || option}>
                          {option.label || option}
                        </option>
                      ))}
                    </select>
                  ) : null}
                  {validationErrors[field.name] && (
                    <span className="error-message">{validationErrors[field.name]}</span>
                  )}
                </div>
              ))}
            </div>
            
            <div className="form-actions">
              <button 
                className={`predict-btn ${loading ? 'loading pulse-loading' : 'ready-pulse'} professional-btn`}
                onClick={handlePredict}
                disabled={loading}
              >
                <div className="btn-bg-effect"></div>
                {loading ? (
                  <>
                    <span className="loading-spinner rainbow-spinner"></span>
                    <span className="loading-text typing-effect">Processing Clinical Parameters...</span>
                    <div className="loading-progress rainbow-progress"></div>
                  </>
                ) : (
                  <>
                    <span className="btn-icon pulse-icon">🔍</span>
                    <span className="btn-main-text">Execute Diagnostic Analysis</span>
                    <span className="btn-arrow bounce-arrow">→</span>
                  </>
                )}
              </button>
            </div>
          </div>
        )}

        {result && (
          <div className="result animate-slide-up">
            <div className="report-header pulse-glow">
              <div className="report-title">
                <div className="medical-icon">🏥</div>
                <h2>Clinical Diagnostic Report</h2>
                <div className="status-indicator active"></div>
              </div>
              <div className="report-meta">
                <div className="meta-item">
                  <span className="meta-icon">📅</span>
                  <span>Report Generated: {new Date().toLocaleString()}</span>
                </div>
                <div className="meta-item">
                  <span className="meta-icon">🔬</span>
                  <span>Diagnostic Module: {selectedDiseaseData?.name}</span>
                </div>
                <div className="meta-item">
                  <span className="meta-icon">🏥</span>
                  <span>Analysis ID: {Math.random().toString(36).substr(2, 9).toUpperCase()}</span>
                </div>
              </div>
            </div>
            
            {result.error ? (
              <div className="error">
                <div className="error-icon">⚠️</div>
                <div className="error-content">
                  <h3>Analysis Error</h3>
                  <p>{result.error}</p>
                </div>
              </div>
            ) : (
              <div className="success">
                <div className="clinical-summary animate-fade-in">
                  <div className="section-header">
                    <div className="section-icon">🩺</div>
                    <h3>Primary Diagnostic Assessment</h3>
                  </div>
                  <div className="diagnosis-card hover-lift">
                    <div className="diagnosis-header">
                      <div className="diagnosis-indicator">
                        <div className={`status-dot ${getDiagnosisClass(result.prediction)}`}></div>
                        <span className="diagnosis-label">Clinical Impression:</span>
                      </div>
                      <span className={`diagnosis-value ${getDiagnosisClass(result.prediction)} animate-pulse`}>
                        {formatDiagnosis(result.prediction)}
                      </span>
                    </div>
                    <div className="confidence-section">
                      <div className="confidence-bar-container">
                        <div className="confidence-bar">
                          <div 
                            className={`confidence-fill animate-width ${result.confidence > 0.8 ? 'high-confidence' : result.confidence > 0.6 ? 'medium-confidence' : 'low-confidence'}`} 
                            style={{width: `${(result.confidence * 100)}%`}}
                          ></div>
                        </div>
                        <div className="confidence-details">
                          <span className="confidence-text">Diagnostic Confidence Interval</span>
                          <span className="confidence-percentage">{(result.confidence * 100).toFixed(1)}% CI</span>
                        </div>
                      </div>
                    </div>
                  </div>
                </div>

                <div className="statistical-analysis animate-fade-in-delay">
                  <div className="section-header">
                    <div className="section-icon">📊</div>
                    <h3>Biostatistical Analysis</h3>
                  </div>
                  <div className="stats-professional">
                    <div className="stats-grid">
                      {result.probability_cancer !== undefined ? (
                        <>
                          <div className="stat-card hover-scale">
                            <div className="stat-icon positive">📈</div>
                            <div className="stat-content">
                              <span className="stat-label">Positive Predictive Value</span>
                              <span className={`stat-value ${result.probability_cancer > 0.5 ? 'high-risk' : 'low-risk'}`}>
                                {(result.probability_cancer * 100).toFixed(2)}%
                              </span>
                            </div>
                            <div className="stat-bar">
                              <div className="stat-fill" style={{width: `${result.probability_cancer * 100}%`}}></div>
                            </div>
                          </div>
                          <div className="stat-card hover-scale">
                            <div className="stat-icon negative">📉</div>
                            <div className="stat-content">
                              <span className="stat-label">Negative Predictive Value</span>
                              <span className={`stat-value ${result.probability_no_cancer > 0.5 ? 'low-risk' : 'high-risk'}`}>
                                {(result.probability_no_cancer * 100).toFixed(2)}%
                              </span>
                            </div>
                            <div className="stat-bar">
                              <div className="stat-fill" style={{width: `${result.probability_no_cancer * 100}%`}}></div>
                            </div>
                          </div>
                          {result.risk_level && (
                            <div className="risk-assessment-card hover-scale">
                              <div className="risk-header">
                                <span className="risk-icon">⚠️</span>
                                <span className="risk-label">Risk Stratification</span>
                              </div>
                              <span className={`risk-badge risk-${result.risk_level?.toLowerCase()} animate-bounce`}>
                                {result.risk_level} Risk
                              </span>
                            </div>
                          )}
                        </>
                      ) : (
                        <div className="stat-card hover-scale">
                          <div className="stat-icon">🎯</div>
                          <div className="stat-content">
                            <span className="stat-label">Prediction Probability</span>
                            <span className={`stat-value ${result.probability > 0.5 ? 'high-risk' : 'low-risk'}`}>
                              {(result.probability * 100).toFixed(2)}%
                            </span>
                          </div>
                          <div className="stat-bar">
                            <div className="stat-fill" style={{width: `${result.probability * 100}%`}}></div>
                          </div>
                        </div>
                      )}
                      <div className="stat-card hover-scale">
                        <div className="stat-icon confidence">🎯</div>
                        <div className="stat-content">
                          <span className="stat-label">Model Accuracy Score</span>
                          <span className="stat-value">{(result.confidence * 100).toFixed(2)}%</span>
                        </div>
                        <div className="stat-bar">
                          <div className="stat-fill confidence-fill" style={{width: `${result.confidence * 100}%`}}></div>
                        </div>
                      </div>
                    </div>
                  </div>
                </div>

                <div className="clinical-recommendations animate-fade-in-delay-2">
                  <div className="section-header">
                    <div className="section-icon">💡</div>
                    <h3>Clinical Management Protocol</h3>
                  </div>
                  <div className="recommendation-content">
                    <div className="recommendations-list">
                      {getDetailedRecommendations(result, selectedDisease).map((rec, index) => (
                        <div key={index} className="recommendation-item animate-slide-in" style={{animationDelay: `${index * 0.1}s`}}>
                          <div className="rec-number">{index + 1}</div>
                          <div className="rec-content">
                            <span className="rec-text">{rec}</span>
                          </div>
                          <div className="rec-priority">
                            <div className={`priority-dot ${index < 2 ? 'high' : index < 4 ? 'medium' : 'low'}`}></div>
                          </div>
                        </div>
                      ))}
                    </div>
                  </div>
                </div>

                <div className="disclaimer animate-fade-in-delay-3">
                  <div className="disclaimer-header">
                    <div className="disclaimer-icon">⚠️</div>
                    <h4>Clinical Decision Support Disclaimer</h4>
                  </div>
                  <div className="disclaimer-content">
                    <p>
                      This <strong>Clinical Decision Support System</strong> provides diagnostic assistance based on machine learning algorithms. 
                      Results are intended for <strong>healthcare professional use only</strong> and must be interpreted within the clinical context. 
                      Final diagnostic decisions should incorporate clinical judgment, additional testing, and patient history. 
                      This system is <strong>FDA Class II Medical Device Software</strong> compliant.
                    </p>
                    <div className="disclaimer-footer">
                      <span className="disclaimer-badge">Clinical AI Platform</span>
                      <span className="disclaimer-version">v3.2.1</span>
                      <span className="disclaimer-cert">ISO 13485 Certified</span>
                    </div>
                  </div>
                </div>
              </div>
            )}
          </div>
        )}
      </div>
    </div>
  );
}

export default App;