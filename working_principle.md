
# Working Principle – RF Microwave Network Analyzer

## 1. Introduction
The RF Microwave Network Analyzer evaluates
the performance of two-port microwave networks
using scattering parameters (S-parameters).

## 2. Input Parameters
- Frequency in MHz
- S11: Input reflection coefficient in dB
- S21: Forward transmission coefficient in dB

## 3. Processing
The input measurements are read from a text file.
The program converts S11 into linear magnitude
and calculates the required RF parameters.

## 4. Mathematical Calculations

Reflection Coefficient:

|Gamma| = 10^(S11/20)

Return Loss:

RL = -S11

Voltage Standing Wave Ratio:

VSWR = (1 + |Gamma|) / (1 - |Gamma|)

Insertion Loss:

IL = -S21

Transmission Gain:

Gain = S21

## 5. Output
The calculated parameters are displayed in the
terminal and stored in a CSV result file.

## 6. Applications
- Microwave network analysis
- RF communication studies
- Antenna matching studies
- Transmission line performance studies
- Educational RF engineering projects
