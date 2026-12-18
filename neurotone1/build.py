# Builds neurotone1/index.html (try.justjennybeauty.com/neurodrops-bloggen) and the editor version.
# Advertorial NeuroTone Gocce™ (IT) — tekst woord voor woord overgenomen van Niels' PDF (18 dec 2026).
import os
D = os.path.dirname(os.path.abspath(__file__)) + '/'
A = '/neurotone1/assets/'
V = 3
CO = 'https://checkout.getjustjenny.com/'
NAME = 'NeuroTone Gocce™'

def im(name, ratio, cls=''):
    return f'<div class="ed-img art-img {cls}" style="background-image:url({A}{name}.webp);aspect-ratio:{ratio}"></div>'

def P(*lines): return ''.join(f'<p>{l}</p>' for l in lines)

NT = f'<a class="nt" href="{CO}">NeuroTone Gocce™</a>'
NTU = f'<a class="ntu" href="{CO}">NeuroTone Gocce™</a>'
BTN = f'<div class="cta"><a class="btn" href="{CO}">Riscatta lo sconto e verifica lo stock</a></div>'
CHECK = '<svg viewBox="0 0 16 16" width="13" height="13"><circle cx="8" cy="8" r="8" fill="#4caf50"/><path d="M4.5 8.3l2.2 2.2 4.8-4.8" stroke="#fff" stroke-width="1.8" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>'

TREE = [0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1]  # 0 = commento, 1 = risposta (stessa struttura del PDF)
def cm(i, reply):
    return (f'<div class="cm{" rp" if reply else ""}">{im("av-ph", "1/1", "cm-av")}<div class="cm-b">'
            f'<p class="cm-t"><b class="cm-n">Nome Cognome</b><span>Testo del commento {i}</span></p>'
            f'<div class="cm-m">Mi piace · Rispondi · <span>👍 0</span> · <span>0 min</span></div></div></div>')
COMMENTS = ('<section class="cms"><div class="cms-h">Commenti</div><div class="cms-in">Aggiungi un commento...</div>'
            + ''.join(cm(i + 1, r) for i, r in enumerate(TREE)) + '</section>')

