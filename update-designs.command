#!/bin/bash
cd "$(dirname "$0")"
python3 build-list.py || echo "[LỖI] Cần cài Python 3."
read -n 1 -s -r -p "Nhấn phím bất kỳ để đóng..."
