import asyncio,json
from pathlib import Path
from playwright.async_api import async_playwright
ROOT=Path(__file__).parent
async def main():
 async with async_playwright() as p:
  browser=await p.chromium.launch(executable_path='/home/alphonsus/.cache/ms-playwright/chromium-1260/chrome-linux64/chrome',args=['--no-sandbox'])
  page=await browser.new_page(device_scale_factor=1)
  errors=[]
  page.on('pageerror',lambda e:errors.append(str(e)))
  for route,theme,width in [('overview','light',1440),('overview','dark',1440),('person','light',1440),('conversation','light',1440),('next','light',1440),('overview','light',390),('next','dark',390),('conversation','light',390),('person','dark',390)]:
   await page.set_viewport_size({'width':width,'height':980 if width>600 else 844})
   await page.goto(ROOT.joinpath('index.html').as_uri()+f'?theme={theme}#{route}')
   await page.evaluate('document.fonts.ready')
   await page.screenshot(path=str(ROOT/f'{route}-{theme}-{width}.png'),full_page=True)
   assert await page.evaluate('document.documentElement.scrollWidth <= innerWidth'),(route,theme,width,'overflow')
  await page.set_viewport_size({'width':320,'height':844})
  for route in ['overview','next','person','conversation']:
   await page.goto(ROOT.joinpath('index.html').as_uri()+'#'+route)
   assert await page.evaluate('document.documentElement.scrollWidth <= innerWidth'),(route,'320 overflow')
  await page.goto(ROOT.joinpath('index.html').as_uri()+'#overview')
  await page.get_by_role('link',name='See what comes next').click()
  assert page.url.endswith('#next')
  await page.get_by_role('link',name='Read the conversation',exact=True).first.click()
  assert page.url.endswith('#conversation')
  await page.get_by_role('link',name='Return to follow-ups').click()
  await page.get_by_role('button',name='Done',exact=True).first.click()
  assert await page.locator('[data-item].hidden').count()==1
  await page.get_by_role('button',name='Undo',exact=True).click()
  assert await page.locator('[data-item].hidden').count()==0
  await page.get_by_role('button',name='Snooze',exact=True).first.click()
  await page.locator('.snoozeform button').click()
  await page.get_by_role('button',name='Undo',exact=True).click()
  assert not errors,errors
  print(json.dumps({'screenshots':9,'320px_routes_checked':4,'flow':'overview → next → source → return → Done/Undo → Snooze/Undo','js_errors':errors}))
  await browser.close()
asyncio.run(main())
