import pandas as pd
import numpy as np
import torch
import torch.nn as nn
from sklearn.preprocessing import MinMaxScaler
import pickle
import warnings
warnings.filterwarnings('ignore')

# Parameters
seq_length = 24 # Use past 24 timesteps to predict next
hidden_size = 32
num_layers = 1
learning_rate = 0.005
num_epochs = 10

class PowerLSTM(nn.Module):
    def __init__(self, input_size=1, hidden_size=32, num_layers=1, output_size=1):
        super(PowerLSTM, self).__init__()
        self.hidden_size = hidden_size
        self.num_layers = num_layers
        self.lstm = nn.LSTM(input_size, hidden_size, num_layers, batch_first=True)
        self.fc = nn.Linear(hidden_size, output_size)
    
    def forward(self, x):
        h0 = torch.zeros(self.num_layers, x.size(0), self.hidden_size).requires_grad_()
        c0 = torch.zeros(self.num_layers, x.size(0), self.hidden_size).requires_grad_()
        out, (hn, cn) = self.lstm(x, (h0.detach(), c0.detach()))
        out = self.fc(out[:, -1, :]) 
        return out

def create_sequences(data, seq_length):
    xs = []
    ys = []
    for i in range(len(data)-seq_length-1):
        x = data[i:(i+seq_length)]
        y = data[i+seq_length]
        xs.append(x)
        ys.append(y)
    return np.array(xs), np.array(ys)

def main():
    print("Loading data...")
    # Load just a subset to make training fast for the assignment
    df = pd.read_csv('powerconsumption.csv')
    df = df[['Datetime', 'PowerConsumption_Zone1']].copy()
    
    # We will take the last 5000 rows to speed things up
    df = df.tail(5000).reset_index(drop=True)
    
    data = df['PowerConsumption_Zone1'].values.reshape(-1, 1)
    
    scaler = MinMaxScaler(feature_range=(-1, 1))
    data_normalized = scaler.fit_transform(data)
    
    X, y = create_sequences(data_normalized, seq_length)
    
    X = torch.from_numpy(X).float()
    y = torch.from_numpy(y).float()
    
    # Train-test split (80-20)
    train_size = int(len(X) * 0.8)
    X_train, y_train = X[:train_size], y[:train_size]
    
    model = PowerLSTM(input_size=1, hidden_size=hidden_size, num_layers=num_layers, output_size=1)
    criterion = nn.MSELoss()
    optimizer = torch.optim.Adam(model.parameters(), lr=learning_rate)
    
    print("Training LSTM...")
    for epoch in range(num_epochs):
        model.train()
        optimizer.zero_grad()
        outputs = model(X_train)
        loss = criterion(outputs, y_train)
        loss.backward()
        optimizer.step()
        print(f"Epoch {epoch+1}/{num_epochs}, Loss: {loss.item():.4f}")
    
    # Save the model and scaler
    print("Saving model and scaler...")
    torch.save(model.state_dict(), 'lstm_model.pth')
    with open('scaler.pkl', 'wb') as f:
        pickle.dump(scaler, f)
        
    print("Training complete! Model saved to lstm_model.pth")

if __name__ == "__main__":
    main()
