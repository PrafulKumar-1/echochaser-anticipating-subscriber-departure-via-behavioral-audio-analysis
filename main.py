import pandas as pd
import numpy as np
import librosa
import librosa.display
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report
import seaborn as sns

# Synthetic Data Generation (replace with actual audio feature extraction later)
def generate_synthetic_audio_features(n_samples=100):
    np.random.seed(42)
    customer_ids = range(n_samples)
    time_periods = range(1, 13)  # 12 months
    data = []
    for customer_id in customer_ids:
        for time_period in time_periods:
            # Simulate features that might indicate churn
            avg_loudness = np.random.normal(loc=-20 + (time_period/12)*5 if customer_id % 5 != 0 else -20, scale=5) # Loudness decreases slightly before churn
            spectral_centroid_mean = np.random.normal(loc=1500 - (time_period/12)*100 if customer_id % 5 != 0 else 1500, scale=200) # Spectral centroid decreases
            zero_crossing_rate_mean = np.random.normal(loc=0.05 - (time_period/12)*0.01 if customer_id % 5 != 0 else 0.05, scale=0.01) # Zero crossing rate decreases
            tempo = np.random.normal(loc=120, scale=10)

            # Churn label: every 5th customer churns
            churn = 1 if customer_id % 5 == 0 and time_period > 6 else 0

            data.append([customer_id, time_period, avg_loudness, spectral_centroid_mean, zero_crossing_rate_mean, tempo, churn])

    df = pd.DataFrame(data, columns=['customer_id', 'time_period', 'avg_loudness', 'spectral_centroid_mean', 'zero_crossing_rate_mean', 'tempo', 'churn'])
    return df

# Create synthetic dataset
df = generate_synthetic_audio_features()

# Feature Engineering (example: calculate change over time)
def feature_engineering(df):
    df['loudness_change'] = df.groupby('customer_id')['avg_loudness'].diff()
    df['spectral_centroid_change'] = df.groupby('customer_id')['spectral_centroid_mean'].diff()
    df['zero_crossing_rate_change'] = df.groupby('customer_id')['zero_crossing_rate_mean'].diff()
    df = df.fillna(0) # Handle NaN values from diff()
    return df

df = feature_engineering(df)

# Prepare data for modeling
X = df[['avg_loudness', 'spectral_centroid_mean', 'zero_crossing_rate_mean', 'tempo', 'loudness_change', 'spectral_centroid_change', 'zero_crossing_rate_change']]
y = df['churn']

# Split data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Scale the features
scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

# Train a Logistic Regression model
model = LogisticRegression(random_state=42)
model.fit(X_train, y_train)

# Make predictions
y_pred = model.predict(X_test)

# Evaluate the model
accuracy = accuracy_score(y_test, y_pred)
print(f"Accuracy: {accuracy}")

conf_matrix = confusion_matrix(y_test, y_pred)
print(f"Confusion Matrix:\n{conf_matrix}")

class_report = classification_report(y_test, y_pred)
print(f"Classification Report:\n{class_report}")

# Example of how to potentially use librosa (not fully integrated due to synthetic data)
# In a real application, you would load audio files and extract features using librosa
# Example:
# audio_file = 'path/to/your/audio.wav'
# y, sr = librosa.load(audio_file)
# mfccs = librosa.feature.mfcc(y=y, sr=sr, n_mfcc=10)
# print(f"Shape of MFCCs: {mfccs.shape}")

# Example plotting (requires real audio data for meaningful plots)
# plt.figure(figsize=(10, 4))
# librosa.display.specshow(mfccs, sr=sr, x_axis='time')
# plt.colorbar()
# plt.title('MFCC')
# plt.tight_layout()
# plt.show()