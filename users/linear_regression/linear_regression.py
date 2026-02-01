import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn import metrics

from django.conf import settings

import os

path = os.path.join(settings.MEDIA_ROOT, "TSLA.csv")

df = pd.read_csv(path)

print(df.head())

print(df.info())
print(df.describe())

x = df[['High', 'Low', 'Open', 'Volume']].values
y = df['Close'].values

# Linear Regression
x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.2, random_state=1)
regressor = LinearRegression()
regressor.fit(x_train, y_train)

print(regressor.coef_)
print(regressor.intercept_)

predicted = regressor.predict(x_test)
print(predicted)

df2 = pd.DataFrame({'Actual': y_test.flatten(), 'Predicted' : predicted.flatten()})

print(df2.head(25))

import math
MEAN_ABSOLUTE_ERROR = metrics.mean_absolute_error(y_test,predicted)
MEAN_SQUARED_ERROR = metrics.mean_squared_error(y_test,predicted)
ROOT_MEAN_SQUARED_ERROR = math.sqrt(metrics.mean_squared_error(y_test,predicted))

print('Mean Absolute Error:', metrics.mean_absolute_error(y_test,predicted))
print('Mean Squared Error:', metrics.mean_squared_error(y_test,predicted))
print('Root Mean Squared Error:', math.sqrt(metrics.mean_squared_error(y_test,predicted)))



graph = df2.head(20)
graph.plot(kind='bar')

