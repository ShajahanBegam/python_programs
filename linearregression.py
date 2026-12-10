import pandas as pd 
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split 
from sklearn.metrics import accuracy_score,mean_squared_error
from sklearn.linear_model import LinearRegression, Ridge, Lasso 
iris = load_iris() 
df_iris = pd.DataFrame(iris.data,columns=iris.feature_names) 
df_iris['species'] = iris.target 
x= df_iris.drop (columns=['sepal length (cm)']).values 
y_reg = df_iris['sepal length (cm)'].values 
x_train, x_test, y_train, y_test = train_test_split (x, y_reg, test_size=0.2, random_state=42)
def linear_regression_models (x_train, x_test, y_train, y_test): 
    models={ 'Linear Regression': LinearRegression(), 
            'Lasso (Ll) Regression': Lasso(alpha=1.0), 
            'Ridge (L2) Regression': Ridge(alpha=1.0) } 
    for name, model in models.items ():
        model.fit (x_train, y_train) 
        y_pred = model.predict (x_test) 
        mse= mean_squared_error (y_test, y_pred) 
        print (f" {name}Mean Squared Error: {mse}")
linear_regression_models (x_train, x_test, y_train, y_test)