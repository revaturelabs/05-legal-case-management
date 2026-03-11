import pytest
import pytest_asyncio
import time
from httpx import AsyncClient, ASGITransport
from motor.motor_asyncio import AsyncIOMotorClient
import bcrypt
from datetime import datetime, timezone
from app.main import app
from app.database import get_db
from app.utils.auth import create_access_token

TEST_MONGO_URI = "mongodb://localhost:27017"
TEST_DB_NAME = "legal_case_management_test_db"

_ts = str(int(time.time() * 1000))


def _hash_password(plain: str) -> str:
    return bcrypt.hashpw(plain.encode("utf-8"), bcrypt.gensalt(rounds=12)).decode("utf-8")


@pytest_asyncio.fixture
async def test_db():
    client = AsyncIOMotorClient(TEST_MONGO_URI)
    db = client[TEST_DB_NAME]
    await db.users.drop()
    await db.cases.drop()
    yield db
    await db.users.drop()
    await db.cases.drop()
    client.close()


@pytest_asyncio.fixture
async def admin_user(test_db):
    now = datetime.now(timezone.utc)
    user_doc = {
        "name": "Test Admin",
        "email": f"testadmin_{_ts}@test.com",
        "password": _hash_password("Admin@123"),
        "role": "admin",
        "created_at": now,
        "updated_at": now,
    }
    result = await test_db.users.insert_one(user_doc)
    user_doc["_id"] = result.inserted_id
    return user_doc


@pytest_asyncio.fixture
async def attorney_user(test_db):
    now = datetime.now(timezone.utc)
    user_doc = {
        "name": "Test Attorney",
        "email": f"testattorney_{_ts}@test.com",
        "password": _hash_password("Attorney@123"),
        "role": "attorney",
        "created_at": now,
        "updated_at": now,
    }
    result = await test_db.users.insert_one(user_doc)
    user_doc["_id"] = result.inserted_id
    return user_doc


@pytest_asyncio.fixture
async def paralegal_user(test_db):
    now = datetime.now(timezone.utc)
    user_doc = {
        "name": "Test Paralegal",
        "email": f"testparalegal_{_ts}@test.com",
        "password": _hash_password("Paralegal@123"),
        "role": "paralegal",
        "created_at": now,
        "updated_at": now,
    }
    result = await test_db.users.insert_one(user_doc)
    user_doc["_id"] = result.inserted_id
    return user_doc


@pytest_asyncio.fixture
async def auth_headers(admin_user):
    token = create_access_token(
        {"sub": str(admin_user["_id"]), "role": admin_user["role"]}
    )
    return {"Authorization": f"Bearer {token}"}


@pytest_asyncio.fixture
async def attorney_headers(attorney_user):
    token = create_access_token(
        {"sub": str(attorney_user["_id"]), "role": attorney_user["role"]}
    )
    return {"Authorization": f"Bearer {token}"}


@pytest_asyncio.fixture
async def paralegal_headers(paralegal_user):
    token = create_access_token(
        {"sub": str(paralegal_user["_id"]), "role": paralegal_user["role"]}
    )
    return {"Authorization": f"Bearer {token}"}


@pytest_asyncio.fixture
async def client(test_db):
    async def override_get_db():
        return test_db

    app.dependency_overrides[get_db] = override_get_db
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        yield ac
    app.dependency_overrides.clear()


@pytest_asyncio.fixture
async def sample_case(test_db, admin_user):
    now = datetime.now(timezone.utc)
    case_number = f"CASE-TEST-{_ts}"
    case = {
        "case_number": case_number,
        "title": "Sample Test Case",
        "client_name": "Test Client",
        "case_type": "civil",
        "description": "This is a test case for unit tests.",
        "assigned_attorney": "Test Attorney",
        "status": "open",
        "filing_date": "2026-03-01",
        "created_by": str(admin_user["_id"]),
        "created_by_name": "Test Admin",
        "version": 1,
        "created_at": now,
        "updated_at": now,
    }
    result = await test_db.cases.insert_one(case)
    case["_id"] = result.inserted_id
    return case
