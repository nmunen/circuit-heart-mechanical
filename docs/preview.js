const byId = id => document.getElementById(id);
const mapping = [
  ['small.png',115,6,206,2],
  ['dial.png',110,8,211,3],
  ['large.png',105,10,217,4]
];
const weights = [32,16,8,4,2,1];
const leds = weights.map(weight => {
  const dot = document.createElementNS('http://www.w3.org/2000/svg','circle');
  byId('lights').append(dot);
  const bit = document.createElement('span');
  bit.textContent = weight;
  byId('bits').append(bit);
  return {dot,bit,weight};
});
const params = new URLSearchParams(location.search);
const sizes = Array.from(document.querySelectorAll('input[name=size]'));
function resize(index) {
  const [file,x,step,y,r] = mapping[index];
  byId('plate').src = file;
  sizes[index].checked = true;
  leds.forEach(({dot},i) => {
    dot.setAttribute('cx',x+step*i);
    dot.setAttribute('cy',y);
    dot.setAttribute('r',r);
  });
}
sizes.forEach((radio,i) => radio.onchange = () => resize(i));
resize(0);

const labels = Array.from(document.querySelectorAll('[data-ja]'), el => [el,el.textContent]);
function language(ja) {
  document.documentElement.lang = ja ? 'ja' : 'en';
  byId('lang').textContent = ja ? 'English' : '日本語';
  labels.forEach(([el,en]) => el.textContent = ja ? el.dataset.ja : en);
  byId('hands').setAttribute('aria-label',ja?'現在時刻のプレビュー':'Live watch preview');
}
language(params.has('lang') ? params.get('lang')==='ja' : navigator.language.startsWith('ja'));
byId('lang').onclick = () => {
  const ja = document.documentElement.lang !== 'ja';
  language(ja);
  if (location.protocol.startsWith('http')) history.replaceState(null,'','?lang='+(ja?'ja':'en'));
};
function draw(now) {
  const m = now.getMinutes(), s = now.getSeconds();
  byId('hour').setAttribute('transform','rotate('+((now.getHours()%12)*30+m/2)+')');
  byId('minute').setAttribute('transform','rotate('+m*6+')');
  const lit = [];
  for (const {dot,bit,weight} of leds) {
    const on = Boolean(s & weight);
    dot.style.display = on ? '' : 'none';
    bit.classList.toggle('on',on);
    if (on) lit.push(weight);
  }
  byId('math').textContent = lit.length > 1 ? lit.join(' + ')+' =' : '';
  byId('secondsValue').textContent = String(s).padStart(2,'0');
}
let timer;
function tick() {
  clearTimeout(timer);
  if (document.hidden) return;
  draw(new Date());
  timer = setTimeout(tick,1000-Date.now()%1000);
}
document.addEventListener('visibilitychange',tick);
window.addEventListener('pageshow',tick);
tick();
