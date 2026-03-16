"""Standalone script to train the ML model."""
import sys
import os

# Add backend dir to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from services.ml_model import train_model

if __name__ == "__main__":
    print("Training QuantFund AI risk classifier...")
    model = train_model()
    print("Training complete!")
