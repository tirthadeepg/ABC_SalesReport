import matplotlib.pyplot as plt


class DashboardGenerator:

    def generate_dashboard(
            self,
            region_sales,
            salesperson_sales,
            category_units,
            product_sales,
            total_revenue,
            total_orders):

        plt.figure(figsize=(14, 8))

        plt.suptitle(
            f"ABC Company Sales Dashboard\n"
            f"Total Revenue: ₹{total_revenue:,.0f} | "
            f"Total Orders: {total_orders}",
            fontsize=16
        )

        # Revenue by Region
        plt.subplot(2, 2, 1)

        plt.bar(
            region_sales.index,
            region_sales.values
        )

        plt.title("Revenue by Region")
        plt.ylabel("Revenue")

        # Revenue by Salesperson
        plt.subplot(2, 2, 2)

        plt.bar(
            salesperson_sales.index,
            salesperson_sales.values
        )

        plt.title("Revenue by Salesperson")
        plt.ylabel("Revenue")

        # Units Sold by Category
        plt.subplot(2, 2, 3)

        plt.bar(
            category_units.index,
            category_units.values
        )

        plt.title("Units Sold by Category")
        plt.ylabel("Units Sold")

        # Revenue by Product
        plt.subplot(2, 2, 4)

        plt.bar(
            product_sales.index,
            product_sales.values
        )

        plt.title("Revenue by Product")
        plt.ylabel("Revenue")

        plt.tight_layout(
            rect=[0, 0, 1, 0.93]
        )

        plt.show()