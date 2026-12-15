#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
python3 certificate.py > certificate.log
g++ -std=c++17 -Wall -Wextra -O3 experiment.cpp -o experiment
./experiment 24 >experiment.log
python3 audit.py >audit.log
cat certificate.log audit.log
