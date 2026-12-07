(function(){if(!('IntersectionObserver' in window)){document.querySelectorAll('.rv,.week').forEach(function(e){e.classList.add('in')});return;}
var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target);}})},{threshold:.18});
document.querySelectorAll('.rv,.week').forEach(function(e){io.observe(e)});})();
