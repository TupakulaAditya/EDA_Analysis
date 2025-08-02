# Step-1
import pandas as pd
import numpy as np
import matplotlib.pyplot as mlt
import seaborn as sns

# Step-2:
path=r"F:\Python\File Handling\Excel Reading\Visadataset.csv"
f_data = pd.read_csv(path)

# Step-3:
types=f_data.dtypes.to_dict()                         # Coverts dataframe type to Dictionary
cat = [i for i,j in types.items() if j=='object']
num = [i for i,j in types.items() if j!='object']
print(f_data)
cols=['continent','case_status']
print(f_data.loc[:,['continent']])                    # iloc is used to get Row and Column data through Columns Name
Id=cat.index('continent')
Id2=list(f_data.columns).index('continent')
print(f_data.iloc[:,[Id]])                            # iloc is used to get Row and Column data through index values

f_data[['continent']]                                # Retrieves Continent column data as a dataframe - 2D
f_data['continent']                                  # Retrieves Continent column data as a Series - 1D
f_data['continent'].values                           # Retrieves total Continent column data as array
labels=f_data['continent'].unique()                  # Retrieves Unique Continent column data as a array
f_data['continent'].nunique()                        # Retrieves number of Continent column data as a number

con=f_data['continent']=='Asia'                      # Condition for only retieves Asia Secific continents data
print(f_data[con])

arra=[]
for i in labels:                                   
 con2=f_data['continent'] == i
 arra.append(len(f_data[con2]))                       # Gets Count of the row data for each continent as lis
 
print(dict(zip(labels.tolist(),arra)))                # Gets Count of the row data for each continent as cont


# ****************************************** How to create a Data Frame ****************************************************

# Return a Dataframe that containing counts of unique values without using method.
cont_df1=pd.DataFrame(zip(labels,arra),columns=['continent','No of applicants'])  # this will list the based on alphbetical order

cont_df = f_data['continent'].value_counts()          # Return a Series containing counts of unique values.
keys= f_data['continent'].value_counts().keys()       # Return a Index of a Series i.e., Continent names.
value= f_data['continent'].value_counts().values      # Return a values for each index i.e., Uniques continents row Count.

cont_df2=pd.DataFrame(zip(keys,value),columns=['continent','No of applicants'])  # this will list the based on Count order

cont_df2.to_csv('F:\Python\File Handling\Excel Reading\continent_data',index=False)   # Converts DataFrame to CSV fiel


#***************************************  How to Generate Bar Chart *******************************************************
mlt.figure(figsize=(10,5))
mlt.bar(keys,value,color=['green','purple','blue','red','yellow','black'])
mlt.xlabel('Continents')
mlt.ylabel('No of Applicants')
mlt.title('Continent_Bar_chart')
#mlt.savefig('F:\Python\File Handling\Excel Reading\continent_bar_chart.jpg')      # Saves Generated Bar chart image to the path given
mlt.show()

