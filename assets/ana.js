// Fiyat formu: seçilenleri WhatsApp mesajına çevirir. Sitede veri saklanmaz.
(()=>{const f=document.getElementById('tek');if(!f)return;const t=f.elements.text,ilk=t.value;
f.addEventListener('submit',()=>{t.value=[ilk,...[...f.querySelectorAll('[data-a]')].filter(x=>x.value.trim()).map(x=>x.dataset.a+': '+x.value.trim())].join('\n')})})();
