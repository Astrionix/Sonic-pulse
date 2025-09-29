from fastapi.testclient import TestClient
from simple_server import app

def test_health():
    client = TestClient(app)
    resp = client.get('/api/health')
    print('status_code=', resp.status_code)
    print('body=', resp.json())

if __name__ == '__main__':
    test_health()
from fastapi.testclient import TestClient
from simple_server import app

client = TestClient(app)

def test_health():
    r = client.get('/api/health')
    print('health:', r.status_code, r.json())

if __name__ == '__main__':
    test_health()
