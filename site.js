const nav = document.querySelector('.nav');
const toggle = document.querySelector('.toggle');
const header = document.querySelector('header');
function menu(open) {
  toggle.setAttribute('aria-expanded', String(open));
  header.classList.toggle('open', open);
}
toggle.addEventListener('click', () => menu(!header.classList.contains('open')));
document.addEventListener('keydown', e => {
  if (e.key === 'Escape' && header.classList.contains('open')) {
    menu(false);
    toggle.focus();
  }
});
document.addEventListener('click', e => { if (!header.contains(e.target)) menu(false); });
header.addEventListener('focusout', e => { if (e.relatedTarget && !header.contains(e.relatedTarget)) menu(false); });
// One timeout per carousel. Don't advance in a background tab or off screen.
function rotation(region, delay, tick) {
  const button = region.querySelector('.autoplay');
  const pauseLabel = button.getAttribute('aria-label');
  const motion = matchMedia('(prefers-reduced-motion: reduce)');
  let paused = false, timer;
  let visible = !('IntersectionObserver' in window);
  function stop() { clearTimeout(timer); }
  function schedule() {
    stop();
    button.hidden = motion.matches;
    if (paused || motion.matches || !visible || document.hidden) return;
    timer = setTimeout(() => {
      tick();
      schedule();
    }, delay);
  }
  function setPaused(value) {
    paused = value;
    button.classList.toggle('paused', paused);
    button.setAttribute('aria-label', paused ? button.dataset.play : pauseLabel);
    schedule();
  }
  button.onclick = () => setPaused(!paused);
  region.addEventListener('focusin', e => {
    if (e.target !== button && e.target.matches(':focus-visible')) setPaused(true);
  });
  if ('IntersectionObserver' in window) {
    new IntersectionObserver(([entry]) => {
      visible = entry.intersectionRatio >= .45;
      schedule();
    }, {threshold: .45}).observe(region);
  }
  document.addEventListener('visibilitychange', schedule);
  motion.addEventListener('change', schedule);
  schedule();
  return {stop, schedule, pause: () => setPaused(true)};
}
const hero = document.querySelector('.hero');
if (hero) {
  const slides = [...hero.querySelectorAll('.slide')];
  const indicators = [...hero.querySelectorAll('.positions i')];
  let index = 0, start;
  const playback = rotation(hero, 7000, () => {
    const next = slides[(index + 1) % slides.length];
    if (!start && next.complete && next.naturalWidth) change(1, true);
  });
  function change(step, automatic = false) {
    hero.querySelector('.slides').classList.toggle('automatic', automatic);
    index = (index + step + slides.length) % slides.length;
    slides.forEach((s,i) => {
      s.setAttribute('aria-hidden',String(index !== i));
      indicators[i].classList.toggle('current', i === index);
    });
    if (!automatic) {
      hero.querySelector('.sr').textContent = slides[index].alt;
      playback.schedule();
    }
  }
  hero.querySelector('.controls').hidden = false;
  hero.querySelector('.prev').onclick = () => change(-1);
  hero.querySelector('.next').onclick = () => change(1);
  hero.addEventListener('keydown', e => {
    if (e.key==='ArrowRight') change(1);
    if (e.key==='ArrowLeft') change(-1);
  });
  hero.addEventListener('touchstart', e => {start=e.touches[0]; playback.stop()}, {passive:true});
  hero.addEventListener('touchcancel', () => {start=null; playback.schedule()}, {passive:true});
  hero.addEventListener('touchend', e => {
    if (!start) return;
    const dx=e.changedTouches[0].clientX-start.clientX;
    const dy=e.changedTouches[0].clientY-start.clientY;
    start = null;
    if (Math.abs(dx)>55 && Math.abs(dx)>1.5*Math.abs(dy)) change(dx<0 ? 1 : -1);
    else playback.schedule();
  });
}