article = f'''
<div class="crumb"><a href="#">Home</a> &gt; <a href="#">Salute</a> &gt; Acufene</div>
<h1>L'acufene non dipende solo dall'invecchiamento o da danni all'udito. Un nuovo studio condotto su 95.000 australiani dimostra la stessa cosa. Dipende da...</h1>
<div class="by">11 luglio 2026 – <span>Nome Cognome, professione</span></div>
{im('hero', '1176/688')}
{P("Uno dei disturbi più frustranti che tu possa vivere...",
   "Sei a letto e cerchi di rilassarti...",
   "Ma quel fischio acuto non si ferma, nemmeno per un secondo.",
   "Ti impedisce di dormire, la concentrazione svanisce e ogni giorno pesa di più.",
   "Provi a ignorarlo, ma è sempre lì.",
   "Persino di notte, quando pensi di poterti finalmente riposare.",
   "E lo stress peggiora solo le cose.",
   "Ti fa impazzire.",
   "E le persone intorno a te spesso non capiscono...",
   "\"Hai provato ad addormentarti con un po' di musica di sottofondo?\"",
   "\"Forse dovresti prendere un apparecchio acustico?\"",
   "Le settimane passano, e senti di riuscire a malapena a seguire anche una sola conversazione...",
   "Provi tantissime soluzioni... ma niente sembra funzionare.",
   "Ma cosa succederebbe se potessi curare tutto questo a casa – con una semplice routine serale?",
   "Perché uno studio condotto su 95.000 australiani ha dimostrato che...")}
<h2>La vera ragione per cui sviluppiamo l'acufene è che...</h2>
{P("Quando invecchiamo, ci esponiamo a diversi livelli di rumore o ascoltiamo spesso musica in cuffia, le cellule ciliate sensibili nel nostro orecchio interno si danneggiano.",
   "Queste cellule sono fondamentali perché trasformano le onde sonore in segnali che il cervello può comprendere.",
   "Ma quando le cellule ciliate sono danneggiate, non riescono più a trasformare correttamente tutte le onde sonore.",
   "Invece, inviano segnali errati al cervello – percepiti come fischi acuti e persistenti.",
   "Il risultato? Un fischio costante nelle orecchie.")}
{im('cells', '1200/658', 'sq')}
<h2>Errore 1: Sottovalutare quanto sia in realtà grave il problema</h2>
{P("Molte persone all'inizio non considerano l'acufene come qualcosa di pericoloso e scelgono quindi di non fare nulla al riguardo.",
   "Spesso inizia con un suono debole e costante nelle orecchie che si cerca di ignorare.",
   "Ma se non si affronta il problema, il fischio può gradualmente diventare più forte e più invadente – fino a rendere difficile persino sostenere una normale conversazione.",
   "Nel peggiore dei casi, l'unica soluzione può diventare un intervento chirurgico in cui viene reciso il nervo acustico, che blocca completamente il suono proveniente dall'orecchio.")}
<h2>Errore 2: Trattamenti inefficaci in una fase più avanzata</h2>
{P("I medici prescrivono spesso la \"lista standard\" di soluzioni contro l'acufene – ma la verità è che 9 su 10 alleviano solo i sintomi iniziali.",
   "I trattamenti davvero efficaci vengono prescritti raramente. Perché se tutti guarissero davvero, dove starebbe allora il profitto?",
   "Se senti costantemente un fischio acuto nelle orecchie, fatichi ad addormentarti a causa del suono o perdi la concentrazione...",
   "Allora significa che le cellule ciliate sono già gravemente danneggiate – e che non c'è più tempo da perdere.",
   "In questa fase, i mascheratori acustici o gli apparecchi acustici solitamente non aiutano più.")}
{im('split', '1200/476')}
<h2>Esiste una soluzione?</h2>
{P(f"Per quanto riguarda il trattamento, {NT} è considerato una delle soluzioni più efficaci sul mercato.",
   "Si tratta di gocce auricolari che contengono Astragalo e glicerina.",
   "Aiutano il timpano ad attenuare le onde sonore intense, dando così alle cellule ciliate lo spazio per recuperare.",
   "Allo stesso tempo, riparano le cellule ciliate danneggiate in modo da poter percepire di nuovo il suono nella sua forma originale – e il fischio persistente scompare.",
   "Le gocce possono essere usate in tutte le fasi, anche a scopo preventivo, ma sono particolarmente preziose quando i segnali d'allarme sono già evidenti: un fischio costante, difficoltà a dormire o concentrazione ridotta.")}
{im('product', '1088/725', 'narrow')}
<h2>Come funziona NeuroTone Gocce™?</h2>
{P("Il trattamento funziona così: prima versi il liquido nell'orecchio, il che può dare una breve sensazione di avere \"acqua nelle orecchie\".",
   "Lì, gli ingredienti vengono assorbiti dal timpano e proseguono verso le cellule ciliate.",
   f"{NT} contiene sostanze come Astragalo e glicerina.",
   "L'Astragalo fa sì che il timpano riceva le sostanze nutritive giuste per poter attenuare le onde sonore.",
   "Se questo non avviene, le cellule ciliate non ottengono mai il riposo di cui hanno bisogno per potersi rigenerare.",
   "La glicerina fornisce poi alle cellule ciliate il nutrimento necessario affinché possano ripararsi da sole.",
   "Come risultato, le cellule ciliate possono di nuovo trasformare le onde sonore in toni chiari – e il costante \"fischio\" scompare.",
   f"È importante notare che {NTU} garantisce un lungo periodo senza sintomi.",
   "Non è chiaro se l'acufene scompaia per sempre, ma con ogni probabilità non tornerà nei prossimi 5 anni.",
   "Prima di tutto, il prodotto fa sì che le cellule ciliate non vengano nuovamente danneggiate.",
   "Questo impedisce la comparsa di toni acuti.",
   "Poi il corpo si abitua alla nuova condizione e la accetta come normale.",
   "Se in futuro non ci si espone a suoni estremamente forti, l'acufene di solito non ritorna.",
   "Consiglio a tutti i nostri lettori di iniziare il trattamento il prima possibile. Prima inizi, minore è il rischio di malattie conseguenti legate all'acufene.",
   "Sul sito ufficiale puoi saperne di più sulle caratteristiche principali delle gocce e leggere le esperienze dirette degli utenti.")}
{im('drop', '1200/503')}
<h2>In conclusione vorrei dire che...</h2>
{P("Quando ci troviamo di fronte a un problema, spesso ci rivolgiamo a chi ci è più vicino – amici, la mamma o altri familiari.",
   "Ovviamente ci vogliono bene.",
   "Ma capiscono davvero come ci sentiamo?",
   "Sono davvero pronti a risolvere un problema come l'acufene?",
   "Lo hanno vissuto loro stessi – e sono riusciti a liberarsene?",
   "Non dico che non devi fidarti dei tuoi cari, ma ti invito a rifletterci.",
   f"{NT} ha proprietà rigenerative documentate che rafforzano sia le cellule ciliate sia il timpano.",
   "Aiutano inoltre l'orecchio a trasformare correttamente le onde sonore – così i fischi acuti scompaiono.",
   "E soprattutto: già entro 7 giorni la maggior parte delle persone nota risultati evidenti.")}
<h2>Come si può acquistare?</h2>
<p>Puoi ordinare {NT} solo <a class="ntu" href="{CO}">QUI</a> – tramite il <a class="nt" href="{CO}">sito ufficiale</a> del produttore.<br>Se provi ad acquistarle in negozio o su altri siti web, il rischio di ricevere un falso è alto.</p>
{BTN}
<div class="offer">
  <h3>OFFERTA LIMITATA</h3>
  <p>Da quando <b>NeuroTone Gocce</b>™ è stato consigliato da <span>[fonte della raccomandazione]</span>, è diventato una vera tendenza sia in Italia che in Svizzera, diffondendosi rapidamente sui social media. La domanda è cresciuta fortemente e le scorte sono andate esaurite a tempo record.</p>
  <p>Scorte limitate! Acquista il tuo ora con il <b>50% DI SCONTO + SPEDIZIONE GRATUITA</b> prima che sia troppo tardi.</p>
  <p>N.B.: Questo prodotto NON è disponibile su Amazon né nella tua farmacia locale.</p>
</div>
{COMMENTS}
{BTN}
'''

