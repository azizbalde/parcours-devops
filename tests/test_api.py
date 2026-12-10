import json
import threading
import urllib.error
import urllib.request
from http.server import HTTPServer

import pytest

from api.main import Handler


@pytest.fixture(scope="module")
def base_url():
    server = HTTPServer(("127.0.0.1", 0), Handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    yield f"http://127.0.0.1:{server.server_address[1]}"
    server.shutdown()


def get(url):
    with urllib.request.urlopen(url, timeout=5) as response:
        return response.status, json.load(response)


def test_health(base_url):
    status, body = get(f"{base_url}/health")
    assert status == 200
    assert body["status"] == "ok"


def test_items_list(base_url):
    status, body = get(f"{base_url}/items")
    assert status == 200
    assert isinstance(body, list)
    assert body[0]["id"] == 1


def test_inconnu_renvoie_404(base_url):
    with pytest.raises(urllib.error.HTTPError) as erreur:
        get(f"{base_url}/inconnu")
    assert erreur.value.code == 404
