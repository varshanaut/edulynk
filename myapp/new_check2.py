import pandas as pd
import numpy as np
import joblib

from sklearn.preprocessing import LabelEncoder, MinMaxScaler
from sklearn.model_selection import train_test_split

from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense, Dropout

# =========================
# LOAD DATA
# =========================
df = pd.read_csv(
    r"C:\Users\LENOVO\PycharmProjects\Edulynk\myapp\edulynk_student_marks.csv"
)

# =========================
# ENCODE CATEGORICAL DATA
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

# =========================
# TARGET VARIABLE
# =========================
df["performance_score"] = df[
    ["python", "ai", "dbms", "java", "ds", "cn"]
].astype(float).mean(axis=1)

def label_perf(x):
    if x >= 75:
        return 2
    elif x >= 60:
        return 1
    else:
        return 0

df["performance"] = df["performance_score"].apply(label_perf)

# =========================
# FEATURES
# =========================
X = df.drop(["performance", "performance_score"], axis=1)
y = df["performance"]

scaler = MinMaxScaler()
X_scaled = scaler.fit_transform(X)

# SAVE SCALER
joblib.dump(scaler, "scaler.pkl")

# =========================
# MODEL
# =========================
model = Sequential([
    Dense(64, activation="relu", input_shape=(X_scaled.shape[1],)),
    Dropout(0.3),
    Dense(32, activation="relu"),
    Dense(3, activation="softmax")
])

model.compile(
    loss="sparse_categorical_crossentropy",
    optimizer="adam",
    metrics=["accuracy"]
)

model.fit(X_scaled, y, epochs=50, batch_size=8)

# SAVE MODEL
model.save("student_performance_model.h5")
