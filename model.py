import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
import pickle
# Load dataset
data = pd.read_csv("Dataset1.csv")

# Show first 5 rows
print(data.head())
def calculate_risk(row):
    risk = 0

    if row['Temperature'] > 30:
        risk += 1
    if row['Turbidity'] > 5:
        risk += 1
    if row['pH'] < 6.5 or row['pH'] > 8.5:
        risk += 1
    if row['Rainfall'] > 200:
        risk += 1

    if risk >= 3:
        return 2   # High Risk
    elif risk == 2:
        return 1   # Medium Risk
    else:
        return 0   # Low Risk

data['Risk'] = data.apply(calculate_risk, axis=1)

print(data[['Temperature','Rainfall','Turbidity','pH','Risk']].head())
X = data[['Temperature', 'Rainfall', 'Turbidity', 'pH']]
y = data['Risk']
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)
model = RandomForestClassifier()
model.fit(X_train, y_train)
# Virtual real-time input (user input)
temp = float(input("Enter water temperature: "))
rain = float(input("Enter rainfall: "))
turb = float(input("Enter turbidity: "))
ph = float(input("Enter pH: "))

prediction = model.predict([[temp, rain, turb, ph]])

risk_map = {0: "Low Risk", 1: "Medium Risk", 2: "High Risk"}

print("Predicted Disease Risk:", risk_map[prediction[0]])
print("\nHistoric average values:")
print(X.mean())

print("\nYour input values:")
print([temp, rain, turb, ph])
with open("water_disease_model.pkl", "wb") as f:
    pickle.dump(model, f)

print("Model saved successfully")