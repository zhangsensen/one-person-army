#!/usr/bin/env bash
# 跑一轮：把队列里的活全干完，然后发结果
set -euo pipefail
cd "$(dirname "$0")"

for _ in $(seq 1 50); do
    out=$(python3 worker.py)
    echo "$out"
    case "$out" in
        *"没有待处理的单"*) break ;;
    esac
done

python3 notify.py
