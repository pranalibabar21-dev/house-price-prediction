class LinearRegressionScratch:

    def __init__(self):
        self.m = 0
        self.b = 0

    def fit(self, x, y):

        numerator = ((x - x.mean()) * (y - y.mean())).sum()

        denominator = ((x - x.mean()) ** 2).sum()

        self.m = numerator / denominator

        self.b = y.mean() - self.m * x.mean()

    def predict(self, x):

        return self.m * x + self.b