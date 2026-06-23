"""Test function serialization."""

import pytest

from json_advanced.json_encoder import dumps


def test_function_serialization() -> None:
    """Test function serialization."""

    def test_func() -> None:
        pass

    data = {"func": test_func}
    with (
        pytest.warns(
            UserWarning, match="Attempting to serialize function/coroutine.*"
        ),
        pytest.raises(
            ValueError,
            match="Attempting to serialize function/coroutine.*",  # noqa: RUF043
        ),
    ):
        dumps(data)


@pytest.mark.asyncio
async def test_coroutine_serialization() -> None:
    """Test coroutine serialization."""

    async def test_coro() -> None:
        pass

    coro = test_coro()
    try:
        data = {"coro": coro}
        with (
            pytest.warns(
                UserWarning,
                match="Attempting to serialize function/coroutine.*",
            ),
            pytest.raises(
                ValueError,
                match="Attempting to serialize function/coroutine.*",  # noqa: RUF043
            ),
        ):
            dumps(data)
    finally:
        await coro  # Clean up the coroutine
