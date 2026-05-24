import pandas as pd

df = pd.read_csv('customer_shopping_behavior.csv')
print(df.head())
print(df.info())
print(df.describe())
df['Review Rating'] = df.groupby('Category')['Review Rating'].transform(lambda x: x.fillna(x.median()))
print(df.isnull().sum)
df.columns = df.columns.str.lower()
df.columns = df.columns.str.replace(' ','_')
print(df.columns)
df = df.rename(columns={'purchase_amount_(usd)':'purchase_amount'})
#######################################################################################
# create a column age_group
labels = ['Young Adult','Adult','Middle-aged','Senior']
df['age_group'] = pd.qcut(df['age'],q=4,labels = labels)

print(df[['age', 'age_group']].head(10))
#######################################################################################
# create column purchase_frequency_days
frequency_mapping = {
    'Fortnightly':14,
    'Weekly':7,
    'Monthly':30,
    'Quarterly':90,
    'Bi-Weekly':14,
    'Annually':356,
    'Every 3 Months':90
}
df['purchase_frequency_days'] = df['frequency_of_purchases'].map(frequency_mapping)
print(df[['purchase_frequency_days','frequency_of_purchases']].head(10))
#######################################################################################
# Delete promo_code _used cause it have the same data of discount_applied
print(df[['discount_applied','promo_code_used']].head(10))
print((df['discount_applied'] == df['promo_code_used']).all())
df = df.drop('promo_code_used',axis=1)
print(df.columns)
#######################################################################################


from sqlalchemy import create_engine
from urllib.parse import quote_plus

server = "MOHAMED"   # زي: DESKTOP-XXXX\SQLEXPRESS
database = "customer_behavior"

# 3️⃣ الاتصال
engine = create_engine(
    f"mssql+pyodbc://@{server}/{database}?driver=ODBC+Driver+17+for+SQL+Server"
)
driver = quote_plus("ODBC Driver 17 for SQL Server")

# 4️⃣ رفع الجدول
df.to_sql(
    name="customer_behavior",  # اسم الجدول في SSMS
    con=engine,
    if_exists="replace",       # يمسح القديم ويحط الجديد
    index=False
)

print("✅ Uploaded successfully")
