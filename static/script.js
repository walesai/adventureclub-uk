function createFireworks() {
  const container = document.querySelector('.fireworks');
  if (!container) return;
  for (let i = 0; i < 40; i++) {
    const fw = document.createElement('div');
    fw.className = 'firework';
    fw.style.left = Math.random() * 100 + '%';
    fw.style.top = Math.random() * 70 + '%';
    fw.style.setProperty('--tx', (Math.random() - 0.5) * 300 + 'px');
    fw.style.setProperty('--ty', (Math.random() - 0.5) * 300 + 'px');
    fw.style.animationDelay = Math.random() * 3 + 's';
    fw.style.background = `hsl(${Math.random()*360}, 100%, 70%)`;
    container.appendChild(fw);
  }
}
document.addEventListener('DOMContentLoaded', createFireworks);
