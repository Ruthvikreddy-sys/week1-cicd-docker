from app.main import create_app

client = create_app().test_client()


def test_health():
    r = client.get("/health")
    assert r.status_code == 200 and r.get_json() == {"status": "ok"}


def test_greet():
    assert client.get("/api/greet?name=Aashish").get_json()["greeting"] == "Hello, Aashish!"

def test_version():
    assert client.get("/version").status_code==200