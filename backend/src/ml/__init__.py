"""ML module for financial feature engineering and model management."""
from .feature_engineering import (
    compute_returns,
    compute_volatility,
    compute_sharpe_ratio,
    compute_max_drawdown,
    engineer_features,
    create_feature_matrix,
)
from .models import FundClusterer, RiskClassifier, RiskProfiler
from .persistence import (
    save_clusterer,
    load_clusterer,
    save_classifier,
    load_classifier,
    load_models,
)
from .pipeline import TrainingPipeline, train_pipeline

__all__ = [
    "compute_returns",
    "compute_volatility",
    "compute_sharpe_ratio",
    "compute_max_drawdown",
    "engineer_features",
    "create_feature_matrix",
    "FundClusterer",
    "RiskClassifier",
    "RiskProfiler",
    "save_clusterer",
    "load_clusterer",
    "save_classifier",
    "load_classifier",
    "load_models",
    "TrainingPipeline",
    "train_pipeline",
]
