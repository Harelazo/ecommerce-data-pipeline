from pathlib import Path

import pytest


@pytest.fixture
def isolated_working_directory(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> Path:
    monkeypatch.chdir(tmp_path)

    return tmp_path