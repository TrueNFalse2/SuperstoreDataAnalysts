import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder, StandardScaler
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense
from tensorflow.keras.utils import to_categorical

df = pd.read_csv("Cleaned_Superstore.csv")

features = ["Sales", "Profit", "Discount", "Quantity"]
target = "Segment"

le = LabelEncoder()
df[target] = le.fit_transform(df[target])

x = df[features]
y = to_categorical(df[target])

scaler = StandardScaler()
x_scaled = scaler.fit_transform(x)

x_train, x_test, y_train, y_test = train_test_split(x_scaled, y, test_size=0.2, random_state=42)

model = Sequential()
model.add(Dense(16, input_dim=4, activation='relu'))
model.add(Dense(8, activation='relu'))
model.add(Dense(3, activation='softmax'))

model.compile(loss='categorical_crossentropy', optimizer='adam', metrics=['accuracy'])

model.fit(x_train, y_train, epochs=50, batch_size=32, verbose=1)

loss, accuracy = model.evaluate(x_test, y_test)
print(f"Accuracy of Neural Network: {accuracy:.3f}")
