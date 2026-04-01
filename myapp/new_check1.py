import pandas as pd
import numpy as np

from sklearn.preprocessing import LabelEncoder, MinMaxScaler
from sklearn.model_selection import train_test_split

from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense, Dropout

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
    # Low = 0, Medium = 1, High = 2

# =========================
# 3. CREATE TARGET VARIABLE
# =========================
# Average of technical subjects
df["performance_score"] = df[
    ["python", "ai", "dbms", "java", "ds", "cn"]
].mean(axis=1)

# Multi-class labeling
def label_perf(x):
    if x >= 75:
        return 2   # Excellent
    elif x >= 60:
        return 1   # Average
    else:
        return 0   # Weak

df["performance"] = df["performance_score"].apply(label_perf)

# =========================
# 4. FEATURE – TARGET SPLIT
# =========================
X = df.drop(["performance", "performance_score"], axis=1)
y = df["performance"]

# =========================
# 5. NORMALIZE FEATURES
# =========================
scaler = MinMaxScaler()
X_scaled = scaler.fit_transform(X)

# =========================
# 6. TRAIN–TEST SPLIT
# =========================
X_train, X_test, y_train, y_test = train_test_split(
    X_scaled, y, test_size=0.2, random_state=42
)

# =========================
# 7. BUILD ANN MODEL (CORRECT FOR TABULAR DATA)
# =========================
model = Sequential()

model.add(Dense(64, activation="relu", input_shape=(X_scaled.shape[1],)))
model.add(Dropout(0.3))

model.add(Dense(32, activation="relu"))
model.add(Dropout(0.2))

model.add(Dense(3, activation="softmax"))  # 3 classes

model.compile(
    loss="sparse_categorical_crossentropy",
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
print(f"\nModel Accuracy: {accuracy * 100:.2f}%")

# =========================
# 10. PREDICT SAMPLE OUTPUT


X_test=[]
# =========================
predictions = model.predict([X_test])
predicted_classes = np.argmax(predictions, axis=1)

print("\nSample Predictions (0=Weak, 1=Average, 2=Excellent):")
print(predicted_classes[:10])
