
# RF Microwave Network Analyzer

## Description
RF Microwave Network Analyzer is a Python-based
project designed to analyze two-port microwave
networks using S-parameters (S11 and S21).

It calculates return loss, VSWR, insertion loss,
and transmission gain from frequency measurements.

## Features
- S-parameter analysis
- Return loss calculation
- VSWR calculation
- Insertion loss calculation
- Transmission gain calculation
- CSV result generation
- Automated unit testing

## Technologies Used
- Python 3
- CSV
- Mathematical computations
- Unittest

## Repository Structure
RF-Microwave-Network-Analyzer/
│
├── src/
│   ├── main.py
│   ├── algorithm.py
│   ├── utilities.py
│   └── project.py
│
├── tests/
│   └── test_project.py
│
├── data/
│   ├── sample_input.txt
│   └── sample_output.txt
│
├── docs/
│   └── working_principle.md
│
├── README.md
└── LICENSE

## Installation

Clone the repository:

```bash
git clone https://github.com/your-username/RF-Microwave-Network-Analyzer.git
```

Navigate to the project:

```bash
cd RF-Microwave-Network-Analyzer
```

## Execution

Run the program:

```bash
python src/main.py
```

To provide another input file:

```bash
python src/main.py data/sample_input.txt
```

## Run Tests

```bash
python -m unittest discover -s tests -v
```

## Input Parameters
- Frequency (MHz)
- S11 (dB)
- S21 (dB)

## Output Parameters
- Return Loss (dB)
- VSWR
- Insertion Loss (dB)
- Transmission Gain (dB)

## Applications
1. RF communication system analysis
2. Microwave network performance evaluation
3. Antenna impedance matching studies
4. Transmission line analysis
5. Engineering education and simulation

## Limitations
- Uses numerical input rather than live RF measurements.
- Supports basic two-port S11 and S21 analysis.
- Does not directly interface with physical network analyzers.
- Does not simulate complete electromagnetic fields.
- Assumes compatible reference impedance and measurement conditions.

## Applications 
- RF Communication Systems: Analyzes signal reflection and transmission characteristics in RF communication networks.
- Antenna Impedance Matching: Evaluates reflection coefficients and VSWR to study antenna matching performance.
- Microwave Circuit Analysis: Examines the performance of microwave components such as filters, amplifiers, and attenuators.
- Transmission Line Analysis: Evaluates signal transmission and reflection characteristics in microwave transmission lines.
- Engineering Education: Helps ECE students understand S-parameters, return loss, insertion loss, and VSWR through Python-based analysis.

## Scope
- The project focuses on analyzing two-port RF microwave networks using S-parameters (S11 and S21) to evaluate network performance across different operating frequencies.
-  It calculates return loss, VSWR, insertion loss, and transmission gain from input measurement data and generates structured results for educational analysis and RF engineering applications.

## Author
Sainath Reddy

## Language
Python Programming language

## Domain
Electronics and Communication Engineering(ECE)

## License
This project is licensed under the MIT License.
