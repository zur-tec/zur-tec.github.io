(function(){if(!('IntersectionObserver' in window)){document.querySelectorAll('.rv,.week').forEach(function(e){e.classList.add('in')});return;}
var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target);}})},{threshold:.18});
document.querySelectorAll('.rv,.week').forEach(function(e){io.observe(e)});})();
(function(){var els=document.querySelectorAll('.cnt');if(!els.length||!('IntersectionObserver' in window))return;
if(window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches)return;
function run(el){var to=+el.dataset.to,d=to>100?2200:1400,t0=null;
function step(t){if(!t0)t0=t;var p=Math.min((t-t0)/d,1),e=1-Math.pow(1-p,3);el.textContent=Math.round(to*e).toLocaleString('en-US');if(p<1)requestAnimationFrame(step);}
el.textContent='0';requestAnimationFrame(step);}
var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){run(e.target);io.unobserve(e.target);}})},{threshold:.5});
els.forEach(function(e){io.observe(e)});})();
