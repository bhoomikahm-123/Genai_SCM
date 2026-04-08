from sklearn.linear_model import LinearRegression

def train_model(data):
    # Last column = target
    X = data.iloc[:, :-1]
    y = data.iloc[:, -1]

    model = LinearRegression()
    model.fit(X, y)

    return model, X.columns

def predict_next(model, feature_columns, data):
    # Use last row as base
    last_row = data.iloc[-1, :-1]

    # Convert to DataFrame (fix warning issue)
    future_input = last_row.to_frame().T
    future_input.columns = feature_columns

    prediction = model.predict(future_input)

    return round(prediction[0], 2)