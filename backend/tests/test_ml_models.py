"""Tests for ML clustering and classification models."""
import pytest
import numpy as np
import pandas as pd

from src.ml.feature_engineering import create_feature_matrix
from src.ml.models import FundClusterer, RiskClassifier, RiskProfiler


@pytest.fixture
def sample_features():
    """Create sample fund data for testing."""
    funds_data = [
        ("LOW_VOL_1", np.linspace(100, 105, 100)),    # Low volatility
        ("LOW_VOL_2", np.linspace(100, 107, 100)),    # Low volatility
        ("MID_VOL_1", np.random.normal(100, 3, 100)), # Medium volatility
        ("MID_VOL_2", np.random.normal(100, 3, 100)), # Medium volatility
        ("HIGH_VOL_1", np.random.normal(100, 8, 100)), # High volatility
        ("HIGH_VOL_2", np.random.normal(100, 8, 100)), # High volatility
    ]
    df, symbols = create_feature_matrix(funds_data)
    return df, symbols


class TestFundClusterer:
    """Tests for fund clustering."""
    
    def test_clusterer_initialization(self):
        """Clusterer should initialize with correct parameters."""
        clusterer = FundClusterer(n_clusters=3)
        assert clusterer.n_clusters == 3
        assert not clusterer.fitted
    
    def test_clusterer_fit(self, sample_features):
        """Clusterer should fit successfully."""
        df, symbols = sample_features
        clusterer = FundClusterer(n_clusters=3)
        clusterer.fit(df)
        assert clusterer.fitted
    
    def test_clusterer_predict(self, sample_features):
        """Clusterer should predict cluster labels."""
        df, symbols = sample_features
        clusterer = FundClusterer(n_clusters=3)
        clusterer.fit(df)
        labels = clusterer.predict(df)
        
        assert len(labels) == len(df)
        assert set(labels).issubset(set(range(3)))
    
    def test_clusterer_requires_fit_before_predict(self, sample_features):
        """Predict should fail if model not fitted."""
        df, symbols = sample_features
        clusterer = FundClusterer(n_clusters=3)
        with pytest.raises(ValueError):
            clusterer.predict(df)
    
    def test_clusterer_centroids(self, sample_features):
        """Clusterer should return centroids."""
        df, symbols = sample_features
        clusterer = FundClusterer(n_clusters=3)
        clusterer.fit(df)
        centroids = clusterer.get_centroids()
        
        assert centroids.shape == (3, df.shape[1])


class TestRiskClassifier:
    """Tests for risk classification."""
    
    def test_classifier_initialization(self):
        """Classifier should initialize with correct parameters."""
        clf = RiskClassifier(n_estimators=100)
        assert clf.n_estimators == 100
        assert not clf.fitted
    
    def test_classifier_fit(self, sample_features):
        """Classifier should fit on labels."""
        df, symbols = sample_features
        clusterer = FundClusterer(n_clusters=3)
        clusterer.fit(df)
        labels = clusterer.predict(df)
        
        clf = RiskClassifier(n_estimators=50)
        clf.fit(df, labels)
        assert clf.fitted
    
    def test_classifier_predict(self, sample_features):
        """Classifier should predict risk class."""
        df, symbols = sample_features
        clusterer = FundClusterer(n_clusters=3)
        clusterer.fit(df)
        labels = clusterer.predict(df)
        
        clf = RiskClassifier(n_estimators=50)
        clf.fit(df, labels)
        predictions = clf.predict(df)
        
        assert len(predictions) == len(df)
        assert set(predictions).issubset(set(range(3)))
    
    def test_classifier_predict_proba(self, sample_features):
        """Classifier should return probabilities."""
        df, symbols = sample_features
        clusterer = FundClusterer(n_clusters=3)
        clusterer.fit(df)
        labels = clusterer.predict(df)
        
        clf = RiskClassifier(n_estimators=50)
        clf.fit(df, labels)
        proba = clf.predict_proba(df)
        
        assert proba.shape == (len(df), 3)
        np.testing.assert_array_almost_equal(proba.sum(axis=1), np.ones(len(df)))
    
    def test_classifier_feature_importance(self, sample_features):
        """Classifier should report feature importances."""
        df, symbols = sample_features
        clusterer = FundClusterer(n_clusters=3)
        clusterer.fit(df)
        labels = clusterer.predict(df)
        
        clf = RiskClassifier(n_estimators=50)
        clf.fit(df, labels)
        importance = clf.get_feature_importance()
        
        assert len(importance) == 3
        assert all(isinstance(v, float) for v in importance.values())


class TestRiskProfiler:
    """Tests for investor risk profiling."""
    
    def test_profiler_initialization(self):
        """Profiler should initialize."""
        profiler = RiskProfiler()
        assert profiler.clusterer is None
        assert profiler.classifier is None
    
    def test_profiler_recommend_funds(self, sample_features):
        """Profiler should recommend funds by risk category."""
        df, symbols = sample_features
        clusterer = FundClusterer(n_clusters=3)
        clusterer.fit(df)
        clusters = clusterer.predict(df)
        
        clf = RiskClassifier(n_estimators=50)
        clf.fit(df, clusters)
        
        profiler = RiskProfiler()
        profiler.setup(clusterer, clf, symbols, clusters)
        
        # Recommend funds for moderate risk investor (cluster 1)
        recommendations = profiler.recommend_funds(1, n_recommendations=2)
        
        assert len(recommendations) <= 2
        assert all("symbol" in r and "cluster" in r for r in recommendations)
    
    def test_profiler_fallback_when_no_match(self, sample_features):
        """Profiler should fallback if no exact cluster match."""
        df, symbols = sample_features
        clusterer = FundClusterer(n_clusters=3)
        clusterer.fit(df)
        # Manually set all to cluster 0
        clusters = np.zeros(len(df), dtype=int)
        
        clf = RiskClassifier(n_estimators=50)
        clf.fit(df, clusters)
        
        profiler = RiskProfiler()
        profiler.setup(clusterer, clf, symbols, clusters)
        
        # Request cluster 2 (doesn't exist)
        recommendations = profiler.recommend_funds(2, n_recommendations=3)
        assert len(recommendations) > 0  # Should fallback to available funds
