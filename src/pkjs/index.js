var key = 'circuit-heart.size';
function send(size) {
  Pebble.sendAppMessage({CircuitSize: Number(size)});
}
Pebble.addEventListener('ready', function () {
  var size = localStorage.getItem(key);
  if (/^[012]$/.test(size)) send(size);
});
Pebble.addEventListener('showConfiguration', function () {
  var size = localStorage.getItem(key);
  var ja = /^ja/i.test(navigator.language || '');
  var labels = ja ? ['小','標準','大'] : ['Small','Standard','Large'];
  var page = '<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">' +
    '<style>body{font:17px system-ui;margin:24px;color:#14253c;background:#f4f6f9}h1{font-size:21px}label,button{display:block;padding:16px;background:white;margin:10px 0;border-radius:10px}button{width:100%;background:#12458c;color:white;border:none;font:inherit}input{margin-right:12px}</style>' +
    '<h1>Circuit Heart Mechanical</h1><p>' + (ja?'基板の小窓のサイズ':'Circuit window size') + '</p>' +
    labels.map(function (label,i) {
      return '<label><input type="radio" name="size" value="'+i+'" '+
        (String(i)===(size || '0')?'checked':'')+'>'+label+' · '+[73,93,107][i]+' px</label>';
    }).join('') +
    '<button onclick="save()">'+(ja?'保存':'Save')+'</button><script>function save(){' +
    'var m=/[?&]return_to=([^&]+)/.exec(location.search);' +
    'location.href=(m?decodeURIComponent(m[1]):"pebblejs://close#")+document.querySelector("input:checked").value;}</script>';
  Pebble.openURL('data:text/html;charset=utf-8,'+encodeURIComponent(page));
});
Pebble.addEventListener('webviewclosed', function (e) {
  if (!/^[012]$/.test(e.response)) return;
  localStorage.setItem(key, String(e.response));
  send(e.response);
});
