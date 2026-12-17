#!/bin/zsh
# 더블 클릭하면 뷰어 연결 프로그램을 켜고 브라우저에서 뷰어를 연다. 이 창을 닫으면 꺼진다.
cd "$(dirname "$0")"
export PATH="$HOME/.local/bin:/opt/homebrew/bin:/usr/local/bin:$PATH"
(sleep 1; open "http://127.0.0.1:8791") &
python3 scripts/30_viewer_server.py
