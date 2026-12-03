// Mobile menu
const toggle = document.querySelector('.menu-toggle');
const nav = document.getElementById('nav');
if (toggle && nav) {
    toggle.addEventListener('click', () => {
        const open = nav.classList.toggle('open');
        toggle.setAttribute('aria-expanded', open);
        toggle.textContent = open ? 'Close' : 'Menu';
    });
}

// Work filters
const filterButtons = document.querySelectorAll('.filters button');
filterButtons.forEach(btn => {
    btn.addEventListener('click', () => {
        const f = btn.dataset.filter;
        filterButtons.forEach(b => b.setAttribute('aria-pressed', b === btn));
        document.querySelectorAll('.work-card').forEach(card => {
            card.hidden = f !== 'all' && !card.dataset.cat.split(' ').includes(f);
        });
    });
});

// Click-to-load YouTube (keeps pages fast until someone presses play)
document.querySelectorAll('.video-embed[data-yt]').forEach(el => {
    el.addEventListener('keydown', e => {
        if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); el.click(); }
    });
    el.addEventListener('click', () => {
        const iframe = document.createElement('iframe');
        iframe.src = `https://www.youtube-nocookie.com/embed/${el.dataset.yt}?autoplay=1&rel=0${el.dataset.start ? '&start=' + el.dataset.start : ''}`;
        iframe.title = el.dataset.title || 'Video';
        iframe.allow = 'accelerometer; autoplay; encrypted-media; gyroscope; picture-in-picture; fullscreen';
        iframe.allowFullscreen = true;
        el.replaceChildren(iframe);
    }, { once: true });
});
