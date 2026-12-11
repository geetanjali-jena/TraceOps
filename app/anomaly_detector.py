import pandas as pd
from sklearn.ensemble import IsolationForest


def detect_anomalies(incidents):

    data = pd.DataFrame(incidents)

    features = [
        "http_code",
        "response_time_ms",
        "cpu_usage"
    ]

    defaults = {
        "http_code": 200,
        "response_time_ms": 150,
        "cpu_usage": 40
    }

    for column in features:
        if column not in data.columns:
            data[column] = defaults[column]

        data[column] = pd.to_numeric(
            data[column], errors="coerce"
        ).fillna(defaults[column])

    model = IsolationForest(
        contamination=0.2,
        random_state=42
    )

    data["anomaly"] = model.fit_predict(data[features])

    data["anomaly_status"] = data["anomaly"].apply(
        lambda value: "ANOMALY" if value == -1 else "NORMAL"
    )

    return data