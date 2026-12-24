def test_me_returns_current_user(client, auth_headers):
    r = client.get("/auth/me", headers=auth_headers) 
    assert r.status_code == 200                          
    assert r.json()["email"] == "haha@email.com"


def test_me_without_token_returns_401(client):
    assert client.get("/auth/me").status_code == 401