side = f'''<aside class="side"><div class="sb">
  <div class="sb-t">Consigliato</div>
  <div class="sb-st">★★★★★</div>
  <div class="sb-r"><b>0,0 ★ | 0 recensioni</b></div>
  <div class="sb-n">NeuroTone Gocce™</div>
  <ul>
    <li>{CHECK}<span>Sostiene il timpano</span></li>
    <li>{CHECK}<span>Ripristina le cellule ciliate danneggiate</span></li>
    <li>{CHECK}<span>Elimina il fischio acuto dopo 3 giorni</span></li>
    <li>{CHECK}<span>100% naturale e sicuro</span></li>
  </ul>
  {im('product', '1088/725', 'sb-img')}
  <a class="sb-btn" href="{CO}">Verifica disponibilità</a>
</div></aside>'''

footer = '''<footer class="ft">
  <p><b>CONTATTACI</b></p>
  <p>📍 Via Torino 29, 20123 Milano, Italia</p>
  <p>✉️ <b>Scrivici:</b> hello@justjennybeauty.com</p>
  <p>📞 <b>Telefono:</b> +1 (848) 353-0020</p>
  <p>🕓 <b>Lunedì – Venerdì:</b> 08:00 – 22:00<br>🕓 <b>Sabato – Domenica:</b> 08:00 – 18:00</p>
  <p>Cerchiamo di rispondere a tutte le richieste entro 24 ore.</p>
</footer>'''

src = f'''<!DOCTYPE html>
<html lang="it"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Acufene | Salute</title>
<meta name="robots" content="noindex">
<link rel="icon" href="/favicon-32.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Open+Sans:wght@400;600;700&family=Roboto:wght@700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/neurotone1/nt.css?v={V}">
<script>!function(f,b,e,v,n,t,s){{if(f.fbq)return;n=f.fbq=function(){{n.callMethod?n.callMethod.apply(n,arguments):n.queue.push(arguments)}};if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';n.queue=[];t=b.createElement(e);t.async=!0;t.src=v;s=b.getElementsByTagName(e)[0];s.parentNode.insertBefore(t,s)}}(window,document,'script','https://connect.facebook.net/en_US/fbevents.js');document.addEventListener('DOMContentLoaded',function(){{if(window.JJ_EDITOR)return;window.JJ_PX=true;fbq('init',location.hostname.slice(-19)==='justjennybeauty.com'?'595625809809184':'2040844393290901');fbq('track','PageView');fbq('track','ViewContent',{{content_type:'product',content_name:'NeuroTone Gocce',currency:'EUR'}})}});</script>
</head><body>
<div class="wrap"><main class="art">{article}</main>{side}</div>
{footer}
<script src="https://jjb-profit-dashboard.vercel.app/jjb-track.js" defer></script>
</body></html>'''

CFG = 'window.JJ_NO_ALPINE=true;window.JJ_IMG_SEL=".ed-img";window.JJ_BG_SEL=".no-bg";window.JJ_CONTENT_URL="/neurotone1/content.json";window.JJ_ASSET_BASE="/neurotone1/";'
LIVE = f'<script>{CFG}</script>\n<script defer src="/apply-content.js?v=sg3"></script>\n'
ED = (f'<script>{CFG}window.JJ_NO_APPLY=true;window.JJ_REPO_PREFIX="neurotone1/";window.JJ_LIVE_URL=location.origin+"/neurodrops-bloggen";window.JJ_READY_SEL=".offer";window.JJ_EDITOR=true;document.documentElement.classList.add("ed");</script>\n'
      '<script defer src="/apply-content.js?v=sg3"></script>\n<link rel="stylesheet" href="/editor/editor.css">\n<script defer src="/editor/editor.js?v=sg5"></script>\n')
if not os.path.exists(D + 'content.json'):
    open(D + 'content.json', 'w').write('{}')
os.makedirs(D + 'editor', exist_ok=True)
open(D + 'index.html', 'w').write(src.replace('</head>', LIVE + '</head>', 1))
open(D + 'editor/index.html', 'w').write(src.replace('<title>Acufene | Salute</title>', '<title>NeuroTone advertorial – Edit &amp; publish</title>').replace('<script src="https://jjb-profit-dashboard.vercel.app/jjb-track.js" defer></script>\n', '').replace('</head>', ED + '</head>', 1))
print('ok')
