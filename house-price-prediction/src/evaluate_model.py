from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)

def evaluate_model(y_test, predictions):

    mae = mean_absolute_error(y_test, predictions)

    mse = mean_squared_error(y_test, predictions)

    r2 = r2_score(y_test, predictions)

    print("\nMODEL PERFORMANCE")
    print("------------------")
    print("MAE :", round(mae, 2))
    print("MSE :", round(mse, 2))
    print("R² :", round(r2, 4))

    return mae, mse, r2