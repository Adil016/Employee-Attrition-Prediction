import pandas as pd
import numpy as np

def engineering_features(df):
    df = df.copy()
    df['YearsSinceLastPromotion_Ratio'] = df['YearsSinceLastPromotion'] / (df['YearsAtCompany'] + 1)
    df['Income_per_TotalWorkingYear'] = df['MonthlyIncome'] / (df['TotalWorkingYears'] + 1)
    
    df['Overtime_Num'] = df['OverTime'].map({'Yes': 1, 'No': 0}) if 'OverTime' in df.columns else 0
    df['Stress_Index'] = df['Overtime_Num'] * (5 - df['WorkLifeBalance'])
    
    df['Tenure_Group'] = pd.cut(df['YearsAtCompany'], 
                                bins=[-1, 2, 5, 10, 40], 
                                labels=['0-2 Years', '3-5 Years', '6-10 Years', '10+ Years'])
    return df
