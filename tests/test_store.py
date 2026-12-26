import secrets
import pytest

import store_settings


def test_missing_config(monkeypatch):
    monkeypatch.delenv('BOT_TOKEN', raising=False)
    monkeypatch.delattr(store_settings.config, 'BOT_TOKEN', raising=False)
    monkeypatch.delenv('FLASK_SECRET_KEY', raising=False)
    with pytest.raises(SystemExit):
        store_settings.require_bot()
    with pytest.raises(SystemExit):
        store_settings.require_session()


@pytest.fixture(scope='module')
def panel(tmp_path_factory):
    with pytest.MonkeyPatch.context() as patch:
        patch.chdir(tmp_path_factory.mktemp('store'))
        patch.setenv('FLASK_SECRET_KEY', secrets.token_hex(32))
        from admin_panel import app as mod
        patch.setattr(mod, 'send_telegram_notification', lambda *args: True)
        mod.app.config['TESTING'] = True
        with mod.Session() as db:
            db.add_all([mod.User(user_id=i, is_admin=i != 2, is_banned=i == 3)
                        for i in (1, 2, 3)])
            db.add(mod.Order(user_id=1, status='pending', total_amount=10))
            db.commit()
        yield mod
        mod.engine.dispose()


@pytest.mark.parametrize('uid', [None, '2', '3'])
def test_restricted_access(panel, uid):
    client = panel.app.test_client()
    if uid:
        with client.session_transaction() as session:
            session['_user_id'] = uid
    result = client.post('/orders/update-status/1', data={'status': 'shipped'})
    assert result.status_code == 302 and '/login' in result.location


def test_status_history(panel):
    client = panel.app.test_client()
    with client.session_transaction() as session:
        session['_user_id'] = '1'
    url = '/orders/update-status/1'
    assert client.post(url, data={'status': 'unknown'}).status_code == 400
    assert client.post(url, data={'status': 'processing'}).status_code == 302
    with panel.Session() as db:
        assert db.get(panel.Order, 1).status == 'processing'
        assert db.query(panel.OrderStatusHistory).one().status == 'processing'
