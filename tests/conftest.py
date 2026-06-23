"""Test data fixtures."""
from datetime import date, datetime
from io import BytesIO
from pathlib import Path
from uuid import uuid4

import pytest


@pytest.fixture
def sample_data() -> dict:
    """Test sample data."""
    return {
        "str": "string",
        "int": 1,
        "float": 1.0,
        "bool": True,
        "none": None,
    }


@pytest.fixture
def binary_data() -> dict:
    """Test binary data."""
    return {
        "binary": bytes([1, 2, 3]),
        "bytesio": BytesIO(b"test data"),
    }


@pytest.fixture
def image_data() -> dict:
    """Test image data."""
    try:
        from PIL import Image  # type: ignore

        return {
            "image": Image.new("RGB", (100, 100), color="red"),
        }
    except ImportError:
        return {}


@pytest.fixture
def datetime_data() -> dict:
    """Test datetime data."""
    return {
        "datetime": datetime.now(),
        "date": date.today(),
        "time": datetime.now().time(),
    }


@pytest.fixture
def uuid_data() -> dict:
    """Test UUID data."""
    return {
        "uuid": uuid4(),
    }


@pytest.fixture
def path_data() -> dict:
    """Test path data."""
    import tempfile

    with tempfile.TemporaryDirectory() as tmp_dir:
        return {
            "path": Path(tmp_dir),
        }
