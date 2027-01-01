"""Test deserialization of embedded JSON strings."""

from uuid import UUID

from json_advanced import dumps, loads


def test_uuid_setting_in_nested_json_string() -> None:
    """Apply the same UUID setting to outer and embedded objects."""
    value = "12345678-1234-5678-1234-567812345678"
    data = dumps({"id": value, "inner": dumps({"id": value})})

    assert loads(data, deserialize_uuid=False) == {
        "id": value,
        "inner": {"id": value},
    }
    assert loads(data, deserialize_uuid=True) == {
        "id": UUID(value),
        "inner": {"id": UUID(value)},
    }
