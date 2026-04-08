def generate_report(demand, stock, status, shortage):
    report = f"""
========= AI SCM REPORT =========

Predicted Demand : {demand}
Current Stock    : {stock}

Inventory Status : {status}
"""

    if status == "Restock Required":
        report += f"\nAction: Restock {shortage} units."
    else:
        report += "\nAction: Inventory is sufficient."

    report += "\n\nInsight: AI analyzed dataset patterns to optimize supply decisions."

    return report