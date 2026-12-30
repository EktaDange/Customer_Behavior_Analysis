import pandas as pd

df=pd.read_csv("customer_shopping_behavior.csv")


# filling null values
df['Review Rating'] =df.groupby('Category')['Review Rating'].transform(lambda x: x.fillna(x.median()))
print(df.isnull().sum())



#converting the column names into snake_case
df.columns=df.columns.str.lower()
df.columns=df.columns.str.replace(' ','_')
df=df.rename(columns={'purchase_amount_(usd)':'purchase_amount'})



# creating an age_group column for age-based analysis
labels=['Young Adult', 'Adult', 'Middle-aged', 'Senior']
df['age_group']=pd.qcut(df['age'], q=4, labels=labels)

print(df[['age','age_group']].head(10))


#converting 'Frequency_of_Purchases' to numerical columns 'purchase_frequency_days'
frequency_mapping ={
'Fortnightly': 14,
'Weekly': 7,
'Monthly': 30,
'Quarterly': 90,
'Bi-Weekly': 14,
'Annually': 365,
'Every 3 months': 90
}

df['purchase_frequency_days']=df['frequency_of_purchases'].map(frequency_mapping)

# Checking for redundant columns and dropping the redundant ones(promo_code_used)
print(df[['discount_applied', 'promo_code_used']]) 

print((df['discount_applied']==df['promo_code_used']).all())

df=df.drop('promo_code_used', axis=1)

print(df.columns)


# Check for duplicate rows in the csv.
print(df.duplicated().sum())