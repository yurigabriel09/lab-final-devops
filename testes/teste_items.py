from app import app

def test_get_items():
    client = app.test_client()
    response = client.get('/items')
    
    assert response.status_code == 200
    assert "items" in response.json
    assert isinstance(response.json["items"], list)
