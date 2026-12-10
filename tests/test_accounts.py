def create_account(client, **overrides):
    data = {
        "owner": "Ana Pérez",
        "account_number": "ES123456789",
        "currency": "EUR",
        "initial_balance": "100.00",
    }
    data.update(overrides)
    return client.post("/accounts", json=data)

def test_create_and_get_account(client):
    response = create_account(client)
    assert response.status_code == 201
    account = response.json()
    assert account["owner"] == "Ana Pérez"
    assert account["balance"] == "100.00"
    assert client.get(f"/accounts/{account['id']}").status_code == 200

def test_duplicate_account_number_returns_conflict(client):
    assert create_account(client).status_code == 201
    response = create_account(client, owner="Luis")
    assert response.status_code == 409

def test_list_and_update_account(client):
    account = create_account(client).json()
    assert len(client.get("/accounts").json()) == 1
    response = client.patch(f"/accounts/{account['id']}", json={"owner": "Ana García"})
    assert response.status_code == 200
    assert response.json()["owner"] == "Ana García"

def test_delete_account(client):
    account = create_account(client).json()
    response = client.delete(f"/accounts/{account['id']}")
    assert response.status_code == 204
    assert client.get(f"/accounts/{account['id']}").status_code == 404

def test_missing_account_returns_404(client):
    assert client.get("/accounts/999").status_code == 404
