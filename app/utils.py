# Helper functions for data, metrics, etc.
# You can add reusable data and metrics functions here, e.g., RMSE calculation
def rmse(y_true, y_pred):
    import numpy as np
    return np.sqrt(((y_true - y_pred) ** 2).mean())
