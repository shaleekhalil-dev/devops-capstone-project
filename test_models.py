from models import Account


def test_create_an_account():
    """يجب أن ينجح النظام في إنشاء حساب جديد"""
    Account.data = []  # تهيئة البيانات للاختبار
    account = Account(
        "Shalee Khalil", "shalee@example.com", "Palestine", "970599661819"
    )
    account.create()
    assert len(Account.all()) == 1
    assert Account.all()[0].name == "Shalee Khalil"


def test_find_an_account():
    """يجب أن ينجح النظام في العثور على حساب بواسطة المعرف ID"""
    account = Account("Test User", "test@example.com", "Location", "123456")
    account.create()
    found = Account.find(account.id)
    assert found is not None
    assert found.id == account.id
