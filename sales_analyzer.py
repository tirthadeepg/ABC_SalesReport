class SalesAnalyzer:

    def __init__(self, df):
        self.df = df

    def region_sales(self):
        return (
            self.df.groupby("Region")
            ["Revenue"]
            .sum()
        )

    def salesperson_sales(self):
        return (
            self.df.groupby("Salesperson")
            ["Revenue"]
            .sum()
            .sort_values(ascending=False)
        )

    def category_units(self):
        return (
            self.df.groupby("Category")
            ["Quantity"]
            .sum()
        )

    def product_sales(self):
        return (
            self.df.groupby("Product")
            ["Revenue"]
            .sum()
        )

    def total_revenue(self):
        return self.df["Revenue"].sum()

    def total_orders(self):
        return len(self.df)