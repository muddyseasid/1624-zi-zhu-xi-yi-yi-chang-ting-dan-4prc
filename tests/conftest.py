from pathlib import Path
import pytest

from washtriage.settings import SAMPLE_NAME
from washtriage.fault_confirmations.contracts import Windows
from washtriage.wash_sessions.service import inspect_feed
from washtriage.process import prepare_batch


@pytest.fixture(scope='session')
def source_bytes() -> bytes:
    root = Path(__file__).resolve().parent.parent
    return (root/'sample_data'/SAMPLE_NAME).read_bytes()


@pytest.fixture(scope='session')
def source(source_bytes):
    return inspect_feed(source_bytes)


@pytest.fixture(scope='session')
def prepared(source_bytes):
    return prepare_batch(source_bytes,Windows())
