"""Generate static pages for GitHub Pages from content.json. Run python3 build.py."""
from pathlib import Path
from urllib.parse import urlencode
import json,re,html,os
root=Path(__file__).resolve().parent
data=json.loads((root/'content.json').read_text())
esc=html.escape
WOLT='https://wolt.com/hu/hun/veszprem/restaurant/elefnat-etterem'
FOODORA='https://www.foodora.hu/restaurant/m4rh/elefant-etterem'
MAP='https://www.google.com/maps/search/?api=1&query=Elef%C3%A1nt+%C3%89tterem%2C+Veszpr%C3%A9m%2C+%C3%93v%C3%A1ros+t%C3%A9r+6'
SOCIAL=[('Instagram','https://www.instagram.com/elefantetterem'),('Facebook','https://www.facebook.com/Elefant.etterem'),('Tripadvisor','https://www.tripadvisor.com/Restaurant_Review-g274919-d3166855-Reviews-Elefant_Etterem-Veszprem_Veszprem_County_Central_Transdanubia.html')]
PATH={
 'hu':{'home':'index.html','about':'rolunk.html','menu':'etlap.html','weekly':'heti-menu.html','delivery':'hazhozszallitas.html','contact':'kapcsolat.html','privacy':'adatkezelesi-tajekoztato.html','impressum':'impresszum.html','sitemap':'honlapterkep.html'},
 'en':{'home':'en.html','about':'en-about.html','menu':'en-menu.html','weekly':'en-weekly-menu.html','delivery':'en-delivery.html','contact':'en-contact.html','privacy':'en-privacy-policy.html','impressum':'en-impressum.html','sitemap':'en-sitemap.html'}}

LABEL={
 'hu':{'home':'Főoldal','about':'Rólunk','menu':'Étlap','weekly':'Heti menü','delivery':'Házhozszállítás','contact':'Kapcsolat','privacy':'Adatkezelési tájékoztató','impressum':'Impresszum','sitemap':'Honlaptérkép'},
 'en':{'home':'Home','about':'About','menu':'Menu','weekly':'Weekly menu','delivery':'Delivery','contact':'Contact','privacy':'Privacy policy','impressum':'Impressum','sitemap':'Sitemap'}}
ORDER=['home','about','menu','weekly','delivery','contact','privacy','impressum','sitemap']
hours={'hu':[('Hétfő','11:00–21:00'),('Kedd','Zárva'),('Szerda','Zárva'),('Csütörtök','11:00–21:00'),('Péntek, szombat','11:00–21:30'),('Vasárnap','11:00–18:00')],'en':[('Monday','11:00–21:00'),('Tuesday','Closed'),('Wednesday','Closed'),('Thursday','11:00–21:00'),('Friday, Saturday','11:00–21:30'),('Sunday','11:00–18:00')]}
HOME={
 'hu':('Ízletes étkek, gondosan elkészítve',
       'Veszprém szívében, az Óváros téren várunk. Foglalj helyet a régi boltívek alatt, vagy jó időben ülj ki a virágos\u00a0teraszunkra.',
       'És ha még maradt hely desszertnek, kóstold meg a ropogósra sütött túrógombócunkat házi\u00a0málnalekvárral!',
       'Ebédre, vacsorára, egy pohár borra'),
 'en':('Delicious food, carefully prepared','Our restaurant, located in the heart of Veszprém’s Old Town, is a fresh spot of colour for both locals and visitors. Choose our atmospheric interior or our Mediterranean-style terrace.','Come and taste the unmistakable flavours of Elefánt in the city of queens!','Excellent flavours, unparalleled hospitality')}
