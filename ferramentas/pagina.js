(() => {
  const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const T = JSON.parse($('#falas').textContent);
  const parado = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const guarda = (onde, k, v) => { try { return v === undefined ? onde.getItem(k) : onde.setItem(k, v); } catch { return null; } };

  // Aberto com duplo clique, "../" mostraria a pasta em vez da página.
  if (location.protocol === 'file:') $$('a[data-pagina]').forEach(a => a.setAttribute('href', a.getAttribute('href') + 'index.html'));

  // ---------------------------------------------------------------- idioma
  $$('a[data-idioma]').forEach(a => a.addEventListener('click', () => {
    guarda(localStorage, 'rodhand-presskit-idioma', a.dataset.idioma);
    a.hash = location.hash;
  }));

  // ---------------------------------------------------------------- capa: a luz falha e as correntes aparecem
  const capa = $('.capa');
  if (parado || guarda(sessionStorage, 'rodhand-capa')) capa.classList.add('pronta');
  else Promise.all($$('.capa-arte img').map(i => i.complete ? 0 : new Promise(r => { i.onload = i.onerror = r; }))).then(() => {
    capa.classList.add('abre');
    guarda(sessionStorage, 'rodhand-capa', '1');
    setTimeout(() => { capa.classList.add('pronta'); capa.classList.remove('abre'); }, 2100);
  });

  // ---------------------------------------------------------------- barra: o boneco corre na haste até a seção
  const haste = $('.haste'), lista = $('ul', haste), boneco = $('.boneco', haste);
  const links = $$('a', lista), secoes = links.map(a => $(a.hash));
  let atual = -1, pedido = 0;
  const poe = () => {
    const a = links[Math.max(atual, 0)].getBoundingClientRect();
    boneco.style.setProperty('--x', `${a.left + a.width / 2 - haste.getBoundingClientRect().left}px`);
  };
  const ve = () => {
    pedido = 0;
    const linha = innerHeight * .38;
    let i = secoes.findLastIndex(s => s.getBoundingClientRect().top <= linha);
    if (innerHeight + scrollY >= document.documentElement.scrollHeight - 4) i = links.length - 1;
    if (i === atual) return;
    atual = i;
    links.forEach((a, n) => n === i ? a.setAttribute('aria-current', 'true') : a.removeAttribute('aria-current'));
    if (i >= 0 && lista.scrollWidth > lista.clientWidth) lista.scrollTo({ left: links[i].offsetLeft - lista.clientWidth / 2 + links[i].offsetWidth / 2, behavior: parado ? 'auto' : 'smooth' });
    poe();
  };
  const agenda = () => { pedido ||= requestAnimationFrame(ve); };
  addEventListener('scroll', agenda, { passive: true });
  addEventListener('resize', () => { poe(); agenda(); });
  lista.addEventListener('scroll', poe, { passive: true });
  links.forEach(a => a.addEventListener('click', () => { boneco.classList.remove('chuta'); void boneco.offsetWidth; boneco.classList.add('chuta'); }));
  document.fonts.ready.then(poe);
  poe(); ve();

  // ---------------------------------------------------------------- copiar
  const aviso = $('#aviso');
  const copia = async txt => {
    try { await navigator.clipboard.writeText(txt); return true; } catch {
      const t = Object.assign(document.createElement('textarea'), { value: txt });
      t.style.cssText = 'position:fixed;opacity:0'; document.body.append(t); t.select();
      const ok = document.execCommand('copy'); t.remove(); return ok;
    }
  };
  $$('[data-copia]').forEach(b => b.addEventListener('click', async () => {
    const alvo = b.dataset.copia, texto = alvo.startsWith('#') && !/^#[0-9A-F]{6}$/.test(alvo)
      ? $$('[data-linha]', $(alvo)).map(e => e.dataset.linha || e.innerText.trim()).join('\n\n') : alvo;
    const ok = await copia(texto), onde = $('.copiar-rotulo', b) || b;
    onde.dataset.antes ??= onde.textContent;
    onde.textContent = aviso.textContent = ok ? T.copiado : T.falhou;
    b.classList.add('feito');
    clearTimeout(b.volta);
    b.volta = setTimeout(() => { onde.textContent = onde.dataset.antes; aviso.textContent = ''; b.classList.remove('feito'); }, 1800);
  }));

  // ---------------------------------------------------------------- clipes: tocam enquanto aparecem na tela
  const poupa = parado || navigator.connection?.saveData;
  const olho = new IntersectionObserver(vistos => vistos.forEach(({ target: v, isIntersecting }) => {
    if (!isIntersecting) v.pause(); else if (!v.quieto) v.play().catch(() => {});
  }), { threshold: .4 });
  $$('.clipe').forEach(c => {
    const v = $('video', c), b = $('.tocar', c), diz = () => {
      c.classList.toggle('toca', !v.paused);
      b.setAttribute('aria-label', `${v.paused ? T.tocar : T.pausar}: ${v.getAttribute('aria-label')}`);
    };
    v.controls = false;
    v.quieto = poupa;
    v.addEventListener('play', diz);
    v.addEventListener('pause', diz);
    b.addEventListener('click', () => { v.quieto = !v.paused; if (v.paused) v.play().catch(() => {}); else v.pause(); });
    olho.observe(v);
  });

  // O YouTube só é chamado depois do clique.
  $$('.trailer[data-youtube]').forEach(a => a.addEventListener('click', e => {
    if (!a.dataset.youtube || location.protocol === 'file:' || e.ctrlKey || e.metaKey || e.shiftKey) return;
    e.preventDefault();
    const caixa = Object.assign(document.createElement('div'), { className: 'trailer' });
    caixa.append(Object.assign(document.createElement('iframe'), {
      src: `https://www.youtube-nocookie.com/embed/${a.dataset.youtube}?autoplay=1&rel=0`, title: 'ROD HAND, trailer', allow: 'autoplay; encrypted-media; picture-in-picture; fullscreen', allowFullscreen: true,
    }));
    a.replaceWith(caixa);
    caixa.firstChild.focus();
  }));

  // ---------------------------------------------------------------- "Baixar tudo": o ZIP é montado aqui, com os arquivos do site
  const Z = JSON.parse($('#zips').textContent);
  const passo = Uint32Array.from({ length: 256 }, (_, n) => { for (let k = 8; k--;) n = n & 1 ? n >>> 1 ^ 0xEDB88320 : n >>> 1; return n; });
  const soma = b => { let c = -1; for (let i = 0; i < b.length; i++) c = c >>> 8 ^ passo[(c ^ b[i]) & 255]; return ~c >>> 0; };
  const campos = (...pares) => {
    const v = new DataView(new ArrayBuffer(pares.reduce((t, [n]) => t + n, 0)));
    let i = 0;
    for (const [n, x] of pares) { n === 4 ? v.setUint32(i, x, true) : v.setUint16(i, x, true); i += n; }
    return v.buffer;
  };
  const junta = async (arquivos, pasta, conta) => {
    const d = new Date(), hora = d.getHours() << 11 | d.getMinutes() << 5 | d.getSeconds() >> 1, dia = d.getFullYear() - 1980 << 9 | d.getMonth() + 1 << 5 | d.getDate();
    const prontos = [];
    let vez = 0, feitos = 0;
    const pega = async () => {
      while (vez < arquivos.length) {
        const i = vez++, [caminho, nome] = [arquivos[i]].flat();
        let r = await fetch(T.raiz + caminho).catch(() => null);
        if (!r?.ok) r = await fetch(T.raiz + caminho);
        if (!r.ok) throw new Error(caminho);
        const b = new Uint8Array(await r.arrayBuffer());
        prontos[i] = { nome: new TextEncoder().encode(`${pasta}/${nome || caminho}`), crc: soma(b), tam: b.length, dados: new Blob([b]) };
        conta(++feitos / arquivos.length);
      }
    };
    await Promise.all([pega(), pega(), pega(), pega()]);
    const corpo = [], indice = [];
    let onde = 0, tamIndice = 0;
    for (const { nome, crc, tam, dados } of prontos) {
      const comum = [[2, 20], [2, 0x800], [2, 0], [2, hora], [2, dia], [4, crc], [4, tam], [4, tam], [2, nome.length], [2, 0]];
      corpo.push(campos([4, 0x04034b50], ...comum), nome, dados);
      indice.push(campos([4, 0x02014b50], [2, 20], ...comum, [2, 0], [2, 0], [2, 0], [4, 0], [4, onde]), nome);
      onde += 30 + nome.length + tam;
      tamIndice += 46 + nome.length;
    }
    return new Blob([...corpo, ...indice, campos([4, 0x06054b50], [2, 0], [2, 0], [2, prontos.length], [2, prontos.length], [4, tamIndice], [4, onde], [2, 0])], { type: 'application/zip' });
  };
  $$('[data-zip]').forEach(a => a.addEventListener('click', async e => {
    if (e.ctrlKey || e.metaKey || e.shiftKey || location.protocol === 'file:') return;
    e.preventDefault();
    if (a.getAttribute('aria-busy')) return;
    const qual = a.dataset.zip, rotulo = $('span', a), antes = rotulo.textContent, nome = `ROD_HAND_${qual}`;
    const diz = p => { rotulo.textContent = `${T.juntando}: ${Math.round(p * 100)}%`; };
    a.setAttribute('aria-busy', 'true');
    aviso.textContent = T.juntando;
    diz(0);
    try {
      const zip = await junta(typeof Z[qual] === 'string' ? Z.press_kit.filter(x => [x].flat()[0].startsWith(Z[qual])) : Z[qual], nome, diz);
      const url = URL.createObjectURL(zip);
      Object.assign(document.createElement('a'), { href: url, download: `${nome}.zip` }).click();
      setTimeout(() => URL.revokeObjectURL(url), 120000);
      rotulo.textContent = aviso.textContent = T.pronto;
      setTimeout(() => { rotulo.textContent = antes; aviso.textContent = ''; }, 5000);
    } catch {
      rotulo.textContent = antes; aviso.textContent = '';
      location.href = a.href;  // não deu para juntar aqui: vai para os arquivos no GitHub
    }
    a.removeAttribute('aria-busy');
  }));

  // ---------------------------------------------------------------- visor de imagens
  const visor = $('#visor'), img = $('img', visor), legenda = $('.visor-legenda', visor), conta = $('.visor-conta', visor), baixar = $('.visor-baixar', visor);
  let serie = [], pos = 0;
  const mostra = n => {
    pos = (n + serie.length) % serie.length;
    const a = serie[pos];
    img.src = a.dataset.visor; img.alt = $('img', a)?.alt || '';
    legenda.textContent = a.dataset.legenda;
    conta.textContent = `${serie.length > 1 ? `${pos + 1} / ${serie.length} · ` : ''}${a.dataset.dados}`;
    baixar.href = a.href;
    for (const d of [1, -1]) if (serie.length > 2) new Image().src = serie[(pos + d + serie.length) % serie.length].dataset.visor;
  };
  document.addEventListener('click', e => {
    const a = e.target.closest('a[data-visor]');
    if (!a || e.ctrlKey || e.metaKey || e.shiftKey || e.button) return;
    e.preventDefault();
    serie = $$('a[data-visor]', a.closest('[data-serie]') || a.parentNode);
    $$('.visor-passa', visor).forEach(b => { b.hidden = serie.length < 2; });
    mostra(serie.indexOf(a));
    visor.showModal();
  });
  $('.visor-antes', visor).addEventListener('click', () => mostra(pos - 1));
  $('.visor-depois', visor).addEventListener('click', () => mostra(pos + 1));
  $('.visor-fecha', visor).addEventListener('click', () => visor.close());
  $('.visor-foto', visor).addEventListener('click', e => { if (e.target !== img) visor.close(); });
  visor.addEventListener('keydown', e => {
    if (e.key === 'ArrowLeft') mostra(pos - 1);
    if (e.key === 'ArrowRight') mostra(pos + 1);
  });
  visor.addEventListener('close', () => { img.removeAttribute('src'); serie[pos]?.focus({ preventScroll: false }); });
  let x0 = null;
  visor.addEventListener('touchstart', e => { x0 = e.touches.length === 1 ? e.touches[0].clientX : null; }, { passive: true });
  visor.addEventListener('touchend', e => {
    if (x0 === null) return;
    const dx = e.changedTouches[0].clientX - x0; x0 = null;
    if (Math.abs(dx) > 60 && serie.length > 1) mostra(pos + (dx < 0 ? 1 : -1));
  });

  // Quem chega por um endereço com # dentro de um grupo fechado vê o grupo aberto.
  const abre = () => { const d = location.hash && $(CSS.escape ? '#' + CSS.escape(location.hash.slice(1)) : location.hash)?.closest('details'); if (d) d.open = true; };
  addEventListener('hashchange', abre); abre();
})();
