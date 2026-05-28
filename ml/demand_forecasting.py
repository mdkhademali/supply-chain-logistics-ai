import pandas as pd
from sklearn.linear_model import LinearRegression
import numpy as np

data = {
    "month": [1,2,3,4,5,6],
    "demand": [100,120,140,160,180,200]
}

df = pd.DataFrame(data)

X = df[["month"]]
y = df["demand"]

model = LinearRegression()
model.fit(X, y)

future_months = np.array([[7],[8],[9]])

predictions = model.predict(future_months)

print("Demand Forecasts:", predictions)