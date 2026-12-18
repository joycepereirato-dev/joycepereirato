
/* Endereços antigos (#paciente, #profissionais, #diario) levam às páginas novas */
(function(){
  var m={'#paciente':'/paciente/','#ficha':'/paciente/','#profissionais':'/profissionais/','#gratuitos':'/profissionais/','#materiais-gratuitos':'/profissionais/','#diario':'/diario/','#cuidadores':'/diario/'};
  function go(){if(m[location.hash]&&(location.pathname==='/'||location.pathname==='/index.html'))location.replace(m[location.hash])}
  go();window.addEventListener('hashchange',go);
})();

/* Voltar: retorna à página anterior do site quando houver */
(function(){
  [].slice.call(document.querySelectorAll('[data-back]')).forEach(function(a){
    a.addEventListener('click',function(e){
      try{if(document.referrer&&new URL(document.referrer).origin===location.origin&&history.length>1){e.preventDefault();history.back()}}catch(_){}
    });
  });
})();

/* Instagram: publicações recentes, atualizadas sozinhas.
   Para ligar: crie um feed gratuito em https://behold.so conectado ao @joycepereirato,
   copie o endereço JSON do feed e cole em IG_FEED (ex.: 'https://feeds.behold.so/XXXX'). */
(function(){
  var IG_FEED='';
  var grid=document.getElementById('ig-grid');if(!grid||!IG_FEED||!window.fetch)return;
  fetch(IG_FEED).then(function(r){return r.json()}).then(function(d){
    var posts=(Array.isArray(d)?d:(d.posts||[])).slice(0,6);if(!posts.length)return;
    posts.forEach(function(p){
      var src=(p.sizes&&p.sizes.medium&&p.sizes.medium.mediaUrl)||p.thumbnailUrl||p.mediaUrl;if(!src)return;
      var a=document.createElement('a');a.href=p.permalink||'https://www.instagram.com/joycepereirato/';a.target='_blank';a.rel='noopener';
      var img=document.createElement('img');img.src=src;img.loading='lazy';img.alt=(p.prunedCaption||p.caption||'Publicação no Instagram').slice(0,120);
      a.appendChild(img);grid.appendChild(a);
    });
    grid.hidden=false;
  }).catch(function(){});
})();

/* Dúvidas: a conversa começa curta e vai crescendo, uma mensagem de cada vez,
   quando o quadro aparece na tela. Se a pessoa já passou da conversa, mostra tudo de uma vez. */
(function(){
  var chat=document.querySelector('.chat');if(!chat)return;
  if(!('IntersectionObserver' in window))return;
  if(window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches)return;
  var msgs=[].slice.call(chat.querySelectorAll('.msg'));if(!msgs.length)return;
  chat.classList.add('anim');
  var typing=document.createElement('div');typing.className='typing';typing.setAttribute('aria-hidden','true');
  typing.innerHTML='<small>Joyce está digitando</small><span class="dots"><i></i><i></i><i></i></span>';
  msgs[0].parentNode.insertBefore(typing,msgs[0]);
  var i=0,started=false;
  function passou(){return chat.getBoundingClientRect().bottom<0}
  function tudo(){typing.classList.remove('on');msgs.forEach(function(m){m.classList.add('show')});i=msgs.length}
  function proxima(){
    if(i>=msgs.length){typing.classList.remove('on');return}
    if(passou()){tudo();return}
    var m=msgs[i];
    if(m.classList.contains('a')){
      m.parentNode.insertBefore(typing,m);typing.classList.add('on');
      setTimeout(function(){typing.classList.remove('on');m.classList.add('show');i++;setTimeout(proxima,700)},900);
    }else{m.classList.add('show');i++;setTimeout(proxima,600)}
  }
  new IntersectionObserver(function(es,obs){
    es.forEach(function(e){if(e.isIntersecting&&!started){started=true;obs.disconnect();proxima()}});
  },{rootMargin:'0px 0px -20% 0px'}).observe(chat);
  window.addEventListener('scroll',function(){if(started&&i<msgs.length&&passou())tudo()},{passive:true});
})();

