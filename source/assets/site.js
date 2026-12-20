(function(){
  // Dropdown menus (click/tap and keyboard; hover on desktop)
  var dds=[].slice.call(document.querySelectorAll('.dd'));
  function closeAll(except){dds.forEach(function(d){if(d!==except){d.classList.remove('open');d.querySelector('.ddb').setAttribute('aria-expanded','false');}});}
  dds.forEach(function(d){
    var b=d.querySelector('.ddb');
    var t=null,hov=window.matchMedia('(hover:hover) and (pointer:fine)');
    function show(){clearTimeout(t);closeAll(d);d.classList.add('open');b.setAttribute('aria-expanded','true');}
    function hide(){clearTimeout(t);d.classList.remove('open');b.setAttribute('aria-expanded','false');}
    // Click: with a mouse the menu is already open from hovering, so a click keeps it open instead of shutting it
    b.addEventListener('click',function(e){e.stopPropagation();if(hov.matches||!d.classList.contains('open'))show();else hide();});
    // If another menu is already open, wait a moment before switching, so cutting across a neighbouring heading on the way into a menu doesn't swap menus
    d.addEventListener('mouseenter',function(){if(!hov.matches)return;clearTimeout(t);var other=dds.some(function(x){return x!==d&&x.classList.contains('open');});if(other)t=setTimeout(show,180);else show();});
    // Short delay before closing so a slightly wobbly move towards the menu doesn't shut it
    d.addEventListener('mouseleave',function(){if(hov.matches){clearTimeout(t);if(d.classList.contains('open'))t=setTimeout(hide,300);}});
    d.querySelector('.ddp').addEventListener('click',function(e){e.stopPropagation();});
  });
  document.addEventListener('click',function(){closeAll();});
  document.addEventListener('keydown',function(e){if(e.key==='Escape')closeAll();});
  // Mobile menu
  var bg=document.querySelector('.burger'),mn=document.getElementById('mnav');
  if(bg&&mn)bg.addEventListener('click',function(){var o=mn.hasAttribute('hidden');if(o)mn.removeAttribute('hidden');else mn.setAttribute('hidden','');bg.setAttribute('aria-expanded',o);});
  // Open now (UK time)
  try{
    var H={1:[9,18],2:[9,18],3:[9,18],4:[9,18],5:[9,18],6:[9,14]};
    var p=new Intl.DateTimeFormat('en-GB',{timeZone:'Europe/London',weekday:'short',month:'numeric',day:'numeric',hour:'numeric',minute:'numeric',hour12:false}).formatToParts(new Date());
    var g=function(t){return (p.find(function(x){return x.type===t;})||{}).value;};
    var wd={Mon:1,Tue:2,Wed:3,Thu:4,Fri:5,Sat:6,Sun:0}[g('weekday')],h=parseInt(g('hour'),10)+parseInt(g('minute'),10)/60,t=H[wd];
    // Bank holiday closures (month-day)
    var hol={'12-25':1,'12-28':1}[g('month')+'-'+g('day')];
    if(hol)t=null;
    var open=t&&h>=t[0]&&h<t[1];
    var txt=open?'Open now · until '+(t[1]>12?t[1]-12+'pm':t[1]+'am'):(hol?'Closed today for the holiday':'Closed now');
    document.querySelectorAll('[data-open-label]').forEach(function(el){el.innerHTML='<span class="open-dot'+(open?'':' closed')+'"></span> '+txt;});
  }catch(e){}
  // Finder
  var f=document.querySelector('[data-finder]');
  if(f)f.addEventListener('submit',function(e){e.preventDefault();location.href=f.querySelector('select').value;});
  // Map click-to-load
  document.querySelectorAll('[data-load-map]').forEach(function(b){b.addEventListener('click',function(){var box=b.closest('[data-map]');box.innerHTML='<iframe title="Map showing Burnham Health Pharmacy" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="'+box.getAttribute('data-map')+'"></iframe>';});});
  // Blog filters
  var fl=document.querySelectorAll('[data-cat]');
  document.querySelectorAll('.filters .chip').forEach(function(c){c.addEventListener('click',function(){var k=c.getAttribute('data-cat');
    document.querySelectorAll('.filters .chip').forEach(function(x){x.setAttribute('aria-pressed',x===c);});
    document.querySelectorAll('[data-posts] .post').forEach(function(p){p.style.display=(k==='all'||p.getAttribute('data-cat')===k)?'':'none';});});});
  // Online booking (Scripter). Link is set in assets/config.js
  var bw=document.querySelector('[data-booking]'),u=(window.SITE_CONFIG||{}).bookingUrl;
  if(u&&/^https:\/\//.test(u)){
    // Every "Book" link on the site opens the online booking page in a new tab
    document.querySelectorAll('a[href="/booking/"],a[href$="booking/index.html"]').forEach(function(a){a.href=u;a.target='_blank';a.rel='noopener';});
    if(bw){
      var bl=document.querySelector('[data-booking-lead]');if(bl)bl.textContent='Choose your service and a time that suits you online, or call us and we will book you in.';
      var fb=bw.querySelector('.bk-fallback');
      bw.insertAdjacentHTML('afterbegin','<div class="bk-fallback" style="margin-bottom:18px"><h2>Book online</h2><p>Pick your service and a time that suits you. Our secure online booking opens in a new tab.</p><div class="btns"><a class="btn btn-g" href="'+u+'" target="_blank" rel="noopener">Book online now</a></div></div>');
      if(fb){var h=fb.querySelector('h2');if(h)h.textContent='Prefer to call or email?';}
    }
  }
  // Make every "Book" button go straight to the booking page diary
})();
(function(){
  var box=document.querySelector('[data-checker]');if(!box)return;
  var data=JSON.parse(box.getAttribute('data-checker')),sel=box.querySelector('select'),out=box.querySelector('.ck-out');
  var vl={};box.querySelectorAll('[data-vlinks] a').forEach(function(a){vl[a.getAttribute('data-v')]=a;});
  var gl={};box.querySelectorAll('[data-glinks] a').forEach(function(a){gl[a.getAttribute('data-g')]=a;});
  var M={high:'High risk. Anti-malaria tablets are strongly advised.',some:'Present in some areas. Tablets may be advised depending on where you go.',low:'Low risk in most tourist areas. Tablets are rarely needed, but we will check your route.',none:'No malaria risk for most travellers.'};
  var Y={required:'A yellow fever certificate is required to enter. We are a registered Yellow Fever Centre and issue it at your appointment.',recommended:'Yellow fever vaccine is recommended for most areas. A certificate may be needed if you arrive from another risk country.',areas:'Yellow fever vaccine is recommended for some areas (for example the Amazon). A certificate may be needed for onward travel.','from-risk':'A yellow fever certificate is only needed if you arrive from, or transit through, a yellow fever risk country.',none:'No yellow fever requirement.'};
  function chips(codes){var w=document.createElement('div');w.className='chips';codes.split('').forEach(function(c){if(vl[c])w.appendChild(vl[c].cloneNode(true));});return w;}
  function el(t,cls,txt){var e=document.createElement(t);if(cls)e.className=cls;if(txt)e.textContent=txt;return e;}
  sel.addEventListener('change',function(){
    out.innerHTML='';var d=data[sel.value];if(!d)return;
    var card=el('div','ck-card');card.appendChild(el('h2','', 'Travelling to '+d.n));
    card.appendChild(el('h3','','Usually recommended'));card.appendChild(chips(d.c.replace('Y','')+(d.y==='required'||d.y==='recommended'?'Y':'')));
    if(d.s){var s=d.s;if(d.y==='required'||d.y==='recommended')s=s.replace('Y','');card.appendChild(el('h3','','Sometimes recommended (depends on your trip)'));card.appendChild(chips(s));}
    card.appendChild(el('h3','','Malaria'));card.appendChild(el('p','',M[d.m]));
    card.appendChild(el('h3','','Yellow fever'));card.appendChild(el('p','',Y[d.y]));
    var b=el('div','btns');var bk=document.querySelector('.hero .btn-m');if(bk){var x=bk.cloneNode(true);x.lastChild.textContent=' Book a travel consultation';b.appendChild(x);}
    if(d.g&&gl[d.g]){var g=gl[d.g].cloneNode(true);g.className='btn btn-o';b.appendChild(g);}
    card.appendChild(b);out.appendChild(card);
  });
})();
(function(){
  // BMI checker (weight management page). NHS adult bands; NICE lower thresholds for some ethnic backgrounds.
  var box=document.querySelector('[data-bmi]');if(!box)return;
  var f=box.querySelector('form'),out=box.querySelector('.bmi-out'),err=box.querySelector('.bmi-err');
  function v(n){var x=parseFloat(f.elements[n].value);return isNaN(x)?null:x;}
  function units(){return f.querySelector('input[name=u]:checked').value;}
  function setUnits(){var i=units()==='i';box.querySelectorAll('.bmi-m').forEach(function(e){e.hidden=i;});box.querySelectorAll('.bmi-i').forEach(function(e){e.hidden=!i;});err.hidden=true;}
  [].forEach.call(f.elements.u,function(r){r.addEventListener('change',setUnits);});
  function fail(m){err.textContent=m;err.hidden=false;out.hidden=true;}
  f.addEventListener('submit',function(e){
    e.preventDefault();var cm,kg;
    if(units()==='m'){cm=v('cm');kg=v('kg');}
    else{var ft=v('ft'),inch=v('in')||0,st=v('st'),lb=v('lb')||0;if(ft===null||st===null)return fail('Please enter your height in feet and inches, and your weight in stones and pounds.');cm=(ft*12+inch)*2.54;kg=(st*14+lb)*0.45359237;}
    if(cm===null||kg===null)return fail('Please enter your height and weight.');
    if(cm<100||cm>250)return fail('Please check your height. It should be between 100 cm and 250 cm (3 ft 3 in to 8 ft 2 in).');
    if(kg<30||kg>300)return fail('Please check your weight. It should be between 30 kg and 300 kg (4 st 10 lb to 47 st).');
    err.hidden=true;
    var bmi=kg/Math.pow(cm/100,2),b=Math.round(bmi*10)/10,eth=f.elements.eth.checked;
    var ow=eth?23:25,ob=eth?27.5:30,band,msg,z;
    if(b<18.5){z=1;band='Underweight';msg='Your BMI is below the healthy range. Being underweight can affect your health, so it is worth speaking to your GP or one of our pharmacists. Weight loss treatment would not be appropriate.';}
    else if(b<ow){z=2;band='Healthy weight';msg='Your BMI is in the healthy range. Keep it up with a balanced diet and regular activity.';}
    else if(b<ob){z=3;band='Overweight';msg='Your BMI is above the healthy range. Losing even a small amount of weight can lower your risk of conditions such as type 2 diabetes and heart disease. A consultation can help you find a plan that works for you.';}
    else if(b<40){z=4;band='Obese';msg='Your BMI is in the obese range, which raises the risk of conditions such as type 2 diabetes, high blood pressure and heart disease. A consultation with our pharmacist is a good next step to talk through your options.';}
    else{z=5;band='Severely obese';msg='Your BMI is in the severely obese range. We recommend talking to a health professional about support. Our pharmacist can see you, and may also suggest you speak to your GP.';}
    if(eth&&z>2)msg+=' This uses the lower thresholds for your family background.';
    out.querySelector('.bmi-num b').textContent=b.toFixed(1);
    out.querySelector('.bmi-band').textContent=band;out.querySelector('.bmi-msg').textContent=msg;
    out.className='bmi-out z'+z;
    // Marker position: scale runs from BMI 15 to 45
    var pct=Math.max(0,Math.min(100,(b-15)/30*100));out.querySelector('.bmi-pin').style.left=pct+'%';
    var bar=out.querySelectorAll('.bmi-bar i'),edges=[15,18.5,ow,ob,40,45];
    var lab=out.querySelectorAll('.bmi-scale span');bar.forEach(function(el,k){var w=((edges[k+1]-edges[k])/30*100)+'%';el.style.width=w;if(lab[k])lab[k].style.width=w;});
    out.hidden=false;
  });
})();
(function(){
  // Cookie consent + Google Analytics 4. GA only loads after the visitor clicks Accept.
  // Measurement ID is set in assets/config.js (gaId). Choice is kept in localStorage.
  var id=(window.SITE_CONFIG||{}).gaId,K='bhp-consent',loaded=false;
  if(!id||!/^G-[A-Z0-9]+$/.test(id))return;
  function get(){try{return localStorage.getItem(K);}catch(e){return null;}}
  function set(v){try{localStorage.setItem(K,v);}catch(e){}}
  window.dataLayer=window.dataLayer||[];
  function gtag(){dataLayer.push(arguments);}
  window.gtag=gtag;
  gtag('consent','default',{analytics_storage:'denied',ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied'});
  function load(){
    gtag('consent','update',{analytics_storage:'granted'});
    if(loaded)return;loaded=true;
    var s=document.createElement('script');s.async=true;s.src='https://www.googletagmanager.com/gtag/js?id='+id;document.head.appendChild(s);
    gtag('js',new Date());gtag('config',id);
  }
  function clearGa(){
    // Remove Google Analytics cookies if the visitor withdraws consent
    var host=location.hostname.replace(/^www\./,'');
    document.cookie.split(';').forEach(function(c){var n=c.split('=')[0].trim();if(/^_ga/.test(n)){['',host,'.'+host].forEach(function(d){document.cookie=n+'=; expires=Thu, 01 Jan 1970 00:00:00 GMT; path=/'+(d?'; domain='+d:'');});}});
  }
  var bar=null;
  function hideBar(){if(bar){bar.remove();bar=null;}}
  function showBar(){
    if(bar)return;
    bar=document.createElement('div');bar.className='cookie';bar.setAttribute('role','region');bar.setAttribute('aria-label','Cookie choice');
    bar.innerHTML='<p><b>Can we use analytics cookies?</b> They help us see which pages are useful so we can improve the website. We never use them for advertising. <a href="/privacy-policy/">Read more</a></p><div class="cookie-b"><button type="button" class="btn btn-g" data-c="yes">Accept</button><button type="button" class="btn btn-o" data-c="no">Reject</button></div>';
    bar.addEventListener('click',function(e){var b=e.target.closest('[data-c]');if(!b)return;
      if(b.getAttribute('data-c')==='yes'){set('granted');load();}
      else{var was=get()==='granted';set('denied');gtag('consent','update',{analytics_storage:'denied'});clearGa();if(was&&loaded){location.reload();return;}}
      hideBar();});
    document.body.appendChild(bar);
  }
  var c=get();
  if(c==='granted')load();else if(c!=='denied')showBar();
  document.addEventListener('click',function(e){var a=e.target.closest('[data-cookie-settings]');if(!a)return;e.preventDefault();showBar();});
})();
(function(){
  // Christmas banner: shows from 1 December to 1 January (UK date), then hides itself. Closing it hides it for the rest of the season.
  try{
    var p=new Intl.DateTimeFormat('en-GB',{timeZone:'Europe/London',year:'numeric',month:'numeric',day:'numeric'}).formatToParts(new Date());
    var g=function(t){return parseInt((p.find(function(x){return x.type===t;})||{}).value,10);};
    var m=g('month'),d=g('day'),y=g('year');
    if(!(m===12||(m===1&&d===1)))return;
    var season=m===12?y:y-1,key='bhp-xmas-'+season;
    try{if(localStorage.getItem(key))return;}catch(e){}
    var b=document.createElement('div');b.className='xmas';b.setAttribute('role','region');b.setAttribute('aria-label','Season\u2019s greetings');
    var flakes='';for(var i=0;i<14;i++)flakes+='<span class="xm-s" aria-hidden="true" style="left:'+(3+i*7)+'%;animation-duration:'+(5+(i*37%5))+'s;animation-delay:-'+(i*53%6)+'s">\u2744</span>';
    b.innerHTML=flakes+'<div class="wrap"><span class="xm-i" aria-hidden="true">\uD83C\uDF84</span><p><b>Merry Christmas</b> and a happy New Year from all of us at Burnham Health Pharmacy<span class="xm-h">Closed Christmas Day (Fri 25 Dec) and Mon 28 Dec. Open as usual Sat 26 Dec, 9am to 2pm.</span></p><span class="xm-i" aria-hidden="true">\uD83C\uDF81</span><button type="button" class="xm-x" aria-label="Close Christmas message">\u00D7</button></div>';
    b.querySelector('.xm-x').addEventListener('click',function(){b.remove();try{localStorage.setItem(key,'1');}catch(e){}});
    var skip=document.querySelector('.skip');
    if(skip&&skip.parentNode===document.body)skip.insertAdjacentElement('afterend',b);else document.body.insertBefore(b,document.body.firstChild);
  }catch(e){}
})();
