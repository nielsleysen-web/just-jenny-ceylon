// sageleaf.justjenny.com → de Sage Leaf-salespagina (map /sage) op de root van dat domein.
// Alle andere domeinen (cannella.getjustjenny.com …) blijven ongewijzigd, behalve de oude cayenne-adressen
// op cannella.getjustjenny.com: die sturen door naar cayenne.getjustjenny.com (één funnel in het dashboard).
export const config = { matcher: ['/', '/gluthathione-1', '/gluthathione-1/', '/gluthathione-1/editor', '/gluthathione-1/editor/', '/glutathione-1', '/glutathione-1/', '/glutathione-1/editor', '/glutathione-1/editor/', '/2', '/2/', '/SmoothPatches', '/SmoothPatches/', '/smoothpatches', '/smoothpatches/', '/SmoothPatches/editor', '/SmoothPatches/editor/', '/smoothpatches/editor', '/smoothpatches/editor/', '/editor', '/editor/', '/listicle', '/listicle/', '/listicle/editor', '/listicle/editor/', '/listicle/sales', '/listicle/sales/', '/cayenne', '/cayenne/', '/cayenne/listicle', '/cayenne/listicle/', '/general', '/general/', '/general/editor', '/general/editor/', '/broad', '/broad/', '/broad/editor', '/broad/editor/', '/neurodrops-bloggen', '/neurodrops-bloggen/', '/neurodrops-bloggen/editor', '/neurodrops-bloggen/editor/', '/Hearback/Adv/Eng', '/Hearback/Adv/Eng/', '/Hearback/Adv/Eng/editor', '/Hearback/Adv/Eng/editor/', '/hearback/adv/eng', '/hearback/adv/eng/', '/hearback/adv/eng/editor', '/hearback/adv/eng/editor/', '/Hearback', '/Hearback/', '/Hearback/editor', '/Hearback/editor/', '/hearback', '/hearback/', '/hearback/editor', '/hearback/editor/', '/MDD-MyoGlow', '/MDD-MyoGlow/', '/MDD-MyoGlow/editor', '/MDD-MyoGlow/editor/', '/MDD-MyoGlow/sales', '/MDD-MyoGlow/sales/', '/MDD-MyoGlow/sales/editor', '/MDD-MyoGlow/sales/editor/', '/MDD-MyoGlow/sales-a', '/MDD-MyoGlow/sales-a/', '/MDD-MyoGlow/sales-a/editor', '/MDD-MyoGlow/sales-a/editor/', '/MDD-MyoGlow/sales-b', '/MDD-MyoGlow/sales-b/', '/MDD-MyoGlow/sales-b/editor', '/MDD-MyoGlow/sales-b/editor/', '/MDD-MyoGlow/checkout', '/MDD-MyoGlow/checkout/'] };

