import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error,r2_score
def predict(d):
    X=pd.get_dummies(d[['Hospital_Distance_km','Weather_Condition','Road_Type','Accident_Severity','City']],drop_first=True,dtype=int)
    y=d.Total_Response_Minutes
    a,b,c,e=train_test_split(X,y,test_size=.2,random_state=42)
    model=LinearRegression().fit(a,c); p=model.predict(b)
    return r2_score(e,p),np.sqrt(mean_squared_error(e,p)),pd.DataFrame({'Actual':e.to_numpy(),'Predicted':p})
