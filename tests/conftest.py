from datetime import date, datetime
from io import BytesIO
from pathlib import Path
from uuid import uuid4

import pytest


@pytest.fixture
def sample_data() -> dict:
    return {
        "str": "string",
        "int": 1,
        "float": 1.0,
        "bool": True,
        "none": None,
    }


@pytest.fixture
def binary_data() -> dict:
    return {
        "binary": bytes([1, 2, 3]),
        "bytesio": BytesIO(b"test data"),
    }


@pytest.fixture
def image_data() -> dict:
    try:
        from PIL import Image  # type: ignore

        return {
            "image": Image.new("RGB", (100, 100), color="red"),
        }
    except ImportError:
        return {}


@pytest.fixture
def datetime_data() -> dict:
    return {
        "datetime": datetime.now(),
        "date": date.today(),
        "time": datetime.now().time(),
    }


@pytest.fixture
def uuid_data() -> dict:
    return {
        "uuid": uuid4(),
    }


@pytest.fixture
def path_data() -> dict:
    return {
        "path": Path("/tmp/test"),
    }
