import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
from sklearn.datasets import load_iris
iris=load_iris()
df_iris=pd.DataFrame(iris.data,columns=iris.feature_names)
df_iris['species']=iris.target
def univariate_analysis(df,column):
 plt.figure(figsize=(10,5))
 plt.subplot(1,2,1)
 plt.hist(df[column],bins=10,color='skyblue',edgecolor='black')
 plt.title(f'Histogram of {column}')
 plt.subplot(1,2,2)
 sns.boxplot(df[column])
 plt.title(f'Box plot of{column}')
 plt.tight_layout()
 plt.savefig('univariate_analysis.png')
 plt.show()
univariate_analysis(df_iris,'sepal length (cm)')