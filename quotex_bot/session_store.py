from __future__ import annotations

import json
import os
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Optional

import keyring
from keyring.errors import KeyringError
from platformdirs import user_config_dir

SERVICE_NAME = "pyquotex-trading-bot"


@dataclass(slots=True)
class LoginSession:
    email: str
    session_payload: str


class SessionStore:
    """Persist reusable session data with private file permissions.

    Credentials are kept in the OS keyring when available. Session payloads are
    stored separately so subsequent launches can reconnect without asking for a
    password unless the broker rejects the saved session.
    """

    def __init__(self, app_name: str = SERVICE_NAME) -> None:
        self.config_dir = Path(user_config_dir(app_name, appauthor=False))
        self.config_dir.mkdir(mode=0o700, parents=True, exist_ok=True)
        self.session_file = self.config_dir / "session.json"

    def load_session(self) -> Optional[LoginSession]:
        if not self.session_file.exists():
            return None
        data = json.loads(self.session_file.read_text(encoding="utf-8"))
        return LoginSession(email=data["email"], session_payload=data["session_payload"])

    def save_session(self, session: LoginSession) -> None:
        self.session_file.write_text(json.dumps(asdict(session), indent=2), encoding="utf-8")
        os.chmod(self.session_file, 0o600)

    def clear_session(self) -> None:
        self.session_file.unlink(missing_ok=True)

    def save_password(self, email: str, password: str) -> None:
        try:
            keyring.set_password(SERVICE_NAME, email, password)
        except KeyringError:
            # Some headless environments do not provide an OS keyring. The
            # reusable broker session is still saved, but the raw password is not.
            return

    def load_password(self, email: str) -> Optional[str]:
        try:
            return keyring.get_password(SERVICE_NAME, email)
        except KeyringError:
            return None
