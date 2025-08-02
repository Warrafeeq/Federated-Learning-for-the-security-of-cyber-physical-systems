"""
Threat Detection Models for CPS Security
"""

import torch
import torch.nn as nn
import numpy as np

class CPSThreatDetector(nn.Module):
    """
    Neural network model for detecting threats in CPS environments
    """
    
    def __init__(self, input_dim=100, hidden_dims=[64, 32], num_classes=2):
        super(CPSThreatDetector, self).__init__()
        
        layers = []
        prev_dim = input_dim
        
        for hidden_dim in hidden_dims:
            layers.extend([
                nn.Linear(prev_dim, hidden_dim),
                nn.ReLU(),
                nn.Dropout(0.2)
            ])
            prev_dim = hidden_dim
        
        layers.append(nn.Linear(prev_dim, num_classes))
        self.network = nn.Sequential(*layers)
    
    def forward(self, x):
        return self.network(x)

class AnomalyDetector(nn.Module):
    """
    Autoencoder-based anomaly detection for CPS systems
    """
    
    def __init__(self, input_dim=100, encoding_dim=32):
        super(AnomalyDetector, self).__init__()
        
        self.encoder = nn.Sequential(
            nn.Linear(input_dim, 64),
            nn.ReLU(),
            nn.Linear(64, encoding_dim),
            nn.ReLU()
        )
        
        self.decoder = nn.Sequential(
            nn.Linear(encoding_dim, 64),
            nn.ReLU(),
            nn.Linear(64, input_dim),
            nn.Sigmoid()
        )
    
    def forward(self, x):
        encoded = self.encoder(x)
        decoded = self.decoder(encoded)
        return decoded
    
    def detect_anomaly(self, x, threshold=0.1):
        """Detect anomalies based on reconstruction error"""
        with torch.no_grad():
            reconstructed = self.forward(x)
            mse = torch.mean((x - reconstructed) ** 2, dim=1)
            return mse > threshold