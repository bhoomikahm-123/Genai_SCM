def check_inventory(predicted_demand, current_stock):
    shortage = max(0, round(predicted_demand - current_stock, 2))

    if shortage > 0:
        status = "Restock Required"
    else:
        status = "Stock Sufficient"

    return status, shortage