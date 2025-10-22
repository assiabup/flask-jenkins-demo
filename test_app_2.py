from app import app

def test_about_route():
    tester = app.test_client()
    response = tester.get('/about')
    assert response.status_code == 200
    assert b"Jenkins" in response.data
