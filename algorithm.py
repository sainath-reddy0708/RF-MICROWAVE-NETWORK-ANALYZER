
import math


def calculate_rf_parameters(s11_db, s21_db):

    if s11_db > 0:
        raise ValueError("S11 must be zero or negative.")

    # Convert S11 from dB to linear magnitude
    reflection_coefficient = 10 ** (s11_db / 20)

    # Calculate return loss
    return_loss = -s11_db

    # Calculate VSWR
    if reflection_coefficient >= 1:
        vswr = float("inf")
    else:
        vswr = (
            (1 + reflection_coefficient) /
            (1 - reflection_coefficient)
        )

    # Calculate insertion loss
    insertion_loss = -s21_db

    # Transmission gain
    transmission_gain = s21_db

    return {
        "return_loss": return_loss,
        "vswr": vswr,
        "insertion_loss": insertion_loss,
        "transmission_gain": transmission_gain
    }


def analyze_network(measurements):

    results = []

    for frequency, s11_db, s21_db in measurements:

        parameters = calculate_rf_parameters(
            s11_db, s21_db
        )

        results.append({
            "frequency": frequency,
            "s11": s11_db,
            "s21": s21_db,
            **parameters
        })

    return results
