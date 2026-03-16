"""Model serialization and loading utilities."""
import os
import json
import joblib
from pathlib import Path
from datetime import datetime, UTC
from typing import Dict, Any, Tuple

from .models import FundClusterer, RiskClassifier


class ModelArtifact:
    """Metadata and serialization wrapper for ML models."""
    
    def __init__(self, model_type: str, version: str = "1.0.0"):
        self.model_type = model_type
        self.version = version
        self.created_at = datetime.now(UTC).isoformat()
        self.metadata: Dict[str, Any] = {}
    
    def to_dict(self) -> Dict[str, Any]:
        """Serialize metadata to dict."""
        return {
            "model_type": self.model_type,
            "version": self.version,
            "created_at": self.created_at,
            "metadata": self.metadata
        }


def save_clusterer(
    clusterer: FundClusterer,
    output_dir: str,
    model_name: str = "clusterer.pkl"
) -> str:
    """
    Serialize clusterer model to disk.
    
    Args:
        clusterer: Fitted FundClusterer instance
        output_dir: Directory to save model files
        model_name: Name of the model file
    
    Returns:
        Path to saved model file
    """
    os.makedirs(output_dir, exist_ok=True)
    model_path = os.path.join(output_dir, model_name)
    
    # Save model
    joblib.dump(clusterer, model_path)
    
    # Save metadata
    artifact = ModelArtifact("FundClusterer")
    artifact.metadata = {
        "n_clusters": clusterer.n_clusters,
        "fitted": clusterer.fitted
    }
    metadata_path = os.path.join(output_dir, f"{model_name}.metadata.json")
    with open(metadata_path, "w") as f:
        json.dump(artifact.to_dict(), f, indent=2)
    
    return model_path


def load_clusterer(model_path: str) -> FundClusterer:
    """
    Deserialize clusterer model from disk.
    
    Args:
        model_path: Path to saved clusterer file
    
    Returns:
        Loaded FundClusterer instance
    """
    if not os.path.exists(model_path):
        raise FileNotFoundError(f"Model file not found: {model_path}")
    
    return joblib.load(model_path)


def save_classifier(
    classifier: RiskClassifier,
    output_dir: str,
    model_name: str = "classifier.pkl"
) -> str:
    """
    Serialize classifier model to disk.
    
    Args:
        classifier: Fitted RiskClassifier instance
        output_dir: Directory to save model files
        model_name: Name of the model file
    
    Returns:
        Path to saved model file
    """
    os.makedirs(output_dir, exist_ok=True)
    model_path = os.path.join(output_dir, model_name)
    
    # Save model
    joblib.dump(classifier, model_path)
    
    # Save metadata
    artifact = ModelArtifact("RiskClassifier")
    artifact.metadata = {
        "n_estimators": classifier.n_estimators,
        "fitted": classifier.fitted
    }
    metadata_path = os.path.join(output_dir, f"{model_name}.metadata.json")
    with open(metadata_path, "w") as f:
        json.dump(artifact.to_dict(), f, indent=2)
    
    return model_path


def load_classifier(model_path: str) -> RiskClassifier:
    """
    Deserialize classifier model from disk.
    
    Args:
        model_path: Path to saved classifier file
    
    Returns:
        Loaded RiskClassifier instance
    """
    if not os.path.exists(model_path):
        raise FileNotFoundError(f"Model file not found: {model_path}")
    
    return joblib.load(model_path)


def load_models(models_dir: str) -> Tuple[FundClusterer, RiskClassifier]:
    """
    Load both clusterer and classifier from directory.
    
    Args:
        models_dir: Directory containing model files
    
    Returns:
        Tuple of (FundClusterer, RiskClassifier)
    """
    clusterer_path = os.path.join(models_dir, "clusterer.pkl")
    classifier_path = os.path.join(models_dir, "classifier.pkl")
    
    clusterer = load_clusterer(clusterer_path)
    classifier = load_classifier(classifier_path)
    
    return clusterer, classifier
