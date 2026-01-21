import pandas as pd
import numpy as np

from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.metrics import mean_absolute_error, mean_squared_error

from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor


def build_preprocessor(num_features, cat_features):
    return ColumnTransformer(
        transformers=[
            ("num", "passthrough", num_features),
            ("cat", OneHotEncoder(handle_unknown="ignore", sparse_output=False), cat_features)
        ]
    )


def get_models():
    return {
        "LinearRegression": LinearRegression(),
        
        "RandomForest": RandomForestRegressor(
            n_estimators=300,
            max_depth=12,
            random_state=42,
            n_jobs=-1
        ),
        
        "GradientBoosting": GradientBoostingRegressor(
            n_estimators=300,
            max_depth=5,
            random_state=42
        )
    }


def train_and_evaluate_models(
    X_train, y_train,
    X_valid, y_valid,
    num_features, cat_features
):
    results = []

    preprocessor = build_preprocessor(num_features, cat_features)
    models = get_models()

    trained_models = {}

    for name, model in models.items():
        print(f"Training {name}...")

        pipeline = Pipeline(
            steps=[
                ("prep", preprocessor),
                ("model", model)
            ]
        )

        pipeline.fit(X_train, y_train)

        preds = pipeline.predict(X_valid)

        mae = mean_absolute_error(y_valid, preds)
        rmse = mean_squared_error(y_valid, preds, squared=False)

        results.append({
            "model": name,
            "mae": mae,
            "rmse": rmse
        })

        trained_models[name] = pipeline

        print(f"  MAE: {mae:.2f} | RMSE: {rmse:.2f}")

    results_df = pd.DataFrame(results).sort_values("rmse")

    best_model_name = results_df.iloc[0]["model"]
    best_model = trained_models[best_model_name]

    print("\nBest model:", best_model_name)

    return best_model, results_df, trained_models


def predict(model, df_features):
    return model.predict(df_features)
