"""Create a local account with a specific role.

Never commit or share the password. Run against the same DATABASE_URL the API
uses (SQLite default for native development, PostgreSQL in Docker Compose):

    backend/.venv/bin/python backend/scripts/create_staff.py \
        --username ada --role admin --display-name "Ada"

The password is read from a prompt if --password is omitted.
"""

from __future__ import annotations

import argparse
import getpass
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from sqlalchemy import select  # noqa: E402

from app.config import Settings  # noqa: E402
from app.db.base import Base  # noqa: E402
from app.db.models import User  # noqa: E402
from app.db.session import build_engine  # noqa: E402
from app.services.security import hash_password  # noqa: E402


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--username", required=True)
    parser.add_argument("--password")
    parser.add_argument("--display-name")
    parser.add_argument(
        "--role", required=True, choices=["reporter", "researcher", "admin"]
    )
    args = parser.parse_args()

    password = args.password or getpass.getpass("Password (min 8 chars): ")
    if len(password) < 8:
        print("Password must be at least 8 characters.", file=sys.stderr)
        return 2

    settings = Settings()
    engine = build_engine(settings.database_url)
    Base.metadata.create_all(engine)

    from sqlalchemy.orm import sessionmaker

    Session = sessionmaker(bind=engine, expire_on_commit=False)
    with Session() as session:
        existing = session.scalar(select(User).where(User.username == args.username))
        if existing is not None:
            print(f"User {args.username!r} already exists.", file=sys.stderr)
            return 1
        session.add(
            User(
                username=args.username,
                password_hash=hash_password(password),
                display_name=(args.display_name or "").strip() or None,
                role=args.role,
                is_active=True,
            )
        )
        session.commit()

    print(f"Created {args.role} account {args.username!r}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
