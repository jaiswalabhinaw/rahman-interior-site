(function(){
  const slides=[...document.querySelectorAll('.hero-slides img')];
  if(slides.length>1){let k=0;setInterval(()=>{slides[k].classList.remove('on');k=(k+1)%slides.length;slides[k].classList.add('on');},4000);}
  const burger=document.querySelector('.burger'),menu=document.getElementById('menu');
  if(burger&&menu){
    burger.addEventListener('click',()=>{const o=menu.classList.toggle('open');burger.setAttribute('aria-expanded',o);});
    menu.querySelectorAll('a').forEach(a=>a.addEventListener('click',()=>{menu.classList.remove('open');burger.setAttribute('aria-expanded','false');}));
  }
  const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target);}}),{threshold:.15});
  document.querySelectorAll('.reveal').forEach(el=>io.observe(el));
  const tt=document.getElementById('totop');
  if(tt){addEventListener('scroll',()=>tt.classList.toggle('show',scrollY>600),{passive:true});tt.addEventListener('click',()=>scrollTo({top:0,behavior:'smooth'}));}
  if(!matchMedia('(prefers-reduced-motion: reduce)').matches && matchMedia('(pointer: fine)').matches){
    document.querySelectorAll('.tile,.card').forEach(el=>{
      el.addEventListener('pointermove',e=>{const r=el.getBoundingClientRect();const x=(e.clientX-r.left)/r.width-.5,y=(e.clientY-r.top)/r.height-.5;el.style.transform=`perspective(900px) rotateX(${(-y*8).toFixed(2)}deg) rotateY(${(x*8).toFixed(2)}deg) translateZ(6px)`;});
      el.addEventListener('pointerleave',()=>{el.style.transform='';});
    });
  }
  const form=document.getElementById('enq');
  if(form){form.addEventListener('submit',e=>{
    e.preventDefault();let ok=true;
    form.querySelectorAll('[required]').forEach(f=>{
      const err=f.parentElement.querySelector('.err');const v=f.value.trim();let msg='';
      if(!v)msg='This field is required.';
      else if(f.type==='tel'&&!/^\+?[0-9 ()-]{7,}$/.test(v))msg='Enter a valid phone number.';
      if(err)err.textContent=msg;if(msg)ok=false;
    });
    if(ok){const g=k=>form.elements[k]?form.elements[k].value.trim():'';const msg='Hello Rahman Interior, I am '+g('name')+' ('+g('phone')+').\nProject: '+g('type')+(g('area')?'\nArea: '+g('area'):'')+(g('details')?'\nDetails: '+g('details'):'');form.querySelector('.ok').classList.add('show');window.open(form.dataset.wa+'?text='+encodeURIComponent(msg),'_blank','noopener');}
  });}
})();
