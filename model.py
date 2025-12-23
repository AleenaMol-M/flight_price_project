import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import root_mean_squared_error, r2_score
import numpy as np
import pickle
import re

# Load datasets

business = pd.read_csv("business.csv")
economy = pd.read_csv("economy.csv")

# Add class column
business["class"] = "Business"
economy["class"] = "Economy"

# Combine datasets
df = pd.concat([business, economy], ignore_index=True)

# Clean price

df["price"] = df["price"].str.replace(",", "").astype(int)
df.drop(columns=["num_code", "ch_code"], inplace=True, errors="ignore")


# Convert date

df["date"] = pd.to_datetime(df["date"], dayfirst=True)
df["day"] = df["date"].dt.day
df["month"] = df["date"].dt.month
df["year"] = df["date"].dt.year
df.drop(columns=["date"], inplace=True)


# Convert times to minutes

def time_to_minutes(t):
    parts = t.split(":")     # Split time into ["2", "30"]
    hours = int(parts[0])    # Convert "2" to 2
    minutes = int(parts[1])  # Convert "30" to 30
    total = hours * 60 + minutes  # Convert and add
    return total


df["dep_time"] = df["dep_time"].apply(time_to_minutes)
df["arr_time"] = df["arr_time"].apply(time_to_minutes)


# Convert duration to minutes

def convert_time_taken(x):
    h = re.findall(r'(\d+)h', x)
    m = re.findall(r'(\d+)m', x)
    return (int(h[0]) if h else 0) * 60 + (int(m[0]) if m else 0)

df["time_taken"] = df["time_taken"].apply(convert_time_taken)

# Stop cleanup

df["stop"] = df["stop"].astype(str).str.lower().str.replace("-", " ").str.strip()
df["stop"] = df["stop"].replace({
    "non stop": 0, "nonstop": 0, "0 stop": 0, "0 stops": 0, "direct": 0,
    "1 stop": 1, "1 stops": 1,
    "2 stop": 2, "2 stops": 2,
    "3 stop": 3, "3 stops": 3,
})
df["stop"] = pd.to_numeric(df["stop"], errors="coerce").fillna(0).astype(int)


# Hour features

df["dep_hour"] = df["dep_time"] // 60
df["arr_hour"] = df["arr_time"] // 60


# Label encoding

label_encoders = {}
categorical_cols = ["airline", "from", "to", "class"]
for col in categorical_cols:
    le = LabelEncoder()
    df[col] = le.fit_transform(df[col])
    label_encoders[col] = le




expected_columns = [
    "airline", "class", "dep_time", "from", "time_taken",
    "stop", "arr_time", "to", "day", "month", "year",
    "dep_hour", "arr_hour"
]


X = df[expected_columns]
y = df["price"]


# Traintest split

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)


# Random Forest Regressor
model = RandomForestRegressor(
    n_estimators=150,
    max_depth=8,
    random_state=42
)

model.fit(X_train, y_train)

# Evaluation

y_pred = model.predict(X_test)
rmse = (root_mean_squared_error(y_test, y_pred))
r2 = r2_score(y_test, y_pred)

print("RF RMSE:", rmse)
print("RF R2 Score:", r2)

# Save model, encoders, expected columns

pickle.dump(model, open("model.pkl", "wb"))
pickle.dump(label_encoders, open("encoders.pkl", "wb"))
pickle.dump(expected_columns, open("expected_columns.pkl", "wb"))

print("Random Forest model saved!")


with open("score.txt", "w") as f:
    f.write(str(r2))

