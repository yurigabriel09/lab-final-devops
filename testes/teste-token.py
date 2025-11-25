from app import app
import json

def test_jwt_protected_route():
    client = app.test_client()

    # Login para obter token
    login_response = client.post('/login')
    
    assert login_response.status_code == 200
    token = login_response.json["access_token"]

    # Acessar rota protegida com token
    protected_response = client.get(
        '/protected',
        headers={"Authorization": f"Bearer {token}"}
    )

    assert protected_response.status_code == 200
    assert protected_response.json["message"] == "Protected route"
