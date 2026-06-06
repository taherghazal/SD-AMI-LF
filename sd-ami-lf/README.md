# SD-AMI-LF: Secure Distributed AMI Load Forecasting

A Python research project scaffold for the article **"A Secure Distributed AMI Model for Load Forecasting Using Cryptographic Aggregation and Fog-Level Computation"**.

This project is organized around three phases:
1. **Privacy Preservation** using lightweight homomorphic encryption, secure aggregation, and threshold decryption.
2. **Scalable and Efficient Forecasting** using fog-level preprocessing, local feature extraction, and encrypted aggregation.
3. **Better Forecasting Accuracy** using a Temporal Fusion Transformer (TFT)-based hybrid forecasting engine.

The proposed pipeline fits the UK-DALE dataset, which provides appliance-level and whole-home power demand from five UK homes, sampled every 6 seconds, with high-frequency 16 kHz mains data for homes 1, 2, and 5.

## Project structure

```text
sd-ami-lf/
├── src/
│   ├── crypto/
│   ├── data/
│   ├── fog/
│   ├── models/
│   └── utils/
├── configs/
├── data/
│   ├── raw/
│   └── processed/
├── notebooks/
├── tests/
└── docs/
```

## Research mapping

### Phase 1: Privacy preservation
- `src/crypto/elgamal_threshold.py`: threshold ElGamal-like aggregation primitives.
- `src/crypto/smpc.py`: secure multi-party aggregation helpers.
- `src/crypto/proofs.py`: placeholder interfaces for ZK-proof verification.

### Phase 2: Fog-level computation
- `src/fog/preprocessing.py`: resampling, smoothing, normalization, anomaly screening.
- `src/fog/feature_engineering.py`: sliding-window features and temporal covariates.
- `src/fog/aggregator.py`: encrypted local aggregation and partial decrypt workflows.

### Phase 3: Forecasting engine
- `src/models/tft_model.py`: TFT-ready PyTorch Lightning skeleton.
- `src/models/baselines.py`: LSTM and statistical baselines.
- `src/train.py`: training and evaluation entry point.

## Architecture summary

1. **Smart meters / household nodes** collect consumption streams from UK-DALE-like smart meter data.
2. Each node performs local preprocessing and encrypts measurements before transmission.
3. **Fog nodes** aggregate encrypted meter reports, run anomaly checks, derive local features, and support partial forecasting at the edge.
4. A **cloud control center (CCC)** performs threshold decryption of aggregates and trains / serves the hybrid TFT forecasting engine.
5. Outputs include short-term load forecasts, demand response signals, and secure key-management events.

## Dataset

Recommended source: UK-DALE dataset.
- Landing page: http://jack-kelly.com/data/
- Metadata: https://github.com/JackKelly/UK-DALE_metadata

## Quick start

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m src.train --config configs/experiment.yaml
```

## Research notes

- The UK-DALE April 2017 release records five houses, with whole-house and appliance-level power at 6-second intervals.
- Homes 1, 2, and 5 also include 16 kHz voltage/current data.
- This repository scaffold is designed for simulation-first experimentation: privacy modules are implemented as research prototypes and should be hardened before production deployment.
