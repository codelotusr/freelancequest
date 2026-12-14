"""Create local settings once, without printing secrets."""
import os
from pathlib import Path
import secrets

backend = Path(__file__).resolve().parents[1] / "backend"
target = backend / ".env"
template = (backend / ".env.example").read_text(encoding="utf-8")
content = template.replace("CHANGE_DB_PASSWORD", secrets.token_hex(24)).replace(
    "CHANGE_DJANGO_SECRET", secrets.token_hex(48)
)
try:
    fd = os.open(target, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
except FileExistsError:
    raise SystemExit("Keeping existing backend/.env unchanged.")
with os.fdopen(fd, "w", encoding="utf-8") as settings:
    settings.write(content)
print("Created backend/.env for local development.")
