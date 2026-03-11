import pytest


@pytest.mark.asyncio
async def test_create_case_success(client, auth_headers):
    payload = {
        "title": "Test Legal Case",
        "client_name": "John Doe",
        "case_type": "civil",
        "description": "Detailed description for testing a civil case",
    }
    response = await client.post(
        "/api/v1/cases", json=payload, headers=auth_headers
    )
    assert response.status_code == 200
    data = response.json()
    assert data["success"] is True
    assert "case_number" in data["data"]
    assert data["data"]["status"] == "open"


@pytest.mark.asyncio
async def test_create_case_attorney_success(client, attorney_headers):
    payload = {
        "title": "Attorney Created Case",
        "client_name": "Jane Smith",
        "case_type": "criminal",
        "description": "A criminal defense case created by attorney",
    }
    response = await client.post(
        "/api/v1/cases", json=payload, headers=attorney_headers
    )
    assert response.status_code == 200
    data = response.json()
    assert data["success"] is True


@pytest.mark.asyncio
async def test_create_case_paralegal_forbidden(client, paralegal_headers):
    payload = {
        "title": "Paralegal Attempt",
        "client_name": "Should Fail",
        "case_type": "civil",
        "description": "Paralegal should not be able to create cases",
    }
    response = await client.post(
        "/api/v1/cases", json=payload, headers=paralegal_headers
    )
    assert response.status_code == 403
    data = response.json()
    assert data["success"] is False
    assert data["error_code"] == "FORBIDDEN"


@pytest.mark.asyncio
async def test_create_case_missing_title(client, auth_headers):
    payload = {"client_name": "John Doe", "case_type": "civil"}
    response = await client.post(
        "/api/v1/cases", json=payload, headers=auth_headers
    )
    assert response.status_code == 422


@pytest.mark.asyncio
async def test_list_cases_success(client, auth_headers):
    response = await client.get("/api/v1/cases", headers=auth_headers)
    assert response.status_code == 200
    data = response.json()
    assert data["success"] is True
    assert "pagination" in data


@pytest.mark.asyncio
async def test_list_cases_with_filter(client, auth_headers):
    response = await client.get(
        "/api/v1/cases?status=open&case_type=civil", headers=auth_headers
    )
    assert response.status_code == 200
    data = response.json()
    assert data["success"] is True


@pytest.mark.asyncio
async def test_get_case_not_found(client, auth_headers):
    response = await client.get(
        "/api/v1/cases/000000000000000000000000", headers=auth_headers
    )
    assert response.status_code == 404
    data = response.json()
    assert data["success"] is False
    assert data["error_code"] == "RESOURCE_NOT_FOUND"


@pytest.mark.asyncio
async def test_get_case_success(client, auth_headers, sample_case):
    case_id = str(sample_case["_id"])
    response = await client.get(
        f"/api/v1/cases/{case_id}", headers=auth_headers
    )
    assert response.status_code == 200
    data = response.json()
    assert data["success"] is True
    assert data["data"]["case_number"] == sample_case["case_number"]


@pytest.mark.asyncio
async def test_stub_documents_upload_returns_501(client, auth_headers):
    response = await client.post(
        "/api/v1/cases/fakeid/documents", headers=auth_headers
    )
    assert response.status_code == 501


@pytest.mark.asyncio
async def test_stub_audit_trail_returns_501(client, auth_headers):
    response = await client.get(
        "/api/v1/cases/fakeid/audit-trail", headers=auth_headers
    )
    assert response.status_code == 501


@pytest.mark.asyncio
async def test_unauthenticated_request_returns_error(client):
    response = await client.get("/api/v1/cases")
    assert response.status_code in [403, 422]