if ('IntersectionObserver' in window && !matchMedia('(prefers-reduced-motion: reduce)').matches) {
  const observer = new IntersectionObserver(entries => entries.forEach(e => {
    if(e.isIntersecting) {
      e.target.classList.add('in');
      observer.unobserve(e.target);
    }
  }), {threshold:0.03});
  document.querySelectorAll('.reveal').forEach(el => {el.classList.add('motion'); observer.observe(el)});
}

const table = document.querySelector('.turntable');
if (table) {
  const dishes = [...table.querySelectorAll('figure')];
  const wheel = table.querySelector('.plates');
  const dialog = table.parentNode.querySelector('dialog');
  const labels = table.querySelector('.caption');
  const marks = table.querySelector('.marks');
  const count = dishes.length;
  let active = count > 2 ? 1 : 0;
  let lastFocus;
  const playback = rotation(table, 10000, () => {
    const next = dishes[(active+1)%count].querySelector('img');
    if (!dialog.open && count>1 && next.complete && next.naturalWidth) advance(1, true);
  });
  // Only announce user-driven changes to screen readers.
  labels.setAttribute('aria-live','off');
  const offset = i => (i-active+count+Math.floor(count/2))%count - Math.floor(count/2);
  // Fractional positions let dragging and button navigation share the same path.
  function position(progress = 0) {
    dishes.forEach((fig,i) => {
      const slot = Math.max(-2, Math.min(2, offset(i) + progress));
      fig.style.setProperty('--slot',slot);
      fig.style.setProperty('--distance',Math.abs(slot));
    });
  }
  function paint() {
    position();
    dishes.forEach((fig,i) => {
      const pos = offset(i);
      fig.dataset.pos = pos;
      const btn=fig.querySelector('button');
      const name=fig.querySelector('h3').textContent;
      btn.setAttribute('aria-label',pos===0 ? table.dataset.zoom+' – '+name : name);
      btn.tabIndex = pos===0 ? 0 : -1;
      fig.setAttribute('aria-hidden',String(Math.abs(pos)>1));
      marks.children[i].classList.toggle('on',i===active);
    });
    labels.replaceChildren(...Array.from(dishes[active].querySelector('figcaption').children, el => el.cloneNode(true)));
    if (dialog.open) fillDialog();
  }
  function advance(step, automatic = false) {
    if (!automatic) playback.pause();
    labels.setAttribute('aria-live', automatic ? 'off' : 'polite');
    const focused = wheel.contains(document.activeElement);
    active = (active+step+count)%count;
    paint();
    if (focused) dishes[active].querySelector('button').focus({preventScroll:true});
  }
  function fillDialog() {
    const picture=dishes[active].querySelector('img').cloneNode();
    picture.loading='eager';
    dialog.querySelector('.large-photo').replaceChildren(picture);
    dialog.querySelector('h3').textContent=picture.alt;
  }
  dishes.forEach((fig,i)=>{
    marks.append(document.createElement('i'));
    fig.querySelector('button').onclick=e=>{
      if (e.detail && dragged) return;
      if (i!==active) return advance(offset(i));
      playback.pause();
      lastFocus=e.currentTarget;
      fillDialog();
      dialog.showModal();
    };
  });
  dialog.addEventListener('click',e=>{if(e.target===dialog)dialog.close()});
  dialog.addEventListener('close',()=>{if(lastFocus)dishes[active].querySelector('button').focus({preventScroll:true})});
  table.querySelector('.back').onclick=()=>advance(-1);
  table.querySelector('.forward').onclick=()=>advance(1);
  table.querySelector('.turn-controls').hidden=count<2;
  table.parentNode.addEventListener('keydown',e=>{
    if (e.key==='ArrowRight'||e.key==='ArrowLeft') {
      e.preventDefault();
      advance(e.key==='ArrowRight'?1:-1);
    }
  });
  let dragged = false;
  for (const surface of [wheel,dialog.querySelector('.large-photo')]) {
    let drag;
    const zoom = surface !== wheel;
    // One dish per horizontal trackpad gesture, including its momentum.
    let distance = 0, lastWheel = 0, stepped = false;
    surface.addEventListener('wheel', e => {
      if (e.ctrlKey || Math.abs(e.deltaX) <= Math.abs(e.deltaY) || count < 2) return;
      if (e.cancelable) e.preventDefault();
      if (e.timeStamp - lastWheel > 180) {
        distance = 0;
        stepped = false;
      }
      lastWheel = e.timeStamp;
      distance += e.deltaX * (e.deltaMode === 1 ? 16 : 1);
      if (!stepped && Math.abs(distance) > 35) {
        stepped = true;
        advance(Math.sign(distance));
      }
    }, {passive:false});
    surface.addEventListener('pointerdown', e => {
      if (!e.isPrimary || e.button !== 0 || count<2) return;
      dragged = false;
      playback.stop();
      drag = {id:e.pointerId, x:e.clientX, y:e.clientY,
        width:zoom ? surface.clientWidth : dishes[active].offsetWidth};
    });
    surface.addEventListener('pointermove', e => {
      if (!drag || drag.id !== e.pointerId) return;
      const dx = e.clientX-drag.x;
      if (!dragged) {
        if (Math.abs(dx)<6 || Math.abs(dx)<Math.abs(e.clientY-drag.y)) return;
        dragged = true;
        surface.setPointerCapture(e.pointerId);
        surface.classList.add('dragging');
      }
      const progress = Math.max(-1, Math.min(1, dx/drag.width));
      if (zoom) surface.style.setProperty('--drag-angle', (progress*55)+'deg');
      else position(progress);
    });
    function finish(e) {
      if (e.type==='lostpointercapture' && e.target!==surface) return;
      if (!drag || drag.id!==e.pointerId) return;
      const dx = e.clientX-drag.x;
      const commit = e.type==='pointerup' && Math.abs(dx)>=Math.min(50,drag.width*.15);
      drag = null;
      if (!dragged) return playback.schedule();
      surface.classList.remove('dragging');
      surface.style.removeProperty('--drag-angle');
      if (commit) advance(dx<0 ? 1 : -1);
      else {
        position();
        playback.schedule();
      }
    }
    for (const type of ['pointerup','pointercancel','lostpointercapture']) {
      surface.addEventListener(type,finish);
    }
  }
  paint();
  table.classList.add('ready');
}

