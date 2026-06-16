from data_loader import DataLoader
from sales_analyzer import SalesAnalyzer
from dashboard_generator import DashboardGenerator


def main():

    loader = DataLoader(
        "ABC_SalesReport.csv"
    )

    df = loader.load_data()

    analyzer = SalesAnalyzer(df)

    region_sales = analyzer.region_sales()

    salesperson_sales = (
        analyzer.salesperson_sales()
    )

    category_units = (
        analyzer.category_units()
    )

    product_sales = (
        analyzer.product_sales()
    )

    total_revenue = (
        analyzer.total_revenue()
    )

    total_orders = (
        analyzer.total_orders()
    )

    dashboard = DashboardGenerator()

    dashboard.generate_dashboard(
        region_sales,
        salesperson_sales,
        category_units,
        product_sales,
        total_revenue,
        total_orders
    )

    print("\n========== SALES SUMMARY ==========")

    print(
        f"Total Orders Processed : "
        f"{total_orders}"
    )

    print(
        f"Total Revenue Generated : "
        f"₹{total_revenue:,.2f}"
    )

    print(
        f"Best Performing Region : "
        f"{region_sales.idxmax()}"
    )

    print(
        f"Top Salesperson : "
        f"{salesperson_sales.idxmax()}"
    )

    print(
        f"Highest Revenue Product : "
        f"{product_sales.idxmax()}"
    )

    print(
        f"Most Sold Category : "
        f"{category_units.idxmax()}"
    )

    print("===================================")


if __name__ == "__main__":
    main()