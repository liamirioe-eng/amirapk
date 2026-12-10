import pytest

from amirapk import Client, APIError


def test_client_init():
    c = Client("TEST_TOKEN")
    assert c is not None
    c.close()


def test_api_error_str():
    err = APIError(400, "Bad Request")
    assert str(err) == "[400] Bad Request"
