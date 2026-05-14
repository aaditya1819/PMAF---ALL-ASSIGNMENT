import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from statsmodels.tsa.statespace.sarimax import SARIMAX
from prophet import Prophet
import warnings
warnings.filterwarnings('ignore')

def main():
    # 1. Load the dataset
    print("Loading data...")
    df = pd.read_csv('AirPassengers.csv')
    df['Month'] = pd.to_datetime(df['Month'])
    df.set_index('Month', inplace=True)

    # Plot the original dataset
    plt.figure(figsize=(10,5))
    plt.plot(df.index, df['#Passengers'])
    plt.title('Airline Passengers Over Time')
    plt.xlabel('Date')
    plt.ylabel('Number of Passengers')
    plt.grid(True)
    plt.savefig('original_data.png')
    plt.close()

    # 2. Train-Test Split (approx 80% train, 20% test)
    # The dataset has 144 rows. Let's use 115 for train, 29 for test
    train_size = int(len(df) * 0.8)
    train, test = df.iloc[:train_size], df.iloc[train_size:]
    print(f"Train data: {len(train)} rows. Test data: {len(test)} rows.")

    # 3. SARIMA Model
    print("\nFitting SARIMA Model...")
    # Using typical SARIMA parameters for monthly Airline data: (1, 1, 1) x (1, 1, 1, 12)
    sarima_model = SARIMAX(train['#Passengers'], 
                           order=(1, 1, 1), 
                           seasonal_order=(1, 1, 1, 12))
    sarima_fit = sarima_model.fit(disp=False)
    
    # SARIMA Predictions
    sarima_pred = sarima_fit.predict(start=len(train), end=len(train)+len(test)-1, dynamic=False)

    # Plot SARIMA results
    plt.figure(figsize=(10,5))
    plt.plot(train.index, train['#Passengers'], label='Train')
    plt.plot(test.index, test['#Passengers'], label='Actual Test Data')
    plt.plot(test.index, sarima_pred, label='SARIMA Predictions', color='red')
    plt.title('SARIMA Forecasting')
    plt.xlabel('Date')
    plt.ylabel('Number of Passengers')
    plt.legend()
    plt.grid(True)
    plt.savefig('sarima_forecast.png')
    plt.close()

    # Calculate RMSE for SARIMA
    sarima_rmse = np.sqrt(np.mean((test['#Passengers'].values - sarima_pred.values)**2))
    print(f"SARIMA RMSE: {sarima_rmse:.2f}")

    # 4. Prophet Model
    print("\nFitting Prophet Model...")
    # Prophet requires specific column names: 'ds' for dates, 'y' for values
    prophet_df = df.reset_index()
    prophet_df.columns = ['ds', 'y']

    prophet_train = prophet_df.iloc[:train_size]
    prophet_test = prophet_df.iloc[train_size:]

    # Multiplicative seasonality usually works better for airline passenger data
    prophet_model = Prophet(seasonality_mode='multiplicative')
    prophet_model.fit(prophet_train)

    # Make Prophet Predictions
    # Create future dates covering the test period
    future = prophet_model.make_future_dataframe(periods=len(test), freq='MS')
    forecast = prophet_model.predict(future)
    prophet_pred = forecast['yhat'].iloc[-len(test):].values

    # Plot Prophet Components and Default Forecast
    fig = prophet_model.plot(forecast)
    plt.title('Prophet Forecast Components')
    plt.savefig('prophet_components_forecast.png')
    plt.close()

    # Plot Prophet results against actual Test set
    plt.figure(figsize=(10,5))
    plt.plot(train.index, train['#Passengers'], label='Train')
    plt.plot(test.index, test['#Passengers'], label='Actual Test Data')
    plt.plot(test.index, prophet_pred, label='Prophet Predictions', color='orange')
    plt.title('Prophet Forecasting')
    plt.xlabel('Date')
    plt.ylabel('Number of Passengers')
    plt.legend()
    plt.grid(True)
    plt.savefig('prophet_forecast.png')
    plt.close()

    # Calculate RMSE for Prophet
    prophet_rmse = np.sqrt(np.mean((test['#Passengers'].values - prophet_pred)**2))
    print(f"Prophet RMSE: {prophet_rmse:.2f}")

    print("\nAll tasks completed! Plots saved as PNG files.")

if __name__ == "__main__":
    main()
