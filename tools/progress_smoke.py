"""Check four built apps with python tools/progress_smoke.py ../{tsehtu,Hkka,pyue,sy-zy}.

Set CHROME for a local Chromium executable. Each app runs in a fresh browser context.
"""
import json
import os
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

APPS = {'tshehtu': 1, 'hkka': 1, 'pyue': 101, 'syzy': 1}


def export(page):
    with page.expect_download() as download:
        page.locator('#exp').click()
    return json.loads(download.value.path().read_text(encoding='utf-8'))


def restore(page, data, name='backup.json'):
    # Wait for the async file handler even when the file is rejected.
    page.evaluate("""async ({data, name}) => {
        const input = document.querySelector('#imp-file');
        const file = new File([JSON.stringify(data)], name, {type: 'application/json'});
        await input.onchange({target: {files: [file]}});
    }""", dict(data=data, name=name))


def check_app(browser, root):
    page = browser.new_page(service_workers='block')
    errors = []
    page.on('pageerror', lambda error: errors.append(str(error)))
    url = 'https://localhost/'
    page.route('**/*', lambda route: route.fulfill(content_type='text/html; charset=utf-8',
                                                  path=root / 'app/dist/index.html')
               if route.request.url.split('#')[0] == url else route.abort())
    page.goto(url + '#settings')
    app = export(page)['app']
    lesson = APPS[app]
    for other in APPS:
        if other != app:
            restore(page, dict(app=other, v=1, doneAt={'101': '2025-01-01'}))
            assert not export(page)['doneAt'], (app, other)

    for mode, field in [('lesson', 'doneAt'), ('wave', 'waveAt')]:
        page.goto(f'{url}#{mode}-{lesson}')
        page.locator('#mark').click()
        page.goto(url + '#settings')
        old = export(page)
        assert str(lesson) in old[field]
        page.goto(f'{url}#{mode}-{lesson}')
        page.locator('#undo').click()
        page.goto(url + '#settings')
        page.reload()
        page.wait_for_selector('#exp')
        restore(page, old)
        assert str(lesson) not in export(page)[field], (app, mode)

    legacy = dict(app='tshehtu', v=1, doneAt={'102': '2025-01-01'})
    if app == 'pyue':
        page.once('dialog', lambda dialog: dialog.accept())
    restore(page, legacy, 'pyue-progress-2025-01-01.json')
    assert ('102' in export(page)['doneAt']) == (app == 'pyue')
    if app == 'hkka':
        for box in (5, 1):
            restore(page, dict(app=app, prefs={'night': True}, deck={'demo': dict(box=box, at=box)}))
        result = export(page)
        assert result['deck']['demo']['box'] == 5 and result['prefs']['night']
    assert not errors, errors
    page.close()
    print(root, app, 'OK')
    return app


if __name__ == '__main__':
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(executable_path=os.getenv('CHROME'))
        tested = {check_app(browser, Path(arg)) for arg in sys.argv[1:]}
        browser.close()
        assert tested == set(APPS), tested
