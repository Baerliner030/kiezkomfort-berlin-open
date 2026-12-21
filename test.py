from playwright.sync_api import sync_playwright
from pathlib import Path
import os
url=os.environ.get("ENTRY",Path("index.html").resolve().as_uri())
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ.get('TEST_BROWSER'))
 for w in [320,390,1280]:
  p=b.new_page(viewport={'width':w,'height':844},has_touch=w<500,is_mobile=w<500,offline=True)
  p.set_default_timeout(2300)
  p.on('pageerror',lambda e:print('ERROR',e))
  if url.startswith("https://"):p.route(url,lambda route:route.fulfill(path="../build/kiezkomfort/index.html",content_type="text/html"))
  p.goto(url)
  p.evaluate('document.fonts.ready')
  print(w,p.inner_text('#where'),p.locator('[data-k]').count(),p.evaluate("document.documentElement.scrollWidth"))
  p.screenshot(path=f'{w}.png')
  def fit():assert p.evaluate("document.documentElement.scrollWidth<=innerWidth")
  def click(sel):
   target=p.locator(sel).first
   target.tap() if w<500 else target.click()
  assert p.locator('[data-k]').count()==542
  assert p.evaluate("Array.from(document.fonts).every(x=>x.status==='loaded')")
  fit()
  def focused():return p.evaluate('document.activeElement.id')
  def reset_hit():
   x,y=p.locator('#reset').evaluate("""el=>{const r=el.getBoundingClientRect();const x=r.x+r.width/2,y=r.y+r.height/2;return document.elementFromPoint(x,y)===el?[x,y]:[null,null]}""")
   assert x and y,(w,x,y)
   if w<500:p.touchscreen.tap(x,y)
   else:p.mouse.click(x,y)
  assert p.locator('#ask button').all_inner_texts()==['Kurz erklären','Direkt erkunden']
  assert p.is_visible('#mascot svg') and p.is_visible('#city') and p.is_hidden('#moreInfo')
  click('#direct')
  assert focused()=='heat' and p.is_hidden('#assist')
  click('#help')
  assert p.locator('#steps li').count()==3 and focused()=='steps'
  p.keyboard.press('Escape')
  assert focused()=='help'
  p.reload()
  click('#explain')
  fit()
  assert p.is_visible('#guide') and p.is_visible('#mascot svg')
  p.screenshot(path=f'{w}-help.png')
  click('#done')
  assert focused()=='help'
  p.locator('#help').press('Enter')
  assert focused()=='steps'
  p.keyboard.press('Escape')
  print('Hilfe OK',w)
  for id in ['quiet','rooms','heat']:
   click('#'+id)
  assert p.locator('#overlay circle').count()==140 and p.locator('#overlay path').count()==50
  click('#reset')
  for name in ['Stülerstraße','Alexanderplatzviertel']:
   click('[data-d="Mitte"]')
   assert p.input_value('#district')=='Mitte'
   pt=p.evaluate("""name=>{
    const a=JSON.parse(document.getElementById('data').textContent)[0].find(x=>x.name===name)
    const svg=document.getElementById('city')
    const pt=new DOMPoint(a.pt[0],-a.pt[1]).matrixTransform(svg.getScreenCTM())
    return [pt.x,pt.y,document.elementFromPoint(pt.x,pt.y)?.dataset.k,a.id]
   }""",name)
   print(name,pt)
   assert pt[2]==pt[3]
   if w<500:p.touchscreen.tap(*pt[:2])
   else:p.mouse.click(*pt[:2])
   assert name in p.inner_text('#chosen'),p.inner_text('#chosen')
   fit()
   assert p.is_hidden('#radius') and p.is_visible('#detailToggle') and p.is_hidden('#lookup')
   assert p.locator('#reset').evaluate('el=>{let r=el.getBoundingClientRect();return document.elementFromPoint(r.x+r.width/2,r.y+r.height/2)===el}')
   if name=='Stülerstraße':
    assert '1157 m' in p.inner_text('#chosen')
    p.screenshot(path=f'{w}-chosen.png')
    click('#go')
    assert '1157 m' in p.inner_text('#brief')
    assert p.is_visible('#brief') and p.locator('#moreInfo footer a').count()>=6
    p.keyboard.press('Escape')
    assert focused()=='detailToggle'
    click('#detailToggle')
    assert p.is_visible('#radius')
    for r,n in [(0,107),(2,50),(1,89)]:
     p.select_option('#radius',index=r)
     assert p.locator('#priority option').count()==n
    p.pdf(path=f'print{w}.pdf',format='A4')
    import subprocess
    printed=subprocess.check_output(['pdftotext',f'print{w}.pdf','-']).decode()
    assert all(t in printed for t in ['1157 m Luftlinie','89 von 121','Stülerstraße','SenStadt']),printed[:300]
    p.evaluate('window.print=()=>window.called=true')
    p.locator('#print').evaluate("el=>el.scrollIntoView({block:'center'})")
    p.screenshot(path=f'{w}-pr.png')
    click('#print')
    assert p.evaluate('window.called')
   click('#close')
   assert focused()=='reset'
   reset_hit()
   assert p.is_hidden('#chosen') and p.input_value('#district')==''
  p.locator('#search').fill('Stuelerstrasse')
  for key in ['Enter','Tab','Enter']:p.keyboard.press(key)
  assert 'Stülerstraße' in p.inner_text('#chosen')
  p.keyboard.press('Escape')
  assert focused()=='search'
  p.locator('#search').fill('Stülerstraße')
  for key in ['Enter','Tab','Enter']:p.keyboard.press(key)
  p.locator('#detailToggle').press('Enter')
  p.select_option('#district',label='Mitte')
  p.locator('#search').fill('Stülerstraße')
  for key in ['Enter','Tab','Enter']:p.keyboard.press(key)
  p.locator('#detailToggle').press('Enter')
  p.locator('#pick').focus()
  p.keyboard.press('ArrowDown')
  assert p.is_visible('#chosen')
  click('#detailToggle')
  click('#find')
  p.check('#access')
  assert p.locator('article').count()==5
  click('#filters button:nth-child(2)')
  assert 'Brunnen' in p.inner_text('#status')
  click('#filters button:nth-child(3)')
  assert 'Ruheflächen' in p.inner_text('#status')
  fit()
  print('PASS',w)
  p.keyboard.press('Escape')
  p.keyboard.press('Escape')
  click('#reset')
  before=p.locator('#city').get_attribute('viewBox')
  click('#more')
  assert before!=p.locator('#city').get_attribute('viewBox')
  click('#reset')
  assert before==p.locator('#city').get_attribute('viewBox')
  bad=Path('broken.html').resolve()
  p.locator('#tableToggle').press('Enter')
  p.wait_for_function('document.querySelectorAll("#tableRows tr").length===542')
  p.select_option('#filterDistrict',label='Mitte')
  fit()
  expected=p.evaluate("JSON.parse(document.getElementById('data').textContent)[0].filter(x=>x.district==='Mitte').length")
  assert p.locator('#tableRows tr').count()==expected
  with p.expect_download() as dl:p.locator('#csv').press('Enter')
  import csv
  rows=list(csv.reader(dl.value.path().open(encoding='utf-8-sig'),delimiter=';'))
  assert len(rows)==expected+1 and all(r[2]=='Mitte' for r in rows[1:])
  assert next(r for r in rows if r[0]=='01100101')[4]=='1157'
  p.locator('[data-id="01100101"]').press('Enter')
  assert p.is_visible('#brief') and 'Kein Raum erfasst' in p.inner_text('#threshold')
  p.locator('#sample summary').press('Enter')
  assert '510 m' in p.inner_text('#sample') and '691 m' in p.inner_text('#sample')
  p.keyboard.press('Escape')
  p.keyboard.press('Escape')
  assert focused()=='tableToggle'
  print('CSV, sample and keyboard OK',w,expected)
  bad.write_text(Path('index.html').read_text().replace('application/json">','application/json">!',1))
  p.goto(bad.as_uri())
  assert 'Datenfehler' in p.inner_text('#where') and p.is_disabled('#reset')
  print('Zoom, Reset, Fehler OK',w)
