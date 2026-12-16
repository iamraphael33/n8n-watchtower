import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(**({'executable_path':os.environ['CHROME']} if 'CHROME' in os.environ else {}))
 t=b.new_page(viewport=dict(width=1240,height=840))
 t.set_default_timeout(4000)
 t.goto(Path('Painel.html').resolve().as_uri())
 def frame(i,s):
  assert t.inner_text('#status')==s
  t.mouse.move(2,2)
  t.screenshot(path=f'frame{i}.png')
 states=['Estável', 'Atenção', 'Crítico', 'Sem dados']
 frame(0,states[0])
 t.fill('input','100, 25')
 t.click('form button')
 frame(1,states[2])
 for k in range(1,4):
  t.locator('nav button').nth(k).click()
  frame(k+1,states[k])
 t.click('#reset')
 frame(5,states[0])
