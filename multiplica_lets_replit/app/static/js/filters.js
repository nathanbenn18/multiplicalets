// Placeholder para filtros/detalhes simples
document.addEventListener("click", (ev)=>{
  const t = ev.target;
  if (t && t.matches && t.matches("[data-action='toggle-theme']")){
    if (window.toggleTheme) window.toggleTheme();
  }
});
