from flask import Flask, jsonify, request, abort
from models import Account


app = Flask(__name__)


# 1. إنشاء حساب (POST)
@app.route('/accounts', methods=['POST'])
def create_accounts():
    data = request.get_json()
    account = Account(
        data['name'], data['email'], data['address'], data['phone_number']
    )
    account.create()
    return jsonify({'id': account.id, 'name': account.name}), 201


# 2. عرض جميع الحسابات (GET)
@app.route('/accounts', methods=['GET'])
def list_accounts():
    accounts = Account.all()
    results = [{'id': a.id, 'name': a.name} for a in accounts]
    return jsonify(results), 200


# 3. قراءة حساب محدد (GET)
@app.route('/accounts/<int:account_id>', methods=['GET'])
def get_accounts(account_id):
    account = Account.find(account_id)
    if not account:
        abort(404, f"Account with id [{account_id}] could not be found.")
    return jsonify({
        'id': account.id,
        'name': account.name,
        'email': account.email,
        'address': account.address,
        'phone_number': account.phone_number
    }), 200


# 4. تحديث حساب (PUT)
@app.route('/accounts/<int:account_id>', methods=['PUT'])
def update_accounts(account_id):
    """Updates an account"""
    account = Account.find(account_id)
    if not account:
        abort(404, f"Account with id [{account_id}] could not be found.")
    data = request.get_json()
    account.name = data.get('name', account.name)
    account.email = data.get('email', account.email)
    account.address = data.get('address', account.address)
    account.phone_number = data.get('phone_number', account.phone_number)
    return jsonify({'id': account.id, 'name': account.name}), 200


# 5. حذف حساب (DELETE)
@app.route('/accounts/<int:account_id>', methods=['DELETE'])
def delete_accounts(account_id):
    """Deletes an account"""
    account = Account.find(account_id)
    if account:
        Account.data.remove(account)
    return '', 204


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)
