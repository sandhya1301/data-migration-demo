import pandas as pd
from src.transform import transform

def test_transform_basic():
    df = pd.DataFrame([
        {"id":"1","name":"A","score":"60","created_at":"2025-01-01T12:00:00"},
        {"id":"2","name":"B","score":"40","created_at":"2025-01-02T12:00:00"},
        {"id":"1","name":"A","score":"70","created_at":"2025-01-03T12:00:00"},  # duplicate id with later created_at
        {"id":"3","name":"C","score":"not-a-number","created_at":"2025-01-04T12:00:00"},
    ])
    out = transform(df, pass_threshold=50.0)
    # id 1 should be kept with score 70
    assert any(out["id"] == "1")
    # id 2 should be present with passed False
    row2 = out[out["id"]=="2"].iloc[0]
    assert row2["passed"] == False
    # id 3 should be dropped due to invalid score
    assert "3" not in out["id"].values
