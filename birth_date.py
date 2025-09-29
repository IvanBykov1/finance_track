
import pandas as pd

# Задача 1
def top_5_youngest_it_employees(df):
    it_employees = df[df['department'] == 'IT'].copy()
    it_employees['birth_date'] = pd.to_datetime(it_employees['birth_date'])
    youngest = it_employees.sort_values(by='birth_date', ascending=False).head(5)
    result = youngest[['first_name', 'last_name', 'birth_date', 'salary']]
    return result

# Задача 2
def gender_imbalance_departments(df):
    def determine_gender(name):
        if str(name).lower().endswith(('а', 'я')):
            return 'female'
        else:
            return 'male'
    
    df['gender'] = df['first_name'].apply(determine_gender)
    
    gender_counts = df.groupby(['department', 'gender']).size().unstack(fill_value=0)
    
    gender_counts['total'] = gender_counts.sum(axis=1)
    gender_counts['male_percent'] = gender_counts['male'] / gender_counts['total'] * 100
    gender_counts['female_percent'] = gender_counts['female'] / gender_counts['total'] * 100
    
    gender_counts['diff_percent'] = abs(gender_counts['male_percent'] - gender_counts['female_percent'])
    
    imbalance = gender_counts[gender_counts['diff_percent'] > 50].copy()
    
    return imbalance[['male', 'female', 'total', 'male_percent', 'female_percent', 'diff_percent']]