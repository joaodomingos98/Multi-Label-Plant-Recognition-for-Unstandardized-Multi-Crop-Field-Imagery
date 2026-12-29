#!/usr/bin/env bash
set -euo pipefail

export LABEL_STUDIO_PORT="${PORT:-8080}"

if [ -n "${DATABASE_URL:-}" ]; then
  eval "$(python3 - <<'PY'
import os
import shlex
import urllib.parse

u = urllib.parse.urlparse(os.environ["DATABASE_URL"])
values = {
    "DJANGO_DB": "default",
    "POSTGRE_HOST": u.hostname or "",
    "POSTGRE_PORT": str(u.port or 5432),
    "POSTGRE_USER": u.username or "",
    "POSTGRE_PASSWORD": u.password or "",
    "POSTGRE_NAME": u.path.lstrip("/"),
}
for key, value in values.items():
    print(f"export {key}={shlex.quote(value)}")
PY
)"
fi

args=(start --port "${LABEL_STUDIO_PORT}")
if [ -n "${LABEL_STUDIO_HOST:-}" ]; then
  args+=(--host "${LABEL_STUDIO_HOST}")
fi

exec label-studio "${args[@]}"
