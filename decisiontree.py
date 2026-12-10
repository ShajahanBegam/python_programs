import pandas as pd
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score,mean_squared_error
from sklearn.tree import DecisionTreeClassifier
iris=load_iris()
df_iris=pd.DataFrame(iris.data,columns=iris.feature_names)
df_iris['species']=iris.target
x=df_iris.iloc[:,:-1].values
y=df_iris.iloc[:,-1].values
X_train,X_test,y_train,y_test=train_test_split(x,y,test_size=0.2,random_state=42)
def decision_tree_classification(X_train,X_test,y_train,y_test):
    dt=DecisionTreeClassifier(random_state=42)
    dt.fit(X_train,y_train)
    y_pred=dt.predict(X_test)
    print("Decision Tree Accuracy:",accuracy_score(y_test,y_pred))
decision_tree_classification(X_train,X_test,y_train,y_test)