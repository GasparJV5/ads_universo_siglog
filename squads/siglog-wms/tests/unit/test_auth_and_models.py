import psycopg
from fastapi.testclient import TestClient
from main import app
from src.api.auth import _hasher


class FakeCursor:
    def __init__(self, rows):
        self._rows = list(rows)

    def fetchone(self):
        return self._rows.pop(0) if self._rows else None


class FakeConn:
    def __init__(self, rows=None):
        self._rows = list(rows or [])

    def __enter__(self):
        return self

    def __exit__(self, *args):
        return False

    def execute(self, sql, params=None):
        return FakeCursor([self._rows.pop(0)] if self._rows else [])


def test_auth_and_models(monkeypatch):
    monkeypatch.setenv("DATABASE_URL", "postgresql://u:p@localhost/db")
    from src.infrastructure import models  # noqa: F401
    from src.infrastructure.postgres import store  # noqa: F401

    monkeypatch.delenv("JWT_SECRET", raising=False)
    with TestClient(app) as c:
        assert (
            c.post(
                "/api/v1/auth/login", json={"email": "a@b.com", "senha": "12345678"}
            ).status_code
            == 500
        )
    monkeypatch.setenv("JWT_SECRET", "segredo-super-seguro-32-bytes-minimo!")
    monkeypatch.setattr(psycopg, "connect", lambda url: FakeConn(rows=[None]))
    with TestClient(app) as c:
        assert (
            c.post(
                "/api/v1/auth/login",
                json={"email": "nao@existe.com", "senha": "12345678"},
            ).status_code
            == 401
        )
    h = _hasher.hash("senhaCorreta123")
    row = ("u1", "Admin", "admin@wms.com", h, "ATIVO", "e1", "ATIVA", "Administrador")
    monkeypatch.setattr(psycopg, "connect", lambda url: FakeConn(rows=[row]))
    with TestClient(app) as c:
        assert (
            c.post(
                "/api/v1/auth/login",
                json={"email": "admin@wms.com", "senha": "senhaCorreta123"},
            ).status_code
            == 200
        )
    monkeypatch.setattr(psycopg, "connect", lambda url: FakeConn(rows=[(0,)]))
    with TestClient(app) as c:
        assert c.get("/api/v1/auth/status").status_code == 200
    monkeypatch.setattr(
        psycopg,
        "connect",
        lambda url: FakeConn(rows=[("emp-1",), None, ("perf-1",), None]),
    )
    with TestClient(app) as c:
        assert (
            c.post(
                "/api/v1/auth/registrar",
                json={
                    "razao_social": "Log SA",
                    "cnpj": "12345678000199",
                    "nome": "Vinicius",
                    "email": "v@wms.com",
                    "senha": "SenhaForte123",
                },
            ).status_code
            == 201
        )
