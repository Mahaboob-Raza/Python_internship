import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline

# 1️⃣ Load dataset
data = pd.read_csv("house_prices.csv")
print("Dataset:\n", data)

# 2️⃣ Features (X) and Target (y)
X = data[['Rooms', 'Location', 'Size']]
y = data['Price']

# 3️⃣ Preprocessing - OneHotEncode 'Location'
preprocessor = ColumnTransformer(
    transformers=[('encoder', OneHotEncoder(), ['Location'])],
    remainder='passthrough'
)

# 4️⃣ Create model pipeline
model = Pipeline(steps=[
    ('preprocessor', preprocessor),
    ('regressor', LinearRegression())
])

# 5️⃣ Train/Test Split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 6️⃣ Train the model
model.fit(X_train, y_train)

# 7️⃣ Predictions
predictions = model.predict(X_test)

# 8️⃣ Display results
print("\nPredictions vs Actual:")
for i, pred in enumerate(predictions):
    print(f"Predicted: {pred:.2f} | Actual: {y_test.iloc[i]}")

# 9️⃣ Example: Predict a new house price
new_house = pd.DataFrame({'Rooms': [3], 'Location': ['Suburb'], 'Size': [1600]})
new_price = model.predict(new_house)
print(f"\nPredicted price for new house: {new_price[0]:.2f}")
