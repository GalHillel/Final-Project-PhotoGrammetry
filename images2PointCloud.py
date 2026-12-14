import argparse
import os
from pathlib import Path
import subprocess
import sys
import time


def run_meshroom(input_folder, output_folder, meshroom=None):
    executable = meshroom or os.environ.get("MESHROOM_BATCH") or "meshroom_batch"
    command = [executable, "--input", str(input_folder), "--output", str(output_folder)]

    try:
        Path(output_folder).mkdir(parents=True, exist_ok=True)
    except OSError as error:
        print(f"Could not prepare the output directory: {error}", file=sys.stderr)
        return 1

    print("Starting Meshroom processing...", flush=True)
    start = time.monotonic()
    try:
        # Inherit both output streams: no shell and no undrained stderr pipe.
        result = subprocess.run(command, check=False)
    except FileNotFoundError:
        print(
            f"Meshroom executable not found: {executable!r}. "
            "Use --meshroom, set MESHROOM_BATCH, or put meshroom_batch on PATH.",
            file=sys.stderr,
        )
        return 127
    except OSError as error:
        print(f"Could not start Meshroom: {error}", file=sys.stderr)
        return 126
    except KeyboardInterrupt:
        print("Meshroom processing interrupted.", file=sys.stderr)
        return 130

    if result.returncode != 0:
        print(f"Meshroom exited with status {result.returncode}.", file=sys.stderr)
        return result.returncode if result.returncode > 0 else 128 - result.returncode

    print(f"Meshroom processing completed in {time.monotonic() - start:.2f} seconds.")
    return 0


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Process images with Meshroom to generate a point cloud."
    )
    parser.add_argument("input_folder", help="Directory containing the input images.")
    parser.add_argument("output_folder", help="Directory for the Meshroom output.")
    parser.add_argument(
        "--meshroom",
        metavar="EXECUTABLE",
        help="Meshroom batch executable (default: MESHROOM_BATCH, then meshroom_batch on PATH).",
    )
    args = parser.parse_args(argv)
    return run_meshroom(args.input_folder, args.output_folder, args.meshroom)


if __name__ == "__main__":
    sys.exit(main())
