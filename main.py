import pandas as pd
import numpy as np

data={
"branch":["Riyadh","riyadh","Jeddah","Jeddah","Dammam","Khobar","Khobar","Makkah"],
"day":["Sunday","Monday","Sunday","Sunday","Tuesday","Monday","Tuesday","Wednesday"],
"orders":["150","160","120","120","9999","-20",None,"90"],
"revenue":["1800","1920","1440","1440","2160","900","1100",None],
"rating":[4.6,4.5,4.1,4.1,4.7,3.9,None,6.5]
}

df=pd.DataFrame(data)

report=open("sales_cleaning_report.txt","w")

report.write("BEFORE CLEANING\n\n")
report.write(str(df.head()))
report.write("\n\n")

report.write("Missing Values\n")
report.write(str(df.isna().sum()))
report.write("\n\n")

report.write("Data Types\n")
report.write(str(df.dtypes))
report.write("\n\n")

report.write("Duplicate Rows\n")
report.write(str(df.duplicated().sum()))
report.write("\n\n")

df["orders"]=pd.to_numeric(df["orders"],errors="coerce")
df["revenue"]=pd.to_numeric(df["revenue"],errors="coerce")

report.write("Converted orders and revenue to numbers\n\n")

df["branch"]=df["branch"].str.title()

report.write("Cleaned branch names\n\n")

df.loc[df["orders"]<0,"orders"]=np.nan
df.loc[df["rating"]>5,"rating"]=np.nan

report.write("Removed invalid values\n\n")

df=df.drop_duplicates()

report.write("Removed duplicate rows\n\n")

outliers=df[df["orders"]>500]

report.write("Outliers\n")
report.write(str(outliers))
report.write("\n\n")

report.write("AFTER CLEANING\n\n")
report.write(str(df.head(5)))

report.close()

print("sales_cleaning_report.txt created")