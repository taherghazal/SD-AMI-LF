# Overall Architecture

## Layer 1: Smart meter layer
Smart meters and appliance monitors collect household and HVAC consumption traces from AMI streams derived from UK-DALE-style readings.

## Layer 2: Privacy engine
Each meter encrypts local power readings using lightweight homomorphic encryption. Secure multi-party computation supports protected aggregation, while threshold key shares are distributed to authorized decryption parties.

## Layer 3: Fog layer
Fog nodes perform resampling, smoothing, normalization, anomaly screening, and local feature extraction. They aggregate encrypted reports and can support partial edge forecasting to reduce bandwidth and cloud dependence.

## Layer 4: Cloud CCC
The cloud control center receives encrypted aggregates, verifies partial decryptions, reconstructs the aggregate using threshold decryption, and feeds the resulting secure time series into forecasting models.

## Layer 5: Forecasting and decision layer
A hybrid forecasting engine combines TFT with baseline statistical or recurrent modules. Outputs support short-term load forecasting, demand response, and secure key management.
