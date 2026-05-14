from flask import Flask, request, jsonify, render_template_string
import torch
import torch.nn as nn
import numpy as np
import pickle

app = Flask(__name__)

# Parameters (must match training)
seq_length = 24
hidden_size = 32
num_layers = 1

# Define Model Class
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

# Load model and scaler
model = PowerLSTM(input_size=1, hidden_size=hidden_size, num_layers=num_layers, output_size=1)
try:
    model.load_state_dict(torch.load('lstm_model.pth'))
    model.eval()
    with open('scaler.pkl', 'rb') as f:
        scaler = pickle.load(f)
    print("Model and scaler loaded successfully.")
except Exception as e:
    print("Warning: Model or scaler not found. Please run train_lstm.py first.")

HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>LSTM Power Consumption Forecaster</title>
    <style>
        body { font-family: Arial, sans-serif; max-width: 800px; margin: 0 auto; padding: 20px; text-align: center; }
        .result { margin-top: 20px; font-size: 24px; font-weight: bold; color: #2c3e50; }
        .input-group { margin-top: 20px; }
        button { padding: 10px 20px; font-size: 16px; background-color: #3498db; color: white; border: none; border-radius: 5px; cursor: pointer; }
        button:hover { background-color: #2980b9; }
    </style>
</head>
<body>
    <h1>LSTM Power Consumption Forecaster</h1>
    <p>This deep learning model uses the last 24 timesteps of Zone 1 power consumption to predict the next timestep.</p>
    
    <div class="input-group">
        <form method="POST" action="/predict">
            <p>Enter 24 comma-separated values (e.g. recent readings):</p>
            <textarea name="history" rows="4" cols="60" required>27663.7, 26715.9, 26205.5, 25622.2, 25130.1, 24540.7, 24121.5, 23811.6, 23398.4, 23021.7, 21745.8, 21253.6, 20937.7, 21435.9, 21994.9, 21757.9, 21502.7, 21393.4, 21302.2, 21356.9, 21022.7, 21010.6, 20870.8, 20889.1</textarea>
            <br><br>
            <button type="submit">Predict Next Timestep</button>
        </form>
    </div>
    
    {% if prediction %}
    <div class="result">
        Predicted Power Consumption: {{ prediction }}
    </div>
    {% endif %}
    {% if error %}
    <div class="result" style="color: red;">
        Error: {{ error }}
    </div>
    {% endif %}
</body>
</html>
"""

@app.route('/', methods=['GET'])
def home():
    return render_template_string(HTML_TEMPLATE)

@app.route('/predict', methods=['POST'])
def predict():
    try:
        # Get input from form
        history_str = request.form.get('history')
        # Parse comma-separated values
        values = [float(x.strip()) for x in history_str.split(',')]
        
        if len(values) != seq_length:
            return render_template_string(HTML_TEMPLATE, error=f"Expected exactly {seq_length} values, got {len(values)}.")
            
        # Prepare data for model
        input_data = np.array(values).reshape(-1, 1)
        input_normalized = scaler.transform(input_data)
        
        # Shape: (batch_size, sequence_length, input_size) -> (1, 24, 1)
        x_tensor = torch.from_numpy(input_normalized).float().unsqueeze(0)
        
        # Make prediction
        with torch.no_grad():
            output_normalized = model(x_tensor).numpy()
            
        # Inverse transform
        prediction = scaler.inverse_transform(output_normalized)[0][0]
        
        return render_template_string(HTML_TEMPLATE, prediction=f"{prediction:.2f}")
        
    except Exception as e:
        return render_template_string(HTML_TEMPLATE, error=str(e))

if __name__ == '__main__':
    # Run the app
    app.run(debug=True, port=5000)
