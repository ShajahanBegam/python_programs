import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
from sklearn.datasets import load_iris
iris=load_iris()
df_iris=pd.DataFrame(iris.data,columns=iris.feature_names)
df_iris['species']=iris.target
def correlation_heatmap(df):
    plt.figure(figsize=(10,8))
    corr_matrix=df.corr()
    sns.heatmap(corr_matrix,annot=True,cmap='coolwarm',linewidths=0.5)
    plt.title('Correlation Heatmap')
    plt.savefig('heatmap.png') 
    plt.show()
correlation_heatmap(df_iris)