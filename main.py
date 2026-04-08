import os
from src.preprocess import load_and_prepare_data
from src.model import train_model, predict_next
from src.inventory import check_inventory
from src.report import generate_report

def select_dataset():
    data_folder = "data"

    # List all CSV files
    files = [f for f in os.listdir(data_folder) if f.endswith(".csv")]

    if not files:
        raise FileNotFoundError("No CSV files found in data folder")

    print("\nAvailable Datasets:")
    for i, file in enumerate(files, 1):
        print(f"{i}. {file}")

    # User input
    choice = int(input("\nEnter dataset number: "))

    if choice < 1 or choice > len(files):
        raise ValueError("Invalid choice")

    selected_file = files[choice - 1]
    file_path = os.path.join(data_folder, selected_file)

    return file_path, selected_file


def main():
    print("\n--- GENERIC AI SCM SYSTEM ---\n")

    # Step 1: User selects dataset
    file_path, file_name = select_dataset()
    print(f"\nSelected Dataset: {file_name}")

    # Step 2: Load data
    data = load_and_prepare_data(file_path)
    print("Columns used:", list(data.columns))

    # Step 3: Train model
    model, feature_columns = train_model(data)

    # Step 4: Predict
    predicted_value = predict_next(model, feature_columns, data)
    print("Predicted Value:", predicted_value)

    # Step 5: Inventory
    current_stock = float(input("\nEnter current stock value: "))
    status, shortage = check_inventory(predicted_value, current_stock)

    # Step 6: Generate report
    report = generate_report(predicted_value, current_stock, status, shortage)

    print(report)


if __name__ == "__main__":
    main()