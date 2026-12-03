const menu = document.querySelector('#menu-toggle');
menu?.addEventListener('click', () => {
  const open = document.querySelector('.sidebar').classList.toggle('is-open');
  menu.setAttribute('aria-expanded', String(open));
});
document.addEventListener('keydown', event => {
  if (event.key === 'Escape') {
    document.querySelector('.sidebar').classList.remove('is-open');
    menu?.setAttribute('aria-expanded', 'false');
  }
});
const search = document.querySelector('#catalog-search');
search?.addEventListener('input', () => {
  const query = search.value.trim().toLowerCase();
  let count = 0;
  document.querySelectorAll('.catalog').forEach(group => {
    let matches = 0;
    group.querySelectorAll('li').forEach(row => {
      const match = row.textContent.toLowerCase().includes(query);
      row.hidden = !match;
      matches += Number(match);
    });
    group.hidden = matches === 0;
    if (query && matches) group.open = true;
    count += matches;
  });
  document.querySelector('#search-status').textContent = query ? `找到 ${count} 个主题` : '';
});
function carriers(type, exponent) {
  const ni = 1e10;
  const doping = type === 'i' ? 0 : 10 ** exponent;
  const majority = (doping + Math.hypot(doping, 2 * ni)) / 2;
  const minority = ni * ni / majority;
  const n = type === 'p' ? minority : majority;
  const p = type === 'p' ? majority : minority;
  return { n, p, doping, ef: 8.617333262e-5 * 300 * Math.log(n / ni) };
}
const superscript = value => String(value).split('').map(c => ({'-':'⁻','0':'⁰','1':'¹','2':'²','3':'³','4':'⁴','5':'⁵','6':'⁶','7':'⁷','8':'⁸','9':'⁹'}[c] || c)).join('');
function scientific(value) {
  const [mantissa, power] = value.toExponential(3).split('e');
  return `${mantissa} × 10${superscript(Number(power))}`;
}
function updateLab() {
  const type = document.querySelector('#dopant').value;
  const slider = document.querySelector('#density');
  slider.disabled = type === 'i';
  const result = carriers(type, Number(slider.value));
  document.querySelector('#dopant-value').textContent = result.doping ? `${scientific(result.doping)} cm⁻³` : '0 cm⁻³';
  document.querySelector('#electron-value').textContent = scientific(result.n);
  document.querySelector('#hole-value').textContent = scientific(result.p);
  document.querySelector('#fermi-value').textContent = (result.ef >= 0 ? '+' : '') + result.ef.toFixed(3);
  for (const [id, value] of [['n-bar', result.n], ['p-bar', result.p]]) {
    document.getElementById(id).setAttribute('width', String(Math.max(0, Math.min(480, (Math.log10(value) - 3) / 15 * 480))));
  }
}
if (document.querySelector('#dopant')) {
  document.querySelector('#dopant').addEventListener('change', updateLab);
  document.querySelector('#density').addEventListener('input', updateLab);
  updateLab();
}
