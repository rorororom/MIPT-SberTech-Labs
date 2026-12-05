import json
from io import BytesIO
from unittest.mock import Mock

from app.main import Handler


def get(path):
    handler = Mock(spec=Handler, path=path, wfile=BytesIO())
    Handler.do_GET(handler)
    return handler


def test_health():
    handler = get("/health")
    handler.send_response.assert_called_once_with(200)
    handler.send_header.assert_any_call("Content-Type", "application/json")
    assert json.loads(handler.wfile.getvalue()) == {"status": "UP"}


def test_home_page():
    handler = get("/")
    handler.send_response.assert_called_once_with(200)
    handler.send_header.assert_any_call("Content-Type", "text/html; charset=utf-8")
    assert "Приложение работает" in handler.wfile.getvalue().decode()


def test_unknown_path():
    handler = get("/missing")
    handler.send_error.assert_called_once_with(404)
