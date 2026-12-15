#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")"
python3 paths.py >paths.log
g++ -std=c++17 -O3 -Wall -Wextra inverse.cpp -o audit
./audit 13 >audit.log
python3 cuts.py
python3 cost.py --full >cost.log
cat cost.log