NOTES={'hu':['Vegetáriánus és vegán lehetőségekről, valamint az allergénekről kollégáink szívesen tájékoztatják.','Fél adag étel esetén a teljes ár 70%-a felszámításra kerül. Ketté tálalt étel esetén két fél adag étel ára felszámításra kerül.','Helyszíni fogyasztás után 12% szervizdíjat számolunk fel.'],'en':['Please ask us about allergens and vegetarian or vegan options.','A half portion costs 70% of the full price. If you ask us to serve one dish on two plates, we charge for two half portions.','We add a 12% service charge when you dine in.']}
DELIVER={'hu':['Ma otthon ebédelnél?','A heti menünket kizárólag a Wolton rendelheted házhoz.','A Wolt és Foodora alkalmazáson keresztül','Kevés az időd, vagy nincs meg a tuti recept? Nálunk biztosan megtalálod a fogadra valót! Használd kedvenc alkalmazásodat és add le a rendelésed online!'],'en':['Weekly lunch menu delivery via Wolt only','We bring lunch to your door. As you know, an elephant never forgets!','Via the Wolt and Foodora apps','Short on time or ideas for dinner? You’re sure to find something you like here. Use your favourite app and place your order online!']}
LEGAL={
 'hu':{
 'privacy':'''<p>A GAST 06 KFT. (székhely: 8200 Veszprém, Óváros tér 6., adószám: 13661296219) (a továbbiakban: Szolgáltató, adatkezelő) alá veti magát a következő tájékoztatónak.</p><p>A természetes személyeknek a személyes adatok kezelése tekintetében történő védelméről és az ilyen adatok szabad áramlásáról, valamint a 95/46/EK rendelet hatályon kívül helyezéséről (általános adatvédelmi rendelet) AZ EURÓPAI PARLAMENT ÉS A TANÁCS (EU) 2016/679 RENDELETE (2016. április 27.) szerint az alábbi tájékoztatást adjuk.</p><p>A teljes dokumentum feltöltése folyamatban.</p>''',
 'impressum':'''<h3>A portál és a megjelenített információk tulajdonosa</h3><p><strong>GAST 06 KFT.</strong></p><p>Minden jog fenntartva!</p><h3>Tulajdonos</h3><p>Cégnév: GAST 06 KFT.<br>Székhely: 8200 Veszprém, Óváros tér 6.<br>Adószám: 13661296219<br>Cégjegyzékszám: 19 09 508660<br>Bejegyző bíróság: Veszprémi Törvényszék Cégbírósága</p><h3>Tárhelyszolgáltató</h3><p><strong>interword kft.</strong><br>8200 Veszprém, Óváros tér 2.<br><a href="tel:+36309922321">+36 30 992 2321</a><br><a href="mailto:info@interword.hu">info@interword.hu</a><br><a href="https://www.interword.hu">www.interword.hu</a></p><p><strong>Websupport Magyarország Kft.</strong><br>1132 Budapest, Victor Hugo utca 18-22.<br><a href="tel:+3622787674">+36 22 787 674</a><br><a href="mailto:support@websupport.hu">support@websupport.hu</a><br><a href="https://www.websupport.hu">www.websupport.hu</a></p>'''},
 'en':{
 'privacy':'''<p>GAST 06 KFT. (registered office: 8200 Veszprém, Óváros tér 6., tax number: 13661296219), hereinafter the Service Provider or data controller, is subject to the following notice.</p><p>This notice concerns Regulation (EU) 2016/679 of the European Parliament and of the Council of 27 April 2016 on the protection of natural persons with regard to the processing of personal data and on the free movement of such data (General Data Protection Regulation).</p><p>The full document is being uploaded.</p>''',
 'impressum':'''<h3>The owner of the portal and the information displayed</h3><p><strong>GAST 06 KFT.</strong></p><p>All rights reserved!</p><h3>Owner</h3><p>Company name: GAST 06 KFT.<br>Headquarters: 8200 Veszprém, Óváros tér 6.<br>Tax number: 13661296219<br>Company registration number: 19 09 508660<br>Court of Registry: Veszprémi Törvényszék Cégbírósága</p><h3>IT background</h3><p><strong>interword kft.</strong><br>8200 Veszprém, Óváros tér 2.<br><a href="tel:+36309922321">+36 30 992 2321</a><br><a href="mailto:info@interword.hu">info@interword.hu</a><br><a href="https://www.interword.hu">www.interword.hu</a></p><p><strong>Websupport Magyarország Kft.</strong><br>1132 Budapest, Victor Hugo utca 18-22.<br><a href="tel:+3622787674">+36 22 787 674</a><br><a href="mailto:support@websupport.hu">support@websupport.hu</a><br><a href="https://www.websupport.hu">www.websupport.hu</a></p>'''}}
def p(x):return '<p>'+esc(x)+'</p>'
def hourslist(lang):return '<ul class="hours">'+''.join(f'<li><span>{esc(k)}</span><span>{esc(v)}</span></li>' for k,v in hours[lang])+'</ul>'
def social():return ''.join(f'<a href="{esc(url)}">{esc(n)}</a>' for n,url in SOCIAL)
def wolt(lang):return f'<a class="wolt" href="{WOLT}">'+('Rendelj Wolton' if lang=='hu' else 'Order on Wolt')+'</a>'
def foodora():return f'<a class="pill" href="{FOODORA}">Foodora</a>'
def img(base,name,alt,attrs=''):return f'<img src="{base}{name}.webp" alt="{esc(alt)}" {attrs}>'
def pagetitle(title,sub='',cls=''):return f'<section class="page-title {cls}"><div class="wrap"><h1>{esc(title)}</h1>'+ (p(sub) if sub else '')+'</div></section>'
def menu_name(name,lang):
 if lang=='en':
  bits=name.split(' – ',1)
 else:
  bits=re.split(r'\s+-\s*|(?<=krémleves)-|(?<=csirkemellel)-|(?<=pankóbundában)-',name,maxsplit=1)
 return esc(bits[0])+ (f'<span class="ingredients">{esc(bits[1].strip())}</span>' if len(bits)>1 else '')
