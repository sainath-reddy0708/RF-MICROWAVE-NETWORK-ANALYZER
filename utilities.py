
import csv


def read_input(filename):

    measurements = []

    with open(filename, "r") as file:
        for line in file:

            line = line.strip()

            if not line or line.startswith("#"):
                continue

            parts = line.split(",")

            if len(parts) != 3:
                raise ValueError(
                    "Each row must contain frequency, S11, S21"
                )

            frequency, s11, s21 = map(float, parts)

            if frequency <= 0:
                raise ValueError("Frequency must be positive.")

            measurements.append(
                (frequency, s11, s21)
            )

    if not measurements:
        raise ValueError("No measurement data found.")

    return measurements


def display_results(results):

    print("\nRF MICROWAVE NETWORK ANALYSIS")
    print("-" * 95)

    print(
        f"{'Freq(MHz)':<12}"
        f"{'S11(dB)':<12}"
        f"{'S21(dB)':<12}"
        f"{'Return Loss':<14}"
        f"{'VSWR':<12}"
        f"{'Insertion Loss':<16}"
        f"{'Gain(dB)':<10}"
    )

    print("-" * 95)

    for item in results:

        print(
            f"{item['frequency']:<12.2f}"
            f"{item['s11']:<12.2f}"
            f"{item['s21']:<12.2f}"
            f"{item['return_loss']:<14.2f}"
            f"{item['vswr']:<12.3f}"
            f"{item['insertion_loss']:<16.2f}"
            f"{item['transmission_gain']:<10.2f}"
        )


def save_results(results, filename):

    fields = [
        "frequency",
        "s11",
        "s21",
        "return_loss",
        "vswr",
        "insertion_loss",
        "transmission_gain"
    ]

    with open(filename, "w", newline="") as file:

        writer = csv.DictWriter(
            file, fieldnames=fields
        )

        writer.writeheader()
        writer.writerows(results)
