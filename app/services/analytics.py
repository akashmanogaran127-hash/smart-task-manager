import pandas as pd
import numpy as np
from app.models.task import Task

def get_analytics():
    tasks = Task.query.all()

    
    if not tasks:
        return {
            "total": 0,
            "completed": 0,
            "pending": 0,
            "percent": 0
        }

    df = pd.DataFrame([{
        "status": t.status
    } for t in tasks])

    total = len(df)

    completed = len(df[df["status"].str.lower() == "completed"])
    pending = len(df[df["status"].str.lower() == "pending"])

    percent = np.round((completed / total) * 100, 2) if total > 0 else 0

    return {
        "total": int(total),
        "completed": int(completed),
        "pending": int(pending),
        "percent": float(percent)
    }