import os
import joblib
import pandas as pd
from src.data_preprocessing import load_and_clean_data, preprocess_data
from src.model_training import train_and_evaluate_models

def main():
    print("🚀 Initiating Employee Attrition Pipeline...")
    os.makedirs('models', exist_ok=True)
    
    data_path = 'data/watson_healthcare_modified.csv'
    if not os.path.exists(data_path):
        print(f"❌ Target data at {data_path} missing. Please load a valid CSV.")
        return
        
    df = load_and_clean_data(data_path)
    X_train, X_test, y_train, y_test, scaler, encoders, feature_names = preprocess_data(df)
    
    models, summary_df = train_and_evaluate_models(X_train, X_test, y_train, y_test)
    print("\n📊 Model Performance Profiles:")
    print(summary_df.to_string())
    
    best_model_name = summary_df['ROC-AUC'].idxmax()
    best_model = models[best_model_name]
    print(f"\n🏆 Champion Model Identified: {best_model_name}. Exporting structural objects...")
    
    payload = {
        'model': best_model,
        'scaler': scaler,
        'encoders': encoders,
        'feature_names': list(feature_names)
    }
    joblib.dump(payload, 'models/final_attrition_model.pkl')
    print("✅ System Core Serialization Completed.")

if __name__ == '__main__':
    main()
