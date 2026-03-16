"""ML models for fund clustering and risk classification."""
import numpy as np
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import StandardScaler
from typing import Tuple, List, Dict, Any


class FundClusterer:
    """Wrapper around KMeans for fund risk clustering."""
    
    def __init__(self, n_clusters: int = 3):
        self.n_clusters = n_clusters
        self.model = KMeans(n_clusters=n_clusters, random_state=42, n_init=10)
        self.scaler = StandardScaler()
        self.clusters = None
        self.fitted = False
    
    def fit(self, features: pd.DataFrame) -> "FundClusterer":
        """
        Fit the clustering model.
        
        Args:
            features: DataFrame with feature columns (no symbol)
        
        Returns:
            self
        """
        scaled = self.scaler.fit_transform(features)
        self.model.fit(scaled)
        self.fitted = True
        return self
    
    def predict(self, features: pd.DataFrame) -> np.ndarray:
        """
        Predict cluster labels for fund features.
        
        Args:
            features: DataFrame with feature columns
        
        Returns:
            Array of cluster labels
        """
        if not self.fitted:
            raise ValueError("Model not fitted. Call fit() first.")
        scaled = self.scaler.transform(features)
        return self.model.predict(scaled)
    
    def get_centroids(self) -> np.ndarray:
        """Return cluster centroids in original feature space."""
        if not self.fitted:
            raise ValueError("Model not fitted.")
        return self.scaler.inverse_transform(self.model.cluster_centers_)


class RiskClassifier:
    """Wrapper around RandomForest for fund risk classification."""
    
    def __init__(self, n_estimators: int = 100):
        self.n_estimators = n_estimators
        self.model = RandomForestClassifier(n_estimators=n_estimators, random_state=42)
        self.scaler = StandardScaler()
        self.fitted = False
    
    def fit(self, features: pd.DataFrame, labels: np.ndarray) -> "RiskClassifier":
        """
        Fit the classification model.
        
        Args:
            features: DataFrame with feature columns
            labels: Array of target labels (cluster assignments or risk categories)
        
        Returns:
            self
        """
        scaled = self.scaler.fit_transform(features)
        self.model.fit(scaled, labels)
        self.fitted = True
        return self
    
    def predict(self, features: pd.DataFrame) -> np.ndarray:
        """
        Predict risk class for fund features.
        
        Args:
            features: DataFrame with feature columns
        
        Returns:
            Array of predicted class labels
        """
        if not self.fitted:
            raise ValueError("Model not fitted. Call fit() first.")
        scaled = self.scaler.transform(features)
        return self.model.predict(scaled)
    
    def predict_proba(self, features: pd.DataFrame) -> np.ndarray:
        """Return class probabilities."""
        if not self.fitted:
            raise ValueError("Model not fitted.")
        scaled = self.scaler.transform(features)
        return self.model.predict_proba(scaled)
    
    def get_feature_importance(self) -> Dict[str, float]:
        """Return feature importance scores."""
        if not self.fitted:
            raise ValueError("Model not fitted.")
        # Assuming features are in a specific order; adjust as needed
        importance = self.model.feature_importances_
        feature_names = ["volatility", "sharpe_ratio", "max_drawdown"]
        return {name: float(score) for name, score in zip(feature_names, importance)}


class RiskProfiler:
    """Utility to profile investor risk and recommend funds."""
    
    # Risk mappings: cluster_id -> risk_category
    CLUSTER_TO_RISK = {
        0: "Conservative",
        1: "Moderate",
        2: "Aggressive"
    }
    
    def __init__(self):
        self.clusterer = None
        self.classifier = None
        self.fund_symbols = []
        self.cluster_assignments = []
    
    def setup(self, clusterer: FundClusterer, classifier: RiskClassifier, 
              fund_symbols: List[str], cluster_assignments: np.ndarray):
        """Initialize profiler with fitted models and fund data."""
        self.clusterer = clusterer
        self.classifier = classifier
        self.fund_symbols = fund_symbols
        self.cluster_assignments = cluster_assignments
    
    def recommend_funds(self, investor_risk_score: int, n_recommendations: int = 5) -> List[Dict[str, Any]]:
        """
        Recommend funds based on investor risk profile.
        
        Args:
            investor_risk_score: 0=Conservative, 1=Moderate, 2=Aggressive
            n_recommendations: Number of funds to recommend
        
        Returns:
            List of dicts with symbol and cluster info
        """
        # Find funds in matching cluster
        matching_indices = np.where(self.cluster_assignments == investor_risk_score)[0]
        
        if len(matching_indices) == 0:
            # Fallback: return any funds if exact match not found
            matching_indices = np.arange(len(self.fund_symbols))
        
        # Return up to n_recommendations
        recommendations = []
        for idx in matching_indices[:n_recommendations]:
            recommendations.append({
                "symbol": self.fund_symbols[idx],
                "cluster": int(self.cluster_assignments[idx]),
                "risk_category": self.CLUSTER_TO_RISK.get(self.cluster_assignments[idx], "Unknown")
            })
        
        return recommendations
