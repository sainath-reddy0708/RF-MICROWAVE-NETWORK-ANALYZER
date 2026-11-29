
import os
import sys

from project import display_project_info
from utilities import read_input, display_results, save_results
from algorithm import analyze_network


def main():

    display_project_info()

    base_dir = os.path.dirname(os.path.dirname(
        os.path.abspath(__file__)
    ))

    input_file = (
        sys.argv[1] if len(sys.argv) > 1
        else os.path.join(base_dir, "data", "sample_input.txt")
    )

    try:

        measurements = read_input(input_file)

        results = analyze_network(measurements)

        display_results(results)

        output_file = os.path.join(
            base_dir, "results", "analysis_results.csv"
        )

        os.makedirs(os.path.dirname(output_file), exist_ok=True)

        save_results(results, output_file)

        print("\nAnalysis completed successfully.")
        print("Results saved to:", output_file)

    except (ValueError, OSError) as error:

        print("Error:", error)


if __name__ == "__main__":
    main()
