FROM ghcr.io/astral-sh/uv:python3.13-bookworm-slim

# uv に .venv を作らせず、システム Python に直接インストールさせる設定
ENV UV_PROJECT_ENVIRONMENT="/usr/local/"
ENV UV_SYSTEM_PYTHON=1
ENV UV_LINK_MODE=copy
ENV UV_CACHE_DIR=/root/.cache/uv

WORKDIR /app

# 依存リスト(レシピ)だけ先にコピー → レイヤーキャッシュを効かせる
COPY pyproject.toml uv.lock ./
RUN uv sync --frozen

# アプリ本体をコピー
COPY . .

# 依存解決が毎回の起動で走るのを"--no-sync"で止める。（ビルドしなおすと依存の変更が反映される）
CMD ["uv", "run", "fastapi", "dev", "main.py", "--host", "0.0.0.0"]