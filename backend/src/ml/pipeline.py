"""Training pipeline for ML models."""
import numpy as np
import pandas as pd
import logging
from typing import List, Tuple, Optional

from .feature_engineering import create_feature_matrix, engineer_features
from .models import FundClusterer, RiskClassifier
from .persistence import save_clusterer, save_classifier

logger = logging.getLogger(__name__)


class TrainingPipeline:
    """End-to-end ML training pipeline for fund risk analysis."""
    
    def __init__(self, n_clusters: int = 3, n_estimators: int = 100):
        self.n_clusters = n_clusters
        self.n_estimators = n_estimators
        self.clusterer = None
        self.classifier = None
        self.feature_df = None
        self.cluster_labels = None
        self.symbols = None
    
    def prepare_data(self, funds_data: List[Tuple[str, np.ndarray]]) -> Tuple[pd.DataFrame, List[str]]:
        """
        Engineer features from raw fund data.
        
        Args:
            funds_data: List of (symbol, price_array) tuples
        
        Returns:
            Tuple of (feature_dataframe, symbols_list)
        """
        logger.info(f"Preparing features for {len(funds_data)} funds")
        self.feature_df, self.symbols = create_feature_matrix(funds_data)
        logger.info(f"Created feature matrix with shape {self.feature_df.shape}")
        return self.feature_df, self.symbols
    
    def train_clusterer(self) -> 'TrainingPipeline':
        """
        Train KMeans clustering model on fund features.
        
        Returns:
            self
        """
        if self.feature_df is None:
            raise ValueError("Call prepare_data() first")
        
        logger.info(f"Training clusterer with {self.n_clusters} clusters")
        self.clusterer = FundClusterer(n_clusters=self.n_clusters)
        self.clusterer.fit(self.feature_df)
        
        # Get cluster assignments for all funds
        self.cluster_labels = self.clusterer.predict(self.feature_df)
        logger.info(f"Clustering complete. Cluster distribution: {np.bincount(self.cluster_labels)}")
        return self
    
    def train_classifier(self) -> 'TrainingPipeline':
        """
        Train RandomForest classifier on clustered fund features.
        
        Returns:
            self
        """
        if self.feature_df is None or self.cluster_labels is None:
            raise ValueError("Call prepare_data() and train_clusterer() first")
        
        logger.info("Training risk classifier on cluster-labeled data")
        self.classifier = RiskClassifier(n_estimators=self.n_estimators)
        self.classifier.fit(self.feature_df, self.cluster_labels)
        
        # Log feature importances
        importances = self.classifier.get_feature_importance()
        logger.info(f"Feature importances: {importances}")
        return self
    
    def train(self, funds_data: List[Tuple[str, np.ndarray]]) -> 'TrainingPipeline':
        """
        Run full training pipeline.
        
        Args:
            funds_data: List of (symbol, price_array) tuples
        
        Returns:
            self
        """
        logger.info("Starting training pipeline")
        self.prepare_data(funds_data)
        self.train_clusterer()
        self.train_classifier()
        logger.info("Training pipeline complete")
        return self
    
    def save(self, output_dir: str) -> None:
        """
        Persist trained models to disk.
        
        Args:
            output_dir: Directory to save model files
        """
        if self.clusterer is None or self.classifier is None:
            raise ValueError("No trained models to save. Call train() first.")
        
        logger.info(f"Saving models to {output_dir}")
        save_clusterer(self.clusterer, output_dir)
        save_classifier(self.classifier, output_dir)
        logger.info("Models saved successfully")
    
    def evaluate(self) -> dict:
        """
        Return simple evaluation metrics.
        
        Returns:
            Dict with evaluation stats
        """
        if self.classifier is None:
            raise ValueError("Classifier not trained")
        
        # Evaluate classifier on training data
        predictions = self.classifier.predict(self.feature_df)
        accuracy = np.mean(predictions == self.cluster_labels)
        
        return {
            "cluster_distribution": {str(k): int(v) for k, v in zip(*np.unique(self.cluster_labels, return_counts=True))},
            "classifier_accuracy": float(accuracy),
            "n_samples": len(self.feature_df)
        }


# Convenience function for quick training
def train_pipeline(
    funds_data: List[Tuple[str, np.ndarray]],
    output_dir: str,
    n_clusters: int = 3,
    n_estimators: int = 100
) -> dict:
    """
    Train and save ML pipeline in one call.
    
    Args:
        funds_data: List of (symbol, price_array) tuples
        output_dir: Directory to save models
        n_clusters: Number of risk clusters
        n_estimators: Number of trees in RandomForest
    
    Returns:
        Evaluation metrics dict
    """
    pipeline = TrainingPipeline(n_clusters=n_clusters, n_estimators=n_estimators)
    pipeline.train(funds_data)
    pipeline.save(output_dir)
    return pipeline.evaluate()
