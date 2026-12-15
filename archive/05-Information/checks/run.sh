#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
g++ -O3 -std=c++17 -Wall -Wextra grid.cpp -o grid
./grid > grid.log
python3 bounds.py >> grid.log
python3 windows.py > windows.log
g++ -O3 -std=c++17 -Wall -Wextra short.cpp -o short
./short
g++ -O3 -std=c++17 -Wall -Wextra information.cpp -o info
./info 25 > info.log
python3 audit.py > audit.log
cat grid.log windows.log info.log audit.log
