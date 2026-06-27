
import pandas as pd
data=pd.read_csv(r"C:\Users\HP\OneDrive\Desktop\iitg_data.csv")


#DATA CLEANING
data.info()
data.drop_duplicates(inplace=True)

data["Review Rating"]=data["Review Rating"].fillna(data["Review Rating"].median())
'''
print(data["Category"].unique())

#CATEGORICAL FEATURES
print(data["Frequency of Purchases"].unique())
'''

data["Frequency of Purchases"]=data["Frequency of Purchases"].map({'Annually':1,'Quarterly':2,'Every 3 Months':2,'Monthly':3,'Fortnightly':4,'Bi-Weekly':5,'Weekly':6})
data["Promo Code Used"]=data["Promo Code Used"].map({'Yes':1,'No':0})
data["Discount Applied"]=data["Discount Applied"].map({'Yes':1,'No':0})
data["Gender"]=data["Gender"].map({'Male':1,'Female':0})
data["Subscription Status"]=data["Subscription Status"].map({'Yes':1,'No':0})

#Normalisation
data["Freq_norm"]=(data["Frequency of Purchases"]-data["Frequency of Purchases"].min())/(data["Frequency of Purchases"].max()-data["Frequency of Purchases"].min())
data["PrevPurchase_norm"]=(data["Previous Purchases"]-data["Previous Purchases"].min())/(data["Previous Purchases"].max()-data["Previous Purchases"].min())
data["PurchaseAmt_norm"]=(data["Purchase Amount (USD)"]-data["Purchase Amount (USD)"].min())/(data["Purchase Amount (USD)"].max()-data["Purchase Amount (USD)"].min())

#ENGINEERING FEATURES

data["Loyalty_Score"]=(0.4*data["Freq_norm"]+0.3*data["PrevPurchase_norm"]+0.3*data["PurchaseAmt_norm"])
data["Satisfaction_flag"]=(data["Review Rating"]>=4).astype(int)
data["Promotional_Reliance"]=(data["Discount Applied"]+data["Promo Code Used"]).map({0:"Low",1:"Moderate",2:"High"})
data["Value"]=(data["PrevPurchase_norm"]+data["PurchaseAmt_norm"])
data["Engagement_Score_Raw"]=(data["Satisfaction_flag"]+data["Freq_norm"]+data["PrevPurchase_norm"])
data["Engagement_Score"]=pd.qcut(data["Engagement_Score_Raw"],q=3,labels=["Low","Moderate","High"])



data.to_csv("iitg_data_clean.csv",index=False)