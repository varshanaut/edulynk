import pandas as pd
import numpy as np

from sklearn.preprocessing import LabelEncoder, MinMaxScaler
from sklearn.model_selection import train_test_split

from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, Dense, Dropout

# =========================
# 1. LOAD DATA
# =========================
file_path = r"C:\Users\LENOVO\PycharmProjects\Edulynk\myapp\edulynk_student_marks.csv"
df = pd.read_csv(file_path)

# =========================
# 2. ENCODE CATEGORICAL DATA
# =========================
categorical_cols = [
    "logicalreasoning",
    "problemsolving",
    "creativity",
    "communicationskills",
    "technicalinterest",
    "managementinterest",
    "researchinterest"
]

encoder = LabelEncoder()
for col in categorical_cols:
    df[col] = encoder.fit_transform(df[col])
    # High=2, Medium=1, Low=0 (implicitly)

# =========================
# 3. CREATE TARGET VARIABLE
# =========================
# Overall performance based on average of technical marks
df["performance_score"] = df[
    ["python", "ai", "dbms", "java", "ds", "cn"]
].mean(axis=1)

# Binary classification
df["performance"] = df["performance_score"].apply(
    lambda x: 1 if x >= 60 else 0
)

# =========================
# 4. FEATURE–TARGET SPLIT
# =========================
X = df.drop(["performance", "performance_score"], axis=1)
y = df["performance"]

# =========================
# 5. NORMALIZE DATA
# =========================
scaler = MinMaxScaler()
X_scaled = scaler.fit_transform(X)

# =========================
# 6. RESHAPE FOR LSTM
# =========================
# LSTM expects 3D data
X_lstm = X_scaled.reshape(X_scaled.shape[0], 1, X_scaled.shape[1])

X_train, X_test, y_train, y_test = train_test_split(
    X_lstm, y, test_size=0.2, random_state=42
)

# =========================
# 7. BUILD LSTM MODEL
# =========================
model = Sequential()

model.add(LSTM(64, return_sequences=True, input_shape=(1, X_scaled.shape[1])))
model.add(Dropout(0.3))

model.add(LSTM(32))
model.add(Dropout(0.2))

model.add(Dense(1, activation="sigmoid"))

model.compile(
    loss="binary_crossentropy",
    optimizer="adam",
    metrics=["accuracy"]
)

# =========================
# 8. TRAIN MODEL
# =========================
history = model.fit(
    X_train,
    y_train,
    epochs=50,
    batch_size=8,
    validation_data=(X_test, y_test)
)

# =========================
# 9. EVALUATE MODEL
# =========================
loss, accuracy = model.evaluate(X_test, y_test)
print(f"Model Accuracy: {accuracy * 100:.2f}%")

# =========================
# 10. PREDICT SAMPLE
# =========================
predictions = model.predict(X_test)
predicted_classes = (predictions > 0.5).astype(int)

print("Sample Predictions:", predicted_classes[:10])
