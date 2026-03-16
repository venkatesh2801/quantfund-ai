"""Tests for model serialization and persistence."""
import pytest
import os
import tempfile
import numpy as np

from src.ml.feature_engineering import create_feature_matrix
from src.ml.models import FundClusterer, RiskClassifier
from src.ml.persistence import (
    save_clusterer,
    load_clusterer,
    save_classifier,
    load_classifier,
    load_models
)


@pytest.fixture
def temp_dir():
    """Create a temporary directory for test files."""
    with tempfile.TemporaryDirectory() as tmpdir:
        yield tmpdir


@pytest.fixture
def trained_models():
    """Create trained clusterer and classifier for testing."""
    funds_data = [
        ("F1", np.linspace(100, 110, 50)),
        ("F2", np.linspace(100, 115, 50)),
        ("F3", np.random.normal(100, 5, 50)),
        ("F4", np.random.normal(100, 8, 50)),
        ("F5", np.linspace(100, 105, 50)),
        ("F6", np.random.normal(100, 10, 50)),
    ]
    df, symbols = create_feature_matrix(funds_data)
    
    clusterer = FundClusterer(n_clusters=3)
    clusterer.fit(df)
    labels = clusterer.predict(df)
    
    classifier = RiskClassifier(n_estimators=30)
    classifier.fit(df, labels)
    
    return clusterer, classifier


class TestClustererPersistence:
    """Tests for clusterer serialization."""
    
    def test_save_clusterer(self, trained_models, temp_dir):
        """Clusterer should save successfully."""
        clusterer, _ = trained_models
        path = save_clusterer(clusterer, temp_dir)
        
        assert os.path.exists(path)
        assert path.endswith("clusterer.pkl")
    
    def test_save_clusterer_creates_directory(self, trained_models):
        """Save should create directory if not exists."""
        clusterer, _ = trained_models
        with tempfile.TemporaryDirectory() as tmpdir:
            nested_path = os.path.join(tmpdir, "models", "subdir")
            path = save_clusterer(clusterer, nested_path)
            assert os.path.exists(path)
    
    def test_load_clusterer(self, trained_models, temp_dir):
        """Saved clusterer should load correctly."""
        original, _ = trained_models
        save_path = save_clusterer(original, temp_dir)
        
        loaded = load_clusterer(save_path)
        
        assert loaded.n_clusters == original.n_clusters
        assert loaded.fitted == original.fitted
    
    def test_loaded_clusterer_predicts_identically(self, trained_models, temp_dir):
        """Loaded clusterer should produce same predictions."""
        original, _ = trained_models
        save_path = save_clusterer(original, temp_dir)
        
        # Create test data
        test_features = np.array([[0.5, 0.3, -0.1], [0.4, 0.25, -0.05]])
        
        # Predict with both
        original_pred = original.predict(test_features)
        loaded = load_clusterer(save_path)
        loaded_pred = loaded.predict(test_features)
        
        np.testing.assert_array_equal(original_pred, loaded_pred)
    
    def test_load_nonexistent_clusterer(self, temp_dir):
        """Loading nonexistent file should raise error."""
        fake_path = os.path.join(temp_dir, "nonexistent.pkl")
        with pytest.raises(FileNotFoundError):
            load_clusterer(fake_path)


class TestClassifierPersistence:
    """Tests for classifier serialization."""
    
    def test_save_classifier(self, trained_models, temp_dir):
        """Classifier should save successfully."""
        _, classifier = trained_models
        path = save_classifier(classifier, temp_dir)
        
        assert os.path.exists(path)
        assert path.endswith("classifier.pkl")
    
    def test_load_classifier(self, trained_models, temp_dir):
        """Saved classifier should load correctly."""
        _, original = trained_models
        save_path = save_classifier(original, temp_dir)
        
        loaded = load_classifier(save_path)
        
        assert loaded.n_estimators == original.n_estimators
        assert loaded.fitted == original.fitted
    
    def test_loaded_classifier_predicts_identically(self, trained_models, temp_dir):
        """Loaded classifier should produce same predictions."""
        _, original = trained_models
        save_path = save_classifier(original, temp_dir)
        
        test_features = np.array([[0.5, 0.3, -0.1], [0.4, 0.25, -0.05]])
        
        original_pred = original.predict(test_features)
        loaded = load_classifier(save_path)
        loaded_pred = loaded.predict(test_features)
        
        np.testing.assert_array_equal(original_pred, loaded_pred)


class TestModelsLoading:
    """Tests for loading both models together."""
    
    def test_load_models(self, trained_models, temp_dir):
        """Both models should load from directory."""
        clusterer, classifier = trained_models
        save_clusterer(clusterer, temp_dir)
        save_classifier(classifier, temp_dir)
        
        loaded_c, loaded_clf = load_models(temp_dir)
        
        assert loaded_c.fitted
        assert loaded_clf.fitted
    
    def test_load_models_missing_file(self, trained_models, temp_dir):
        """Missing file should raise error."""
        clusterer, _ = trained_models
        save_clusterer(clusterer, temp_dir)
        # Don't save classifier
        
        with pytest.raises(FileNotFoundError):
            load_models(temp_dir)