reviews=json.loads((root/'reviews.json').read_text())
place_id='ChIJeTpewWeaaUcR-jD9NST1vy4'
address='8200 Veszprém, Óváros tér 6.'
destination='Elefánt Étterem és Kávézó, '+address+', Hungary'
google_map=MAP+'&query_place_id='+place_id
directions='https://www.google.com/maps/dir/?'+urlencode(dict(api=1,destination=destination,destination_place_id=place_id,dir_action='navigate'))
email='elefantetterem@gmail.com'
gmail='https://mail.google.com/mail/?'+urlencode(dict(view='cm',fs=1,to=email))
apple='https://maps.apple.com/?'+urlencode(dict(daddr=address+', Hungary'))
waze='https://www.waze.com/ul?ll=47.094190%2C17.905990&navigate=yes'

def stars(n):
 return f'<span class="stars" role="img" aria-label="{n} / 5">{"★"*n}{"☆"*(5-n)}</span>'

def guest_section(lang,home):
 tr=lambda hu,en:hu if lang=='hu' else en
 groups=reviews['platforms']
 def excerpt(q):
  year,num=q['month'].split('-')
  months=tr('január február március április május június július augusztus szeptember október november december','January February March April May June July August September October November December').split()
  month=months[int(num)-1]
  date=tr(year+'. '+month,month+' '+year)
  note='' if lang in q['original'] else ' · '+tr('fordítás','translated')
  source=groups[q['platform']]['name']
  return f'''<figure class="guest-note">
    <div>{stars(q['stars'])}<a href="{esc(q['url'])}" aria-label="{tr('Eredeti vélemény','Original review')} – {esc(q['author'])}, {source}">{source}</a></div>
    <blockquote>{tr('„','“')}{esc(q[lang])}”</blockquote>
    <figcaption>{esc(q['author'])}<small><time datetime="{q['month']}">{date}</time>{note}</small></figcaption>
   </figure>'''
 def write(group):
  name=group['name']
  text=tr('Értékelek a Google-on' if name=='Google' else 'Értékelek a Tripadvisoron','Review us on '+name)
  return f'<a class="textlink" href="{esc(group["write"])}">{text}</a>'
 title=tr('Vendégeink írták','From our guests')
 day=reviews['checked']
 formatted=tr(day.replace('-','. ')+'.',day)
 if home:
  return f'''<section class="guestbook compact" aria-labelledby="guest-heading" id="velemenyek">
   <div class="wrap">
    <h2 id="guest-heading">{title}</h2>
    <div class="note-rail" id="guest-list">{''.join(excerpt(q) for q in reviews['quotes'])}</div>
    <div class="guest-nav" hidden>
     <button type="button" aria-controls="guest-list" aria-label="{tr('Előző vélemény','Previous review')}">←</button>
     <span aria-live="polite" aria-atomic="true"></span>
     <button type="button" aria-controls="guest-list" aria-label="{tr('Következő vélemény','Next review')}">→</button>
    </div>
    <a class="more-notes" href="./{PATH[lang]['about']}#velemenyek">{tr('Google- és Tripadvisor-értékelések','Ratings on Google and Tripadvisor')}</a>
    <div class="ask"><h3>{tr('Jártál már nálunk?','Have you visited us?')}</h3>
     <p>{tr('Örülünk, ha megírod, hogy érezted magad.','We’d love to hear how it went.')}</p>
     <div>{' '.join(write(group) for group in groups)}</div>
    </div>
   </div></section>'''
 columns=''
 for i,group in enumerate(groups):
  score=tr(str(group['stars']).replace('.',','),str(group['stars']))
  count=tr(f"{group['count']:,}".replace(',',' ')+' értékelés',f"{group['count']:,} reviews")
  columns+=f'''<section class="platform">
   <h3>{group['name']}</h3>
   <div class="rating"><strong>{score}</strong> / 5 <span>{count}</span></div>
   <div class="rating-links"><a href="{esc(group['read'])}">{tr('Összes vélemény','Read all reviews')}</a>{write(group)}</div>
   {''.join(excerpt(q) for q in reviews['quotes'] if q['platform']==i)}
  </section>'''
 return f'''<section class="guestbook detail" id="velemenyek" aria-labelledby="guest-heading">
   <h2 id="guest-heading">{title}</h2>
   <p class="asof">{tr('Válogatott vélemények · Utolsó frissítés','Selected excerpts. Ratings checked on')} <time datetime="{day}">{formatted}</time></p>
   <div class="platforms">{columns}</div></section>'''

