import pandas as pd

def load_and_prepare_data(file_path):
    data = pd.read_csv(file_path)

    # Keep only numeric columns
    numeric_data = data.select_dtypes(include=['number'])

    if numeric_data.shape[1] < 2:
        raise ValueError("Dataset must have at least 2 numeric columns")

    return numeric_data