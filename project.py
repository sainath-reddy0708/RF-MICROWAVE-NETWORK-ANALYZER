
PROJECT_NAME = "RF Microwave Network Analyzer"
VERSION = "1.0.0"

PARAMETERS = [
    "Frequency (MHz)",
    "S11 (dB)",
    "S21 (dB)",
    "Return Loss (dB)",
    "VSWR",
    "Insertion Loss (dB)",
    "Transmission Gain (dB)"
]


def display_project_info():
    print("=" * 55)
    print(PROJECT_NAME)
    print("Version:", VERSION)
    print("Two-Port RF Network Analysis")
    print("=" * 55)
