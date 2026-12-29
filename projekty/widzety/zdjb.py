from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch()
    for n in ['bud']:
        pg=b.new_page(viewport={'width':1816,'height':640},device_scale_factor=2); pg.goto(f'http://localhost:8790/{n}.html'); pg.wait_for_timeout(1000); pg.screenshot(path=f'{n}.png',full_page=True); pg.close()
    b.close()
