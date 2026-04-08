#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")"

PYTHON_BIN="${PYTHON_BIN:-python3}"
if ! command -v "$PYTHON_BIN" >/dev/null 2>&1; then
    if command -v python >/dev/null 2>&1; then
        PYTHON_BIN="python"
    else
        echo "Error: python3 或 python 都没找到，请先安装 Python。" >&2
        exit 1
    fi
fi

HOST="${HOST:-127.0.0.1}"
PORT="${PORT:-8000}"

echo "启动图片查看器..."
echo "默认尝试地址: http://${HOST}:${PORT}"
echo "如果端口被占用，程序会自动切换到下一个可用端口"
echo "按 Ctrl+C 可以停止服务"

exec "$PYTHON_BIN" back.py
