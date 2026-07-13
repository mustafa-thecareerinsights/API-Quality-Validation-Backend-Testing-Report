
"""Sample pytest examples for backend API validation."""
from sample_api_server import app

def client():
    app.config.update(TESTING=True)
    return app.test_client()

def test_get_users_success():
    res = client().get('/api/users')
    assert res.status_code == 200
    assert res.get_json()['status'] == 'success'

def test_post_product_missing_name_returns_400():
    res = client().post('/api/products', json={'sku':'AB-1','price':10,'stock':5})
    assert res.status_code == 400
    assert 'name' in res.get_json()['message']

def test_duplicate_sku_returns_409():
    c = client()
    c.post('/api/products', json={'name':'Keyboard','sku':'KB-500','price':20,'stock':10})
    res = c.post('/api/products', json={'name':'Keyboard 2','sku':'KB-500','price':25,'stock':5})
    assert res.status_code == 409
