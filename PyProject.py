import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

df=pd.read_csv('Customer Churn.csv')
df.head()
df.info()
df['TotalCharges'] = df['TotalCharges'].replace(" ","0")
df['TotalCharges'] = df['TotalCharges'].astype('float')
df.isnull().sum()
df.describe()
df.duplicated().sum()

def conv(value):
    if value == 1:
        return "Yes"
    else:
        return "No"
df['SeniorCitizen']=df['SeniorCitizen'].apply(conv)

ax = sns.countplot(x='Churn',data = df)
ax.bar_label(ax.containers[0])
plt.title("Count of customers by churn")
plt.show()

plt.figure(figsize=(3,4))
gb=df.groupby('Churn').agg({'Churn':"count"})
plt.pie(gb['Churn'],labels = gb.index, autopct = "%1.2f%%")
plt.title("Percentage of churned customers",fontsize=10)
plt.show()

plt.figure(figsize=(3,4))
sns.countplot(x="gender",data=df,hue="Churn")
plt.title("Churn By Gender")
plt.show()

plt.figure(figsize=(3,4))
sns.countplot(x="SeniorCitizen",data=df,hue="Churn")
plt.title("Churn By SeniorCitizen")
plt.show()

plt.figure(figsize=(9,4))
sns.histplot(x='tenure',data=df,bins=50)
plt.show()

ax = sns.countplot(x='Contract',data = df)
ax.bar_label(ax.containers[0])
plt.title("Count of customers by Contract")
plt.show()

ax = sns.countplot(x='PaymentMethod',data = df,hue="Churn")
ax.bar_label(ax.containers[0])
ax.bar_label(ax.containers[1])
plt.xticks(rotation=45)
plt.title("Count of customers by PaymentMethod")
plt.show()

















