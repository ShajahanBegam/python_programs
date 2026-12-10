import pandas as pd 
from sklearn.datasets import load_iris 
from sklearn.model_selection import train_test_split 
from sklearn.metrics import accuracy_score 
from sklearn.naive_bayes import GaussianNB 
iris = load_iris () 
df_iris = pd.DataFrame(iris.data, columns=iris.feature_names)
df_iris['species'] = iris.target
x = df_iris.iloc[:, :-1].values 
y = df_iris.iloc[:, -1].values 
x_train, x_test, y_train, y_test = train_test_split (x, y, test_size=0.2, random_state=42)
def naive_bayes_classification (x_train, X_test, y_train, y_test):
  nb = GaussianNB () 
  nb.fit (x_train, y_train) 
  y_pred = nb.predict (x_test)
  print ("Naive Bayes Accuracy:", accuracy_score (y_test, y_pred))
naive_bayes_classification (x_train, x_test, y_train, y_test)