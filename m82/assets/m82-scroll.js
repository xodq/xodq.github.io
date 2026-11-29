/* M82 sunglasses: scroll-scrubbed product animation (no dependencies).
   One short video (300 frames, every 4th a keyframe, no B-frames) whose frame follows scroll position.
   Markup: <section class="m82-scroll" data-video="m82/m82" data-count="300" data-fps="30"></section>
   Loads m82/m82-1600.mp4 (or m82-720.mp4 under 900 px wide). */
(function () {
  const CAPTIONS = [
    // [from, to] in scroll progress 0..1, text
    [0.00, 0.10, 'M82 // shield sunglasses, temples are two Barrett M82s'],
    [0.10, 0.55, 'hinges on 19° tilted axes, turning against each other'],
    [0.55, 1.01, 'the right temple drops, the left rides over it'],
  ];

  function setup(root) {
    const base = root.dataset.video || 'assets/m82';
    const count = parseInt(root.dataset.count || '300', 10), fps = parseFloat(root.dataset.fps || '30');
    const size = window.innerWidth < 900 ? '720' : '1600';
    const reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

    root.innerHTML = `
      <div class="m82-sticky">
        <video class="m82-video" muted playsinline preload="auto" disablepictureinpicture disableremoteplayback
               aria-label="M82 sunglasses animation: hinges fold, fan blades open, parts explode"></video>
        <div class="m82-cap"></div>
        <div class="m82-load"><span>loading 0%</span></div>
      </div>`;
    const video = root.querySelector('video'), cap = root.querySelector('.m82-cap');
    const loadBox = root.querySelector('.m82-load'), load = loadBox.querySelector('span');
    let ready = false, want = 0, shown = -1, pending = null;
    if (root.dataset.poster) video.poster = root.dataset.poster;   // shown until the video is ready, and if it never is
    function fail() { load.textContent = 'animation unavailable'; setTimeout(() => { loadBox.style.opacity = 0; }, 2500); }
    video.addEventListener('error', fail);

    // frame i sits at (i + 0.5) / fps: seeking to the middle of a frame never lands on the neighbour
    const timeOf = (i) => Math.min((i + 0.5) / fps, Math.max(0, (video.duration || count / fps) - 0.5 / fps));
    function seek(i) {
      if (!ready || i === shown) return;
      if (video.seeking) { pending = i; return; }          // never queue seeks: only the latest target matters
      shown = i; video.currentTime = timeOf(i);
    }
    video.addEventListener('seeked', () => { if (pending !== null) { const i = pending; pending = null; seek(i); } });

    function progress() {
      const r = root.getBoundingClientRect(), total = root.offsetHeight - window.innerHeight;
      return Math.min(1, Math.max(0, -r.top / Math.max(1, total)));
    }
    function caption(p) {
      const c = CAPTIONS.find(([a, b]) => p >= a && p < b);
      const t = c ? c[2] : '';
      if (cap.dataset.t === t) return;
      cap.dataset.t = t; cap.style.opacity = 0;
      setTimeout(() => { if (cap.dataset.t === t) { cap.textContent = t; cap.style.opacity = t ? 1 : 0; } }, 120);
    }
    let ticking = false;
    function onScroll() {
      if (ticking) return; ticking = true;
      requestAnimationFrame(() => {
        ticking = false;
        const p = progress(); want = reduce ? count - 1 : Math.round(p * (count - 1));
        seek(want); caption(p);
      });
    }

    function start(url) {
      video.src = url;
      video.addEventListener('loadeddata', () => {
        // iOS Safari paints nothing until play() has run once; muted + playsinline makes this allowed
        const p = video.play(); if (p && p.then) p.then(() => video.pause()).catch(() => {}); else video.pause();
        ready = true; shown = -1; seek(want);
        loadBox.style.opacity = 0;
      }, { once: true });
    }
    // download the whole file first (with progress) so every seek is local and instant
    async function preload() {
      const url = `${base}-${size}.mp4`;
      try {
        const r = await fetch(url);
        if (r.status === 404) { fail(); return; }               // missing file: keep the poster, don't hang at 0%
        if (!r.ok || !r.body) throw new Error(r.status);
        const total = +r.headers.get('content-length') || 0, reader = r.body.getReader(), chunks = [];
        let got = 0;
        for (;;) {
          const { done, value } = await reader.read(); if (done) break;
          chunks.push(value); got += value.length;
          if (total) load.textContent = `loading ${Math.round(100 * got / total)}%`;
        }
        start(URL.createObjectURL(new Blob(chunks, { type: 'video/mp4' })));
      } catch (e) {
        start(url);                                        // fall back to letting the browser stream it
      }
    }

    preload();
    window.addEventListener('scroll', onScroll, { passive: true });
    window.addEventListener('resize', onScroll);
    onScroll();
  }
  document.querySelectorAll('.m82-scroll').forEach(setup);
})();
