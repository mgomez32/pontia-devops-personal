# def create_account(client):
#     return client.post("/accounts", json={
#         "owner": "Ana Pérez",
#         "account_number": "ES987654321",
#         "initial_balance": "100.00",
#     }).json()

# def test_deposit_updates_balance_and_history(client):
#     account = create_account(client)
#     response = client.post(f"/accounts/{account['id']}/movements", json={
#         "movement_type": "deposit", "amount": "25.50", "description": "Ingreso"
#     })
#     assert response.status_code == 201
#     assert client.get(f"/accounts/{account['id']}").json()["balance"] == "125.50"
#     assert len(client.get(f"/accounts/{account['id']}/movements").json()) == 1

# def test_withdrawal_updates_balance(client):
#     account = create_account(client)
#     response = client.post(f"/accounts/{account['id']}/movements", json={
#         "movement_type": "withdrawal", "amount": "40.00"
#     })
#     assert response.status_code == 201
#     assert client.get(f"/accounts/{account['id']}").json()["balance"] == "60.00"

# def test_withdrawal_cannot_overdraw(client):
#     account = create_account(client)
#     response = client.post(f"/accounts/{account['id']}/movements", json={
#         "movement_type": "withdrawal", "amount": "100.01"
#     })
#     assert response.status_code == 409
#     assert client.get(f"/accounts/{account['id']}").json()["balance"] == "100.00"

# def test_movement_requires_positive_amount(client):
#     account = create_account(client)
#     response = client.post(f"/accounts/{account['id']}/movements", json={
#         "movement_type": "deposit", "amount": "0"
#     })
#     assert response.status_code == 422