/* A ficha só abre com a senha: o link está criptografado (AES-GCM, chave derivada da senha com PBKDF2). */
(function(){
  var ENC={"s": "DscBWHSrrg92lidyWIRWSA==", "i": "OnBXSmf777lCMKuf", "c": "V90IQysCGoDG61bI4DVhXRW93bg8sL3dPZdutbE69+7shGhOUi9BtP561lS2FkpDnPHHVFsaaPGjML0Xh8pJNB5tGPIBQV7Hg083yv889BofO66icUgRmJOa/T5BvAuw90pw7sY=", "n": 200000};
  if(!document.getElementById('gate'))return;
  function b64(s){var b=atob(s),u=new Uint8Array(b.length);for(var i=0;i<b.length;i++)u[i]=b.charCodeAt(i);return u}
  var gate=document.getElementById('gate'),form=document.getElementById('gate-form'),pass=document.getElementById('gate-pass'),
      err=document.getElementById('gate-err'),ok=document.getElementById('gate-ok'),link=document.getElementById('gate-link'),
      submit=document.getElementById('gate-submit'),last=null;
  function open(e){e.preventDefault();last=e.currentTarget;gate.hidden=false;err.hidden=true;
    if(ok.hidden){form.hidden=false;setTimeout(function(){pass.focus()},30)}else{link.focus()}}
  function close(){gate.hidden=true;if(last)last.focus()}
  [].slice.call(document.querySelectorAll('[data-ficha]')).forEach(function(a){a.addEventListener('click',open)});
  document.getElementById('gate-close').addEventListener('click',close);
  gate.addEventListener('click',function(e){if(e.target===gate)close()});
  document.addEventListener('keydown',function(e){if(e.key==='Escape'&&!gate.hidden)close()});
  form.addEventListener('submit',function(e){
    e.preventDefault();err.hidden=true;
    var pw=pass.value.trim().toLowerCase();if(!pw)return;
    if(!(window.crypto&&crypto.subtle)){err.textContent='Este navegador não conseguiu verificar a senha. Peça o link da ficha pelo WhatsApp.';err.hidden=false;return}
    submit.disabled=true;submit.textContent='Verificando…';
    crypto.subtle.importKey('raw',new TextEncoder().encode(pw),'PBKDF2',false,['deriveKey'])
    .then(function(k){return crypto.subtle.deriveKey({name:'PBKDF2',salt:b64(ENC.s),iterations:ENC.n,hash:'SHA-256'},k,{name:'AES-GCM',length:256},false,['decrypt'])})
    .then(function(key){return crypto.subtle.decrypt({name:'AES-GCM',iv:b64(ENC.i)},key,b64(ENC.c))})
    .then(function(buf){link.href=new TextDecoder().decode(buf);form.hidden=true;ok.hidden=false;link.focus()})
    .catch(function(){err.textContent='Senha incorreta. Confira a senha que enviei pelo WhatsApp e tente de novo.';err.hidden=false;pass.select()})
    .then(function(){submit.disabled=false;submit.textContent='Continuar'});
  });
})();


/* Sinais + copiar contatos */
(function(){
  if(!document.getElementById('sig-res'))return;
  var boxes=[].slice.call(document.querySelectorAll('.sig input[type=checkbox]'));
  var ZAP='https://wa.me/5581996695830?text=';
  var n=document.getElementById('n'),res=document.getElementById('sig-res'),lvl=document.getElementById('level'),
      segs=[].slice.call(res.querySelectorAll('.segs i')),msg=document.getElementById('msg'),cta=document.getElementById('cta-sinais');
  function upd(anim){
    var on=boxes.filter(function(b){return b.checked}),c=on.length;
    var nomes=on.map(function(b){return b.parentNode.querySelector('b').textContent.toLowerCase()});
    var txt='Oi, Joyce! Fiz o teste de sinais no seu site e marquei '+c+(c===1?' sinal: ':' sinais: ')+nomes.join(', ')+'. Gostaria de conversar sobre o meu familiar.';
    cta.href=ZAP+encodeURIComponent(txt);
    /* peso: banho/vestir/comida e horários/datas/remédios/dinheiro = 3 (já indicam avaliação sozinhos), demais = 1 */
    var score=on.reduce(function(t,b){return t+(+b.getAttribute('data-w')||1)},0);
    var avd=document.getElementById('s2').checked,conf=document.getElementById('s5').checked;
    n.textContent=c;segs.forEach(function(s,i){s.classList.toggle('on',i<c)});
    if(c===0){res.setAttribute('data-level','0');lvl.textContent='Seu resultado';msg.textContent='Marque acima o que você tem percebido. O resultado aparece aqui.';cta.hidden=true}
    else if(avd){res.setAttribute('data-level','2');lvl.textContent='Procure avaliação';msg.textContent='Precisar de ajuda no banho, no vestir e não conseguir mais preparar a comida é perda de independência no dia a dia. Uma avaliação em casa deve ser feita o quanto antes.';cta.hidden=false}
    else if(conf){res.setAttribute('data-level','2');lvl.textContent='Procure avaliação';msg.textContent='Confundir horários, datas, remédios ou dinheiro pode colocar a segurança em risco, principalmente com os remédios. Esse sinal já indica uma avaliação.';cta.hidden=false}
    else if(score>=3){res.setAttribute('data-level','2');lvl.textContent='Procure avaliação';msg.textContent=conf?'Confusão com horários, datas, remédios ou dinheiro, junto com outros sinais, já pede uma avaliação. Vamos conversar sobre por onde começar.':'Esses sinais já interferem na rotina. Vamos conversar sobre por onde começar.';cta.hidden=false}
    else{res.setAttribute('data-level','1');lvl.textContent='Fique atento';msg.textContent=conf?'Confundir horários, datas, remédios ou dinheiro merece atenção, principalmente pela segurança com os remédios. Uma avaliação ajuda a entender essa mudança cedo.':'Vale observar com atenção. Uma avaliação em casa ajuda a entender essas mudanças cedo.';cta.hidden=false}
    if(anim){res.classList.remove('pulse');void res.offsetWidth;res.classList.add('pulse')}
  }
  boxes.forEach(function(b){b.addEventListener('change',function(){upd(true)})});upd(false);
})();

