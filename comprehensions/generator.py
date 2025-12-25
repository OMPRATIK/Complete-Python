daily_sales = [5, 10, 2, 3, 15, 67, 190]

total_sales = sum(sale for sale in daily_sales if sale > 5)

print(total_sales)