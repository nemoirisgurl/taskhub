import pytest
from fastapi.testclient import TestClient
from sqlmodel import SQLModel, Session, create_engine, select
from sqlmodel.pool import StaticPool
from app.main import app
from app.database import get_session
from app.deps import _hits
from app.models import User

@pytest.fixture(name="session")
def session_fixture():
    engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    SQLModel.metadata.create_all(engine)
    with Session(engine) as session:
        yield session

@pytest.fixture(name="client")
def client_fixture(session: Session):
    _hits.clear()
    app.dependency_overrides[get_session] = lambda: session
    yield TestClient(app)
    app.dependency_overrides.clear()
    _hits.clear()

@pytest.fixture(name="admin_headers")
def admin_headers_fixture(client: TestClient, session: Session):
    email, password = "admin@example.com", "secret1234"
    client.post("/auth/register", json={"email": email, "password": password})

    admin = session.exec(select(User).where(User.email == email)).one()
    admin.role = "admin"
    session.add(admin)
    session.commit()

    r = client.post("/auth/login", data={"username": email, "password": password})
    return {"Authorization": f"Bearer {r.json()['access_token']}"}
    
@pytest.fixture(name="auth_headers")
def auth_headers_fixture(client: TestClient):
    email, password = "haha@email.com", "string123"
    
    r = client.post("/auth/register", json={"email": email, "password": password}) 
    assert r.status_code == 201, r.text
    
    r = client.post("/auth/login", data={"username": email, "password": password})
    assert r.status_code == 200, r.text

    return {"Authorization": f"Bearer {r.json()['access_token']}"}


    