def contact_page(lang):
 tr=lambda hu,en:hu if lang=='hu' else en
 def icon(name):
  paths={
   'call':'M6 3H3.5A1.5 1.5 0 0 0 2 4.7C3 13.9 10.1 21 19.3 22a1.5 1.5 0 0 0 1.7-1.5V17l-5-2-2 2c-3-1.4-5.6-4-7-7l2-2-2-5z',
   'mail':'M2 5h20v14H2z M2 6l10 8L22 6',
   'go':'M3 11 21 3l-8 18-2-8z',
   'copy':'M9 9h11v12H9z M5 15H3V3h11v2',
   'save':'M12 2v13m-5-5 5 5 5-5M4 15v6h16v-6',
   'share':'M12 15V2m-5 5 5-5 5 5M6 10H3v12h18V10h-3'}
  return f'<svg aria-hidden="true" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="{paths[name]}"/></svg>'
 def detail(href,value,what):
  return f'''<div class="contact-row"><a href="{esc(href)}">{esc(value)}</a>
    <button hidden type="button" data-copy aria-label="{esc(what)}" title="{esc(what)}">{icon('copy')}</button></div>'''
 return f'''<div class="wrap content visit">
  <div class="fast">
   <a href="{esc(directions)}">{icon('go')}{tr('Navigáció','Directions')}</a>
   <a href="tel:+3688329695">{icon('call')}{tr('Hívás','Call us')}</a>
   <a href="{esc(gmail)}">{icon('mail')}Gmail</a>
  </div>
  <div class="contact-layout">
   <section class="reach"><h2>Elefánt Étterem és Kávézó</h2>
    <address>
     {detail(google_map,address,tr('Cím másolása','Copy address'))}
     {detail('tel:+3688329695','+36 88 329 695',tr('Telefonszám másolása','Copy phone number'))}
     {detail('mailto:'+email,email,tr('E-mail-cím másolása','Copy email address'))}
    </address>
    <div class="save-tools">
     <a href="./elefant.vcf" download>{icon('save')}{tr('Névjegy mentése','Save contact')}</a>
     <button type="button" hidden data-share>{icon('share')}{tr('Megosztás','Share')}</button>
    </div>
    <p class="feedback" role="status"></p>
   </section>
   <section id="terkep">
    <h2>{tr('Hogyan jutsz ide?','Getting here')}</h2>
    <div class="map-options">
     <a href="{esc(directions)}">{tr('Google Térkép','Google Maps')}</a>
     <a href="{esc(apple)}">{tr('Apple Térképek','Apple Maps')}</a>
     <a href="{esc(waze)}">Waze</a>
    </div>
    <details><summary>{tr('Útvonal másik címről','Directions from another address')}</summary>
     <form class="route" action="https://www.google.com/maps/dir/" method="get">
      <input type="hidden" name="api" value="1"><input type="hidden" name="destination" value="{esc(destination)}">
      <input type="hidden" name="destination_place_id" value="{place_id}">
      <label for="origin">{tr('Innen indulok','Starting point')}</label>
      <input id="origin" type="text" name="origin" required placeholder="{tr('Cím vagy település','Address or town')}">
      <button type="submit">{tr('Útvonaltervezés','Plan route')}</button>
     </form>
    </details>
    <a class="door-link" href="{esc(google_map)}">{img('./','bejarat-advent',tr('Az Elefánt bejárata – megnyitás a Google Térképen','Entrance to Elefánt – open in Google Maps'))}</a>
   </section>
   <section class="visit-hours"><h2>{tr('Nyitvatartás','Opening hours')}</h2>{hourslist(lang)}
    <div class="contact-links">{social()}</div>
   </section>
  </div>
 </div>'''

