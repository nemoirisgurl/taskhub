def test_admin_deletes_other_user_returns_204(client, auth_headers, admin_headers):
    other = client.post("/auth/register", json={"email": "bob@example.com", "password": "secret1234"}).json()
    r = client.delete(f"/admin/users/{other['id']}", headers=admin_headers)
    assert r.status_code == 204

def test_non_admin_returns_403(client, auth_headers):
    r = client.delete("/admin/users/2", headers=auth_headers)
    assert r.status_code == 403

def test_no_token_returns_401(client):
    assert client.delete("/admin/users/2").status_code == 401

def test_admin_delete_missing_user_returns_404(client, admin_headers):
    assert client.delete("/admin/users/9999", headers=admin_headers).status_code == 404