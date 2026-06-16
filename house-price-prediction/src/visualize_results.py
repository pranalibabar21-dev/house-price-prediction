import matplotlib.pyplot as plt

def plot_results(y_test, predictions):

    plt.figure(figsize=(8,6))

    plt.scatter(y_test, predictions)

    plt.xlabel("Actual Prices")
    plt.ylabel("Predicted Prices")

    plt.title("Actual vs Predicted Prices")

    plt.savefig("D:\Arena\Week 9\house-price-prediction\images\predictions_vs_actual.png")

    plt.show()
   