def build(lang,key,output=None):
 path=output if output is not None else PATH[lang][key]
 base='./'
 link=lambda k,l=lang:base+PATH[l][k]
 tr=lambda h,e:h if lang=='hu' else e
 title=LABEL[lang][key] if key!='home' else 'Elefánt Étterem és Kávézó | Veszprém'
 altlang='en' if lang=='hu' else 'hu'
 logo=f'<img class="logo" src="{base}logo.svg" alt="Elefánt Étterem és Kávézó" width="125" height="90">'
 header=f'''<header><div class="head"><a href="{link('home')}" aria-label="{tr('Főoldal','Home')}">{logo}</a><nav class="nav" id="main-nav" aria-label="{tr('Fő navigáció','Main navigation')}">'''+''.join(f'<a href="{link(k)}"'+(' aria-current="page"' if k==key else '')+f'>{LABEL[lang][k]}</a>' for k in ['about','menu','weekly','contact','delivery'])+f'''</nav><div class="head-actions"><div class="language" aria-label="{tr('Nyelv','Language')}"><strong>{lang.upper()}</strong><span> / </span><a href="{link(key,altlang)}" hreflang="{altlang}" lang="{altlang}">{altlang.upper()}</a></div>{wolt(lang)}</div><button class="toggle" type="button" aria-controls="main-nav" aria-expanded="false" aria-label="{tr('Menü','Menu')}">{tr('Menü','Menu')} <span class="bars" aria-hidden="true"></span></button></div></header>'''
 foot=f'''<footer><div class="wrap"><div class="foot-grid"><div><a href="{link('home')}"><img class="foot-logo" src="{base}logo-white.svg" alt="Elefánt Étterem és Kávézó" width="175" height="126" loading="lazy"></a><p><a href="{MAP}">8200 Veszprém, Óváros tér 6.</a></p></div><div><h3>{tr('Nyitvatartás','Opening hours')}</h3>{hourslist(lang)}</div><div><h3>{tr('Kapcsolat','Contact')}</h3><p><a href="tel:+3688329695">+36 88 329 695</a></p><p><a href="mailto:elefantetterem@gmail.com">elefantetterem@gmail.com</a></p><div class="contact-links">{social()}</div></div></div><nav class="foot-nav" aria-label="{tr('Lábléc navigáció','Footer navigation')}">'''+''.join(f'<a href="{link(k)}">{LABEL[lang][k]}</a>' for k in ORDER)+'''<span class="copyright">© Elefánt Étterem</span></nav></div></footer>'''
 if key=='home':
  a,b,c,d=HOME[lang]
  menu_intro=tr('A borjúbécsi mellett nálunk a fűszeres karfiolsteaknek is helye van. Szeretjük a régi kedvenceket, de szívesen kísérletezünk új ízekkel is. Étlapunk az évszakokkal változik, ebédmenünk pedig hétről hétre megújul.','Our kitchen brings new ideas alongside familiar flavours. Our menu follows the seasons, and on weekdays we offer a changing weekly lunch menu.')
  # Each slide has a wide and a narrow option. The browser requests just one.
  picture_names=[
   ('g108','g107',tr('Az Elefánt tükrös vendégtere','Elefánt’s dining room with its gilded mirror')),
   ('bejarat-nagy','bejarat-advent',tr('Az Elefánt fényfüzérekkel díszített bejárata','The entrance to Elefánt decorated with festive lights')),
   ('g096','g096-kicsi',tr('Virágos terasz az Óváros téren','Flower-lined terrace on Old Town Square')),
  ]
  # Keep the gallery tied to the live menu data, excluding discontinued dishes.
  gallery=[
   ('karfiol','Fűszeres karfiolsteak',734),
   ('oldalas','Lassan sült BBQ oldalas',768),
   ('spagetti','Toszkán csirkés spagetti',768),
   ('fogas','Bőrén sült fogasfilé',768),
   ('becsi','Borjúbécsi',768),
   ('szarvas','Vörösboros szarvaspörkölt',490),
   ('lazac','Bőrén sült lazacfilé',462),
   ('gomboc','Ropogósra sütött túrógombóc',458),
   ('guba','Házi mákos guba kalácsból készítve',456),
  ]
  plates=[]
  for slug,prefix,size in gallery:
   item=next((it for group in data['menu'] for it in group['items'] if it['hu'].startswith(prefix)),None)
   if not item:continue
   name,_,desc=item[lang].partition(' - ' if lang=='hu' else ' – ')
   price=f"{item['price']:,}".replace(',',' ')+' Ft'
   plates.append(f'<figure><button class="plate" type="button" aria-label="{esc(name)}"><img src="./tanyer-{slug}.webp" width="{size}" height="{size}" alt="{esc(name)}" draggable="false" loading="lazy"></button><figcaption><h3>{esc(name)}</h3><p>{esc(desc.strip())}</p><strong>{price}</strong></figcaption></figure>')
  gallery_html=f"""
  <section class="tasting" id="galeria" aria-labelledby="gallery-title">
    <h2 id="gallery-title">{tr('Forgasd meg az étlapot','Take the menu for a spin')}</h2>
    <div class="turntable" data-zoom="{tr('Nagyítás','Enlarge')}">
      <div class="plates">{''.join(plates)}</div>
      <div class="turn-controls" hidden>
        <button class="autoplay" type="button" hidden aria-label="{tr('Forgatás szüneteltetése','Pause dish rotation')}" data-play="{tr('Forgatás indítása','Start dish rotation')}"></button>
        <button type="button" class="back" aria-label="{tr('Előző fogás','Previous dish')}"><i></i></button>
        <div class="marks" aria-hidden="true"></div>
        <button type="button" class="forward" aria-label="{tr('Következő fogás','Next dish')}"><i></i></button>
      </div>
      <div class="caption" aria-live="polite" aria-atomic="true"></div>
    </div>
    <a class="textlink" href="{link('menu')}">{tr('Teljes étlap','Full menu')}</a>
    <dialog aria-labelledby="dish-name">
      <form method="dialog"><button class="close" aria-label="{tr('Bezárás','Close')}">×</button></form>
      <div class="large-photo"></div><h3 id="dish-name"></h3>
    </dialog>
  </section>""" if plates else ''
  photos=''.join(
   f'<picture><source media="(max-aspect-ratio: 1/1)" srcset="./{narrow}.webp">'
   f'<img class="slide" src="./{wide}.webp" alt="{esc(alt)}" aria-hidden="{str(i!=0).lower()}" fetchpriority="{"low" if i else "high"}"></picture>'
   for i,(wide,narrow,alt) in enumerate(picture_names))
  body=f'''<section class="hero" aria-label="{tr('Az étterem képei','Restaurant photos')}">
    <div class="slides">{photos}</div>
    <button class="autoplay" type="button" hidden aria-label="{tr('Képváltás szüneteltetése','Pause slideshow')}" data-play="{tr('Képváltás indítása','Play slideshow')}"></button>
    <div class="hero-copy">
      <p class="eyebrow">Veszprém · {tr('Óváros tér','Old Town')}</p>
      <h1>{esc(a).replace(', ',',<br>')}</h1>
      <div class="hero-links"><a href="{link('menu')}">{LABEL[lang]['menu']}</a><a href="{link('weekly')}">{LABEL[lang]['weekly']}</a></div>
    </div>
    <div class="controls" hidden>
      <button aria-label="{tr('Előző kép','Previous photo')}" class="prev"><i></i></button>
      <div class="positions" aria-hidden="true"><i class="current"></i>{'<i></i>'*(len(picture_names)-1)}</div>
      <button aria-label="{tr('Következő kép','Next photo')}" class="next"><i></i></button>
    </div>
    <span class="sr" aria-live="polite"></span>
  </section>
  {gallery_html}
  <section class="occasions" aria-label="{tr('Egy hely, ahová jó megérkezni','A place where it feels good to arrive')}">
    <div class="occasion-grid">
      <figure class="pic1 reveal">{img(base,'asztal',tr('Kétszemélyes asztal a kivilágított falfülkék alatt','Table for two beneath the illuminated alcoves'),'loading="lazy"')}</figure>
      <figure class="pic2 reveal">{img(base,'g103',tr('A veszprémi Tűztorony az Óváros térről','Veszprém Fire Tower seen from Old Town Square'),'loading="lazy"')}</figure>
      <div class="intro">
        <h2>{',<br>'.join(esc(d).rsplit(', ',1))}</h2>
        {p(b)}{p(c)}
        <a class="textlink" href="{link('about')}">{tr('Ismerj meg jobban!','About us')}</a>
      </div>
      <figure class="pic3 reveal">{img(base,'teli-etlap',tr('Az Elefánt téli étlapja kék, körmintás borítóval','Elefánt’s winter menu with a blue circular pattern'),'loading="lazy"')}</figure>
      <figure class="pic4 reveal">{img(base,'g062',tr('Koccintás az Elefánt előtt','A toast outside Elefánt'),'loading="lazy"')}</figure>
    </div>
  </section>
  <section class="menu-feature"><div class="wrap"><div class="book"><h2>{tr('Étlap és heti menü','Our menus')}</h2>{p(menu_intro)}
  <div class="linkrows"><a href="{link('menu')}">{LABEL[lang]['menu']}</a><a href="{link('weekly')}"><span>{LABEL[lang]['weekly']}<small>{esc(data['weekly_dates'][lang])}</small></span></a></div></div></div></section>
  <section class="delivery wrap"><div><h2>{LABEL[lang]['delivery']}</h2><p class="subhead">{tr(DELIVER['hu'][0],'Weekly menu delivery via Wolt only')}</p>{p(DELIVER[lang][1])}<div class="buttons">{wolt(lang)}<a class="textlink" href="{link('delivery')}">{tr('További információ','More information')}</a></div></div></section>'''
  body+=guest_section(lang,True)
 elif key in ('menu','weekly'):
  isweekly=key=='weekly';groups=data[key]
  body=pagetitle(LABEL[lang][key],data['weekly_dates'][lang]+' · '+data['week_time'] if isweekly else '',data['weekly_theme']+' week' if isweekly else '')+'<div class="wrap content">'
  if not isweekly:body+='<nav class="menu-tabs" aria-label="'+tr('Étlap kategóriák','Menu categories')+'">'+''.join(f'<a href="#section-{i}">{esc(g[lang])}</a>' for i,g in enumerate(groups))+'</nav>'
  body+='<div class="menu-cols'+(' weekly-cols' if isweekly else '')+'">'
  for i,g in enumerate(groups):
   body+=f'<section class="menu-section" id="section-{i}"><h2>{esc(g[lang])}</h2><ul class="menu-list">'
   for item in g['items']:
    price=f"{item['price']:,}".replace(',',' ')+' Ft'
    note=item.get('allergy_note',{}).get(lang)
    detail=f'<span class="ingredients"><strong>{esc(note)}</strong></span>' if note else ''
    body+=f'<li><span class="dish">{menu_name(item[lang],lang)}{detail}</span><span class="price">{price}</span></li>'
   body+='</ul></section>'
  body+='</div>'
  if isweekly:body+=f'<div class="menu-note"><p>{esc(tr(DELIVER['hu'][1],DELIVER['en'][0]))}</p><p>{wolt(lang)}</p></div>'
  else:body+='<div class="menu-note">'+''.join(p(n) for n in NOTES[lang])+'</div>'
  body+='</div>'
 elif key=='about':
  about=data['about'][lang]
  album=[
   ('g107','A tükrös asztal a boltív alatt','A table by the gilded mirror'),
   ('g009','Jegeskávé a bejárat előtt','Iced coffee outside Elefánt'),
   ('g096','Virágok a teraszon','Flowers on the terrace'),
   ('dsc9314','Az Elefánt homlokzata ősszel','Elefánt in autumn'),
   ('g071','Faasztalok a boltívek alatt','Wooden tables beneath the arches'),
   ('g037','Tejeskávé és forró csokoládé','A latte and hot chocolate'),
   ('g098','Falikép a lámpa mellett','Artwork by the wall light'),
   ('g103','A veszprémi Tűztorony az Óváros térről','Veszprém’s Fire Tower from the square'),
   ('g082','Egy pohár rozé az Óváros téren','A glass of rosé on the square'),
   ('g093','A hátsó terasz bejárata','The entrance to the back terrace'),
   ('g094','Asztal két személyre a fák alatt','A table for two under the trees'),
   ('g015','Fehérbor a teraszon','White wine on the terrace'),
   ('g097','Nappali fény a boltíves teremben','Daylight in the vaulted dining room'),
   ('g099','Elefántfigura a polcon','An elephant figurine on the shelf'),
   ('g040','Forró csokoládé tejszínhabbal','Hot chocolate with whipped cream'),
   ('g108','A tükrös terem a szekrény felől','The dining room with its gilded mirror'),
   ('g069','Boros poharak a lámpafényben','Wine glasses in the lamplight'),
   ('dsc9377','Kivilágított házikók az ablakban','Little houses lit up in the window'),
   ('dsc9378','Esti fények az Elefánt előtt','Fairy lights outside Elefánt')
  ]
  def scene(cls,name,hu,en,first=False):
   attrs='fetchpriority="high"' if first else 'loading="lazy" decoding="async"'
   return f'<a class="scene {cls}{"" if first or cls=="print" else " reveal"}" href="{base}{name}.webp">{img(base,name,tr(hu,en),attrs)}</a>'
  body=pagetitle(LABEL[lang][key])+f'''<div class="wrap content about">
    <div class="rooms">
      <div class="welcome"><h2>{esc(about[0])}</h2>{p(about[1])}</div>
      {scene('window','csillag','Az utcáról a világító csillag mögött már látszanak a halak','A glimpse of the aquarium through the window behind a glowing star',True)}
      {scene('aquarium','akvarium','Terített asztal az Elefánt falba épített akváriuma előtt','A table set beside Elefánt’s built-in aquarium')}
      {scene('table','asztal','Kétszemélyes asztal a kivilágított falfülkék alatt','Table for two beneath the illuminated alcoves')}
      <div class="kitchen">{p(about[2])}</div>
    </div>
    <div class="supper">
      {scene('soup','dsc9499','Levesek és bor az akvárium melletti asztalon','Soup and wine at the table by the aquarium')}
      <div class="menu-story">
        {scene('cover','teli-etlap','Az Elefánt téli étlapja','Our winter menu')}
        {p(about[3])}
      </div>
      {scene('gnocchi','dsc9506','Tejszínes gnocchi','Creamy gnocchi')}
    </div>
    <div class="summer">
      {scene('toast','g062','Két pohár limonádé a nyitott spaletták előtt','Two glasses of lemonade outside the open shutters')}
      {scene('terrace','g057','Az Óváros tér a virágos teraszról','A view of the square from our terrace')}
      {p(about[4])}
    </div>
    <p class="goodnight">{esc(about[5])}</p>
    {scene('entrance','bejarat-nagy','Az Elefánt bejárata este az Óváros téren','The entrance to Elefánt on Óváros tér in the evening')}
    <section class="album" aria-labelledby="gallery-title">
      <div class="album-bar"><h2 id="gallery-title">{tr('Galéria','Gallery')}</h2>
       <div class="album-nav" hidden>
        <button type="button" class="earlier" aria-label="{tr('Korábbi képek','Previous photos')}">←</button>
        <button type="button" class="later" aria-label="{tr('További képek','More photos')}">→</button>
       </div>
      </div>
      <div class="strip reveal">{''.join(scene('print',*item) for item in album)}</div>
    </section>
    {guest_section(lang,False)}
    <p class="goodnight farewell">{esc(about[6])}</p>
    <dialog class="viewer" aria-label="{tr('Galéria','Gallery')}">
      <button class="dismiss" autofocus aria-label="{tr('Bezárás','Close')}">×</button>
      <div class="frame"></div>
      <div class="view-controls">
        <button class="previous" aria-label="{tr('Előző kép','Previous photo')}">←</button>
        <span aria-live="polite" aria-atomic="true"></span>
        <button class="following" aria-label="{tr('Következő kép','Next photo')}">→</button>
      </div>
    </dialog>
  </div>'''
 elif key=='delivery':
  d=DELIVER[lang];body=pagetitle(LABEL[lang][key])+f'<div class="wrap content delivery-page"><article><h2>{esc(d[0])}</h2>{p(d[1])}<div class="buttons">{wolt(lang)}</div></article><article><h2>{esc(d[2])}</h2>{p(d[3])}<div class="buttons">{wolt(lang)}{foodora()}</div></article></div>'
 elif key=='contact':
  body=pagetitle(LABEL[lang][key])+contact_page(lang)
 elif key in ('privacy','impressum'):body=pagetitle(LABEL[lang][key])+f'<div class="wrap content legal">{LEGAL[lang][key]}</div>'
 else:body=pagetitle(LABEL[lang][key])+'<div class="wrap content"><ul class="sitemap-list">'+''.join(f'<li><a href="{link(k)}">{LABEL[lang][k]}</a></li>' for k in ORDER if k!='sitemap')+'</ul></div>'
 version=13
 meta=tr(HOME['hu'][1],HOME['en'][2]) if key=='home' else LABEL[lang][key]+' | Elefánt Étterem és Kávézó, Veszprém'
 htmlpage=f'''<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{esc(title if key=='home' else title+' | Elefánt Étterem és Kávézó')}</title><meta name="description" content="{esc(meta,quote=True)}"><meta name="theme-color" content="#F4F0E5"><link rel="icon" href="{base}favicon.png"><link rel="stylesheet" href="{base}style.css?v={version}"><link rel="alternate" hreflang="{altlang}" href="{link(key,altlang)}"><script src="{base}site.js?v={version}" defer></script></head><body><a class="skip" href="#main">{tr('Ugrás a tartalomra','Skip to content')}</a>{header}<main id="main">{body}</main>{foot}</body></html>'''
 (root/path).write_text(htmlpage,encoding='utf-8')
for lang in ('hu','en'):
 for k in ORDER:build(lang,k)
