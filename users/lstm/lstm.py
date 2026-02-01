import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns
import math
from sklearn.preprocessing import MinMaxScaler
from sklearn.metrics import mean_squared_error
import tensorflow as tf
from tensorflow.python.keras.models import Sequential
from tensorflow.python.keras.layers import Dense
from tensorflow.python.keras.layers import LSTM
from django.conf import settings
import os

path = os.path.join(settings.MEDIA_ROOT, "tesla.csv")

#
# df = pd.read_csv(
#      r"C:\Users\Makku\Desktop\python\DataPoint\base_paper\MachineLearning\50\FinancialDataPrediction\users\lstm\tesla.csv")

df = pd.read_csv(path, nrows=800)
print(df)

df.dropna()

# Choose the column target
df_close = df['Close']
print(df_close.shape)

# Plot the target dataset
plt.plot(df_close)

scaler = MinMaxScaler(feature_range=(0, 1))
df_close = scaler.fit_transform(np.array(df_close).reshape(-1, 1))

# Draw the cmap dataset
corr = df.iloc[:, :-1].corr(method="pearson")
cmap = sns.diverging_palette(250, 354, 80, 60, center='dark', as_cmap=True)
sns.heatmap(corr, vmax=1, vmin=-.5, cmap=cmap, square=True, linewidths=.2)

# Draw the pairplot using seaborn
sns.pairplot(data=df)

# Print the Close column dataset
print(df_close.shape)

print(df_close)

training_size = int(len(df_close) * 0.75)
test_size = len(df_close) - training_size
train_data, test_data = df_close[0:training_size, :], df_close[training_size:len(df_close), :1]

print('Size of Training : ', training_size, 'and Testing : ', test_size)


def create_dataset(dataset, time_step=1):
    dataX, dataY = [], []
    for i in range(len(dataset) - time_step - 1):
        a = dataset[i:(i + time_step), 0]
        dataX.append(a)
        dataY.append(dataset[i + time_step, 0])
    return np.array(dataX), np.array(dataY)


time_step = 100
x_train, y_train = create_dataset(train_data, time_step)
x_test, y_test = create_dataset(test_data, time_step)

print('shape of X Train : ', x_train.shape)
print('shape of Y Train : ', y_train.shape)

print('shape of X Test : ', x_test.shape)
print('shape of Y Test : ', y_test.shape)

x_train = x_train.reshape(x_train.shape[0], x_train.shape[1], 1)
x_test = x_test.reshape(x_test.shape[0], x_test.shape[1], 1)

model = Sequential()
model.add(LSTM(50, return_sequences=True, input_shape=(100, 1)))
model.add(LSTM(50, return_sequences=True))
model.add(LSTM(50))
model.add(Dense(1))
model.compile(loss='mean_squared_error', optimizer='adam')

print(model.summary())
model.fit(x_train, y_train, validation_data=(x_test, y_test), epochs=100, batch_size=64, verbose=1)

train_predict = model.predict(x_train)
test_predict = model.predict(x_test)

train_predict = scaler.inverse_transform(train_predict)
test_predict = scaler.inverse_transform(test_predict)

mean_squared_error_train = math.sqrt(mean_squared_error(y_train, train_predict))
math.sqrt(mean_squared_error(y_train, train_predict))

mean_squared_error_test = math.sqrt(mean_squared_error(y_test, test_predict))
math.sqrt(mean_squared_error(y_test, test_predict))

# Plotting the LSTM Diagram
# shift train prediction for plotting
look_back = 100
trainPredictPlot = np.empty_like(df_close)
trainPredictPlot[:, :] = np.nan
trainPredictPlot[look_back:len(train_predict) + look_back, :] = train_predict

# Shift test prediction for plotting
testPredictPlot = np.empty_like(df_close)
testPredictPlot[:, :] = np.nan
testPredictPlot[len(train_predict) + (look_back * 2) + 1:len(df_close) - 1, :] = test_predict

# Plot baseline and Predictions
plt.figure(figsize=(10, 8))
plt.plot(scaler.inverse_transform(df_close), label='Complete Data')
plt.plot(trainPredictPlot, label='Train Prediction')
plt.plot(testPredictPlot, label='Predicted Data')
plt.title('Tesla Stock Prediction', fontsize=22)
plt.legend(loc='upper left', fontsize=16)
plt.show()
