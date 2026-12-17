#!/bin/bash
set -e
cd "$(dirname "$0")/.."
OUTPUT_DIR=$(mktemp -d)
trap 'rm -rf "$OUTPUT_DIR"' EXIT
docker run --rm \
   -v "$OUTPUT_DIR:/output" \
   batch-calculator:1.0 \
   python3 batch_runner.py smoke/smoke_test.csv /output/actual.csv

if diff -u --strip-trailing-cr smoke/expected_smoke.csv "$OUTPUT_DIR/actual.csv"; then
    echo "Smoke test passed"
else
    echo "Smoke test failed"
    exit 1
fi

