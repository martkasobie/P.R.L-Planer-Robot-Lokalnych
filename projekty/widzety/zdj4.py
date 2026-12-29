from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch()
    for n in ['metale','drewna','klamki','spinacze']:
        pg=b.new_page(viewport={'width':1224,'height':806},device_scale_factor=2); pg.goto(f'http://localhost:8790/{n}.html'); pg.wait_for_timeout(1000); pg.screenshot(path=f'{n}.png',full_page=True); pg.close()
    b.close()