export default function middleware(request) {
  const url = new URL(request.url);
  const host = (request.headers.get('host') || '').toLowerCase();
  const p0 = url.pathname.replace(/\/$/, '');
  // HearBack salespagina (18 dec 2026): /Hearback (+ /editor) → /hearback-pdp/a/
  if (/^\/hearback(\/editor)?$/i.test(p0)) { url.pathname = '/hearback-pdp/a/' + (/editor$/i.test(p0) ? 'editor/' : ''); return new Response(null, { headers: { 'x-middleware-rewrite': url.toString() } }); }
  // MDD-MyoGlow A/B (25 dec 2026): versie A = 3 offers onderaan (/MDD-MyoGlow/sales-a → /mdd-myoglow-sales-a/); versie B = de gewone salespagina
  // (/MDD-MyoGlow/sales-b is dezelfde pagina als /MDD-MyoGlow/sales); /MDD-MyoGlow/checkout → /mdd-myoglow-checkout/ (winkelwagen via ?offer=…)
  if (/^\/mdd-myoglow\/sales-a(\/editor)?$/i.test(p0)) { url.pathname = '/mdd-myoglow-sales-a/' + (/editor$/i.test(p0) ? 'editor/' : ''); return new Response(null, { headers: { 'x-middleware-rewrite': url.toString() } }); }
  if (/^\/mdd-myoglow\/sales-b(\/editor)?$/i.test(p0)) { url.pathname = '/mdd-myoglow-sales/' + (/editor$/i.test(p0) ? 'editor/' : ''); return new Response(null, { headers: { 'x-middleware-rewrite': url.toString() } }); }
  if (/^\/mdd-myoglow\/checkout$/i.test(p0)) { url.pathname = '/mdd-myoglow-checkout/'; return new Response(null, { headers: { 'x-middleware-rewrite': url.toString() } }); }
  // MDD-MyoGlow salespagina (23 dec 2026): kopie van de HearBack-salespagina, /MDD-MyoGlow/sales (+ /editor) → /mdd-myoglow-sales/ (zelfde funnel als de advertorial)
  if (/^\/mdd-myoglow\/sales(\/editor)?$/i.test(p0)) { url.pathname = '/mdd-myoglow-sales/' + (/editor$/i.test(p0) ? 'editor/' : ''); return new Response(null, { headers: { 'x-middleware-rewrite': url.toString() } }); }
  // MDD-MyoGlow (23 dec 2026): kopie van de HearBack-advertorial, eigen teksten/foto's via /MDD-MyoGlow/editor → /mdd-myoglow/
  if (/^\/mdd-myoglow(\/editor)?$/i.test(p0)) { url.pathname = '/mdd-myoglow/' + (/editor$/i.test(p0) ? 'editor/' : ''); return new Response(null, { headers: { 'x-middleware-rewrite': url.toString() } }); }
  // HearBack advertorial (EN, 18 dec 2026): /Hearback/Adv/Eng (+ /editor) → /hearback-en/
  if (/^\/hearback\/adv\/eng(\/editor)?$/i.test(p0)) { url.pathname = '/hearback-en/' + (/editor$/i.test(p0) ? 'editor/' : ''); return new Response(null, { headers: { 'x-middleware-rewrite': url.toString() } }); }
  // Oude adressen cannella.getjustjenny.com/cayenne(/listicle) → cayenne.getjustjenny.com (/ of /listicle),
  // met alle tracking-parameters (fbclid, ad_id, utm's …) erbij. 302 = tijdelijk, makkelijk terug te draaien.
  if (p0 === '/cayenne' || p0 === '/cayenne/listicle') {
    if (host.startsWith('cannella.')) {
      const to = 'https://cayenne.getjustjenny.com' + (p0 === '/cayenne' ? '/' : '/listicle') + url.search;
      return new Response(null, { status: 302, headers: { Location: to, 'Cache-Control': 'no-store' } });
    }
    return; // andere domeinen (o.a. Vercel-previews): gewoon de map tonen
  }
  // try.justjennybeauty.com (agency-domein, 17 dec 2026): /SmoothPatches en /gluthathione-1 (+ /editor), zelfde pagina's als op shop.getjustjenny.com
  if (host.startsWith('try.justjennybeauty.')) {
    const q = url.pathname.replace(/\/$/, '');
    if (/^\/smoothpatches(\/editor)?$/i.test(q)) { url.pathname = '/smoothpatches/' + (/editor$/i.test(q) ? 'editor/' : ''); return new Response(null, { headers: { 'x-middleware-rewrite': url.toString() } }); }
    if (/^\/neurodrops-bloggen(\/editor)?$/i.test(q)) { url.pathname = '/neurotone1/' + (/editor$/i.test(q) ? 'editor/' : ''); return new Response(null, { headers: { 'x-middleware-rewrite': url.toString() } }); }
    if (/^\/glu(t|th)athione-1(\/editor)?$/i.test(q)) { url.pathname = '/glutathione1/' + (/editor$/i.test(q) ? 'editor/' : ''); const cc = (request.headers.get('x-vercel-ip-country') || 'US').toUpperCase(); return new Response(null, { headers: { 'x-middleware-rewrite': url.toString(), 'set-cookie': 'jj_cc=' + cc + '; Path=/; Max-Age=86400; SameSite=Lax' } }); }
    return;
  }
  // cayenne.getjustjenny.com → /cayenne (zelfde patroon voor elk nieuw product: <product>.getjustjenny.com)
  const dir = host.startsWith('sageleaf.') ? '/sage' : host.startsWith('cayenne.') ? '/cayenne' : host.startsWith('shop.') ? '/dailytwo' : null; // shop.getjustjenny.com → Hemorrhoids Capsules (dailytwo)
  if (!dir) return; // niets doen
  // /listicle (en /listicle/editor) → de listicle van dat product (cayenne/listicle)
  const p = url.pathname.replace(/\/$/, '');
  // /listicle/sales → de salespagina, maar onder /listicle/ zodat bezoeken, checkout-kliks en sales
  // in het dashboard bij de listicle-funnel blijven (funnel = domein + eerste padsegment)
  // /broad (en /broad/editor) → kopie van /general om verder te veralgemenen (cayenne/broad), eigen funnel
  // /general (en /general/editor) → de algemene versie van de salespagina (cayenne/general), eigen funnel in het dashboard
  // A/B-test offer op shop.getjustjenny.com (8 dec 2026): 50% offer A (/dailytwo), 50% offer B (/dailytwo/b).
  // Vaste toewijzing per bezoeker via cookie jj_offer (90 dagen); ?offer=a|b forceert een variant (testen).
  // Meting: pageid offer-a / offer-b via jjb-track → dashboard "A/B Tests" (shop.getjustjenny.com/).
  if (dir === '/dailytwo' && p === '') {
    const ck = (request.headers.get('cookie') || '').match(/(?:^|;\s*)jj_offer=(a|b)/);
    const force = (url.searchParams.get('offer') || '').toLowerCase();
    const v = force === 'a' || force === 'b' ? force : ck ? ck[1] : (Math.random() < 0.5 ? 'a' : 'b');
    url.pathname = v === 'b' ? '/dailytwo/b/' : '/dailytwo';
    const h = new Headers({ 'x-middleware-rewrite': url.toString(), 'Cache-Control': 'private, no-store' });
    if (!ck || ck[1] !== v) h.append('Set-Cookie', `jj_offer=${v}; Path=/; Max-Age=7776000; SameSite=Lax; Secure`);
    return new Response(null, { headers: h });
  }
  // /2 → nieuwe versie van de landingspagina (dailytwo/2), los van de A/B-split (10 dec 2026)
  // shop.getjustjenny.com/SmoothPatches → Smooth Patches-landingspagina (map /smoothpatches), 15 dec 2026
  if (dir === '/dailytwo' && p.toLowerCase() === '/smoothpatches/editor') { url.pathname = '/smoothpatches/editor/'; return new Response(null, { headers: { 'x-middleware-rewrite': url.toString() } }); }
  if (dir === '/dailytwo' && p.toLowerCase() === '/smoothpatches') { url.pathname = '/smoothpatches/'; return new Response(null, { headers: { 'x-middleware-rewrite': url.toString() } }); }
  // shop.getjustjenny.com/gluthathione-1 (ook /glutathione-1) → Glutathione Strips-landingspagina (map /glutathione1), 16 dec 2026
  if (dir === '/dailytwo' && /^\/glu(t|th)athione-1(\/editor)?$/i.test(p)) { url.pathname = '/glutathione1/' + (/editor$/i.test(p) ? 'editor/' : ''); const cc = (request.headers.get('x-vercel-ip-country') || 'US').toUpperCase(); return new Response(null, { headers: { 'x-middleware-rewrite': url.toString(), 'set-cookie': 'jj_cc=' + cc + '; Path=/; Max-Age=86400; SameSite=Lax' } }); }
  if (dir === '/dailytwo' && p === '/2') { url.pathname = '/dailytwo/2/'; return new Response(null, { headers: { 'x-middleware-rewrite': url.toString() } }); }
  url.pathname = p === '/listicle/sales' ? dir : (p.startsWith('/listicle') || p.startsWith('/general') || p.startsWith('/broad')) ? dir + p : p.startsWith('/editor') ? dir + '/editor' : dir;
  return new Response(null, { headers: { 'x-middleware-rewrite': url.toString() } });
}
