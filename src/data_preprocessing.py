import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, LabelEncoder
from imblearn.over_sampling import SMOTE

def load_and_clean_data(filepath):
    df = pd.read_csv(filepath)
    cols_to_drop = ['EmployeeCount', 'EmployeeNumber', 'Over18', 'StandardHours']
    df = df.drop(columns=[col for col in cols_to_drop if col in df.columns], errors='ignore')
    df = df.drop_duplicates()
    return df

def preprocess_data(df, target_col='Attrition'):
    df = df.copy()
    
    # Clean the column names to remove any accidental whitespaces
    df.columns = df.columns.str.strip()
    
    # FIX: Explicitly convert target variable to 1 and 0 for the entire dataframe first
    if df[target_col].dtype == 'object':
        df[target_col] = df[target_col].str.strip().map({'Yes': 1, 'No': 0})
        
    X = df.drop(columns=[target_col])
    y = df[target_col]
    
    categorical_cols = X.select_dtypes(include=['object']).columns.tolist()
    numeric_cols = X.select_dtypes(exclude=['object']).columns.tolist()
    
    label_encoders = {}
    for col in categorical_cols:
        le = LabelEncoder()
        X[col] = le.fit_transform(X[col].astype(str).str.strip())
        label_encoders[col] = le
        
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    
    scaler = StandardScaler()
    X_train[numeric_cols] = scaler.fit_transform(X_train[numeric_cols])
    X_test[numeric_cols] = scaler.transform(X_test[numeric_cols])
    
    smote = SMOTE(random_state=42)
    X_train_res, y_train_res = smote.fit_resample(X_train, y_train)
    
    return X_train_res, X_test, y_train_res, y_test, scaler, label_encoders, X.columns