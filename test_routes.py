import pytest
from app import app


@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client


def test_list_accounts(client):
    """يجب أن يعيد قائمة الحسابات بنجاح"""
    resp = client.get('/accounts')
    assert resp.status_code == 200
    assert isinstance(resp.get_json(), list)


def test_create_account(client):
    """يجب أن ينجح في إنشاء حساب جديد عبر الـ API"""
    new_account = {
        "name": "Shalee Test",
        "email": "test@shalee.com",
        "address": "Ramallah",
        "phone_number": "0599000000"
    }
    resp = client.post('/accounts', json=new_account)
    assert resp.status_code == 201
    data = resp.get_json()
    assert data["name"] == "Shalee Test"


def test_get_account_not_found(client):
    """يجب أن يعيد 404 إذا كان الحساب غير موجود"""
    resp = client.get('/accounts/999')
    assert resp.status_code == 404