// Let every photo in the story open in the same album. Links also work without JS.
const album = document.querySelector('.about .album');
if (album) {
  const strip = album.querySelector('.strip');
  const earlier = album.querySelector('.earlier');
  const later = album.querySelector('.later');
  const viewer = document.querySelector('.viewer');
  const frame = viewer.querySelector('.frame');
  const caption = viewer.querySelector('.view-controls span');
  const photos = Array.from(document.querySelectorAll('.about .scene'));
  const reduce = matchMedia('(prefers-reduced-motion: reduce)');
  function updateButtons() {
    earlier.disabled = strip.scrollLeft < 2;
    later.disabled = strip.scrollLeft + strip.clientWidth >= strip.scrollWidth - 2;
  }
  function scrollAlbum(direction) {
    const stride = strip.children[1].offsetLeft - strip.children[0].offsetLeft;
    const step = Math.max(1, Math.floor((strip.clientWidth + 1) / stride));
    strip.scrollBy({left: direction * step * stride, behavior: reduce.matches ? 'instant' : 'smooth'});
  }
  earlier.onclick = () => scrollAlbum(-1);
  later.onclick = () => scrollAlbum(1);
  album.querySelector('.album-nav').hidden = false;
  strip.addEventListener('scroll', updateButtons, {passive:true});
  window.addEventListener('resize', updateButtons);
  updateButtons();

  let index = 0;
  function show(next) {
    index = (next + photos.length) % photos.length;
    const img = photos[index].querySelector('img').cloneNode();
    img.loading = 'eager';
    img.draggable = false;
    frame.replaceChildren(img);
    const count = document.createElement('small');
    count.textContent = (index + 1) + ' / ' + photos.length;
    caption.replaceChildren(count, img.alt);
  }
  if (typeof viewer.showModal === 'function') {
    photos.forEach((photo,i) => {
      photo.setAttribute('aria-haspopup','dialog');
      photo.addEventListener('click', e => {
        if (e.ctrlKey || e.metaKey || e.shiftKey || e.altKey) return;
        e.preventDefault();
        show(i);
        viewer.showModal();
      });
    });
  }
  viewer.querySelector('.dismiss').onclick = () => viewer.close();
  viewer.querySelector('.previous').onclick = () => show(index - 1);
  viewer.querySelector('.following').onclick = () => show(index + 1);
  viewer.addEventListener('keydown', e => {
    if (e.key === 'ArrowRight' || e.key === 'ArrowLeft') {
      e.preventDefault();
      show(index + (e.key === 'ArrowRight' ? 1 : -1));
    }
  });
  let origin;
  frame.onpointerdown = e => {
    if (!e.isPrimary || e.button !== 0) {origin = null; return;}
    origin = {x:e.clientX, y:e.clientY};
    frame.setPointerCapture(e.pointerId);
  };
  frame.onpointercancel = () => {origin = null;};
  frame.onpointerup = e => {
    if (!origin) return;
    const dx = e.clientX - origin.x;
    const dy = e.clientY - origin.y;
    origin = null;
    if (Math.abs(dx) > Math.max(40, Math.abs(dy) * 1.4)) show(index + (dx < 0 ? 1 : -1));
  };
}
// The review strip supports native touch scrolling, keyboard and buttons.
const rail = document.querySelector('.note-rail');
if (rail) {
  const nav = rail.nextElementSibling;
  const [prev,next] = nav.querySelectorAll('button');
  const label = nav.querySelector('span');
  const count = rail.children.length;
  const stride = () => rail.children[1].offsetLeft - rail.children[0].offsetLeft;
  function refreshReviews() {
    const visible = Math.round(rail.clientWidth/stride());
    const first = Math.max(0, Math.min(count-visible,Math.round(rail.scrollLeft/stride())));
    const range = visible === 1 ? String(first+1) : (first+1)+'–'+(first+visible);
    const value = range+' / '+count;
    if (value !== label.textContent) label.textContent = value;
    prev.disabled = first===0;
    next.disabled = first+visible>=count;
    nav.hidden = visible>=count;
  }
  function move(direction) {
    const step = Math.round(rail.clientWidth/stride());
    const i = Math.round(rail.scrollLeft/stride()) + direction*step;
    rail.scrollTo({left:i*stride(),behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'instant':'smooth'});
  }
  prev.onclick = () => move(-1);
  next.onclick = () => move(1);
  rail.classList.add('enhanced');
  rail.tabIndex = 0;
  rail.addEventListener('keydown',e=>{
    if (e.key==='ArrowRight' || e.key==='ArrowLeft') {
      e.preventDefault();
      move(e.key==='ArrowRight'?1:-1);
    }
  });
  rail.addEventListener('scroll',refreshReviews,{passive:true});
  window.addEventListener('resize',refreshReviews);
  refreshReviews();
}

const visit = document.querySelector('.visit');
if (visit) {
  const hu = document.documentElement.lang === 'hu';
  const notice = visit.querySelector('.feedback');
  let timer;
  function feedback(msg) {
    clearTimeout(timer);
    notice.textContent = msg;
    timer = setTimeout(()=>{notice.textContent=''}, 3200);
  }
  async function copy(value) {
    try {
      await navigator.clipboard.writeText(value);
      feedback(hu?'Vágólapra másolva':'Copied to clipboard');
    } catch {
      window.prompt(hu?'Másold ki az alábbi szöveget':'Copy the text below',value);
    }
  }
  visit.querySelectorAll('[data-copy]').forEach(button=>{
    button.hidden=false;
    button.onclick=()=>copy(button.previousElementSibling.textContent);
  });
  const share = visit.querySelector('[data-share]');
  share.hidden=false;
  share.onclick=async ()=>{
    const url = new URL(location.pathname,location.href).href;
    if (navigator.share) {
      try {
        await navigator.share({title:visit.querySelector('h2').textContent,text:visit.querySelector('address a').textContent,url});
        return;
      } catch (e) { if(e.name==='AbortError') return; }
    }
    await copy(url);
  };
}

