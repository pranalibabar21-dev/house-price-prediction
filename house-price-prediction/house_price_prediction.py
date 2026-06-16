from src.data_preprocessing import load_and_prepare_data
from src.train_model import train_model
from src.evaluate_model import evaluate_model
from src.visualize_results import plot_results

# Load Data
df = load_and_prepare_data()

print("Dataset Shape:", df.shape)

# Features and Target
X = df.drop("Price", axis=1)
y = df["Price"]

# Train Model
model, X_test, y_test, predictions = train_model(X, y)

# Evaluate
mae, mse, r2 = evaluate_model(y_test, predictions)

# Visualize
plot_results(y_test, predictions)