(function(){
  [].slice.call(document.querySelectorAll('.copy')).forEach(function(btn){
    btn.addEventListener('click',function(){
      var t=btn.getAttribute('data-copy');
      function done(){btn.textContent='Copiado';btn.classList.add('ok');setTimeout(function(){btn.textContent='Copiar';btn.classList.remove('ok')},1800)}
      function fallback(){var el=btn.parentNode.querySelector('.v');var r=document.createRange();r.selectNodeContents(el);var s=getSelection();s.removeAllRanges();s.addRange(r);btn.textContent='Selecionado'}
      try{navigator.clipboard.writeText(t).then(done,fallback)}catch(e){fallback()}
    });
  });
})();

/* Carrossel de materiais: passa sozinho, com setas e pontos */
(function(){
  var c=document.querySelector('.carrossel');if(!c)return;
  var tr=c.querySelector('.trilho'),sl=[].slice.call(c.querySelectorAll('.slide')),pt=[].slice.call(c.querySelectorAll('.pontos button'));
  var i=0,t=null,reduz=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
  function ir(n){i=(n+sl.length)%sl.length;tr.scrollTo({left:sl[i].offsetLeft,behavior:reduz?'auto':'smooth'});marca()}
  function marca(){pt.forEach(function(b,k){if(k===i)b.setAttribute('aria-current','true');else b.removeAttribute('aria-current')})}
  function play(){if(reduz)return;parar();t=setInterval(function(){ir(i+1)},4500)}
  function parar(){if(t)clearInterval(t);t=null}
  c.querySelector('.ant').addEventListener('click',function(){ir(i-1);play()});
  c.querySelector('.prox').addEventListener('click',function(){ir(i+1);play()});
  pt.forEach(function(b,k){b.addEventListener('click',function(){ir(k);play()})});
  var sc;tr.addEventListener('scroll',function(){clearTimeout(sc);sc=setTimeout(function(){var n=Math.round(tr.scrollLeft/tr.clientWidth);if(n!==i){i=n;marca()}},80)},{passive:true});
  c.addEventListener('mouseenter',parar);c.addEventListener('mouseleave',play);
  tr.addEventListener('touchstart',parar,{passive:true});tr.addEventListener('touchend',function(){setTimeout(play,3000)},{passive:true});
  document.addEventListener('visibilitychange',function(){document.hidden?parar():play()});
  marca();play();
})();

/* App: registra o modo aplicativo e mostra o botão de instalar quando o celular permite */
(function(){
  if('serviceWorker' in navigator){window.addEventListener('load',function(){navigator.serviceWorker.register('/sw.js').catch(function(){})})}
  var box=document.getElementById('app-box'),btn=document.getElementById('app-instalar'),dica=document.getElementById('app-dica');
  if(!box)return;
  var instalado=(window.matchMedia&&matchMedia('(display-mode: standalone)').matches)||navigator.standalone;
  if(instalado)return;
  var pedido=null;
  window.addEventListener('beforeinstallprompt',function(e){e.preventDefault();pedido=e;box.hidden=false});
  btn.addEventListener('click',function(){
    if(pedido){pedido.prompt();pedido.userChoice.then(function(){pedido=null;box.hidden=true})}
  });
  var ios=/iphone|ipad|ipod/i.test(navigator.userAgent)&&!window.MSStream;
  if(ios){box.hidden=false;btn.hidden=true;dica.textContent='No Safari, toque em Compartilhar e depois em "Adicionar à Tela de Início".'}
  window.addEventListener('appinstalled',function(){box.hidden=true});
})();
