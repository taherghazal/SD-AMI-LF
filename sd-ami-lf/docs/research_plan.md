# Three-Phase Research Plan

## Phase 1: Privacy Preservation
Objective: protect consumer usage privacy during AMI data collection and reporting.

Modules:
- Key generation and threshold sharing
- Homomorphic encryption of local readings
- Secure aggregation at fog layer
- Proof verification and threshold decryption at cloud layer

Evaluation:
- Encryption and decryption latency
- Communication overhead
- Privacy leakage resistance under honest-but-curious assumptions

## Phase 2: Scalable and Efficient Forecasting
Objective: reduce cloud burden using fog-level analytics and local aggregation.

Modules:
- Resampling and denoising
- Edge anomaly detection
- Sliding window feature generation
- Encrypted aggregation and partial local forecasting

Evaluation:
- Fog-to-cloud bandwidth reduction
- End-to-end runtime
- Scalability with number of smart meters / fog clusters

## Phase 3: Better Forecasting Accuracy
Objective: improve short-term load forecasting using TFT-based hybrid learning.

Modules:
- TFT hybrid core
- Baselines: persistence, LSTM, AR-like
- Multi-horizon forecasting pipeline
- Metrics: MAE, RMSE, MAPE

Evaluation:
- Forecast accuracy against LSTM and classical baselines
- Robustness under missing or noisy data
- Ablation over privacy and fog-processing modules
