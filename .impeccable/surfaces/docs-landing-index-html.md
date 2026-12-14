---
version: 1
slug: "docs-landing-index-html"
primary_target: "index.html"
related_targets: []
---

# Landing di Sinopia (index.html)

Scope: pagina statica autonoma (HTML, CSS, poco JS inline), pubblicabile così com'è, nessuna richiesta a terzi. Modo: Persuade.
Pubblico: società di consulenza e software che installano Sinopia on-premise con licenza. Azione: «Richiedi una demo» (mailto con indirizzo segnaposto `demo@ESEMPIO.it`).
Prove: solo PRODUCT.md, README.md, docs/FEATURES.md. Nessuna testimonianza, cifra o cliente; esempi solo sul progetto fittizio «Portale ordini · Esempio». Il ≥ 70% è un obiettivo, non si mostra.
Vincoli: logo solo dagli SVG del kit inline (animato al massimo una volta: le sue classi e i suoi id sono globali); niente sfumature, ombre o contorni aggiunti; sempre su carta (niente tema scuro di sistema); WCAG 2.2 AA; prefers-reduced-motion.
Scelte confermate dall'utente: hero interattivo (Approva, Modifica, Rifiuta funzionano); tema sempre su carta.

## Direction contract

THESIS: la pagina è un affresco a giornate. Ogni sezione è una porzione d'intonaco stesa, con i giunti visibili; l'ultima resta da stendere, col disegno in sinopia. Rifiuta l'hero SaaS con screenshot e la griglia di card con icone.

OWN-WORLD: carta calda #F4EFE6, intonaco #E9E3D6 per le giornate stese, inchiostro #121212, testo secondario #4A453D, giunti a filetto spezzato #CFC6B5. Sinopia #A83A22 solo per ciò che è aperto (tratteggio della giornata da stendere, «da stendere»). Archivo wdth 125 per i titoli, Archivo 100 per il testo, JetBrains Mono solo per codici e snippet. Tessere reali dei tipi (geometria di tessera-geometry.ts) e chip dei codici in type-*-surface/type-*-ink. Una sola sezione su inchiostro (agenti) e il piè di pagina, con calce e #E0775A.

STORY: il visitatore vede una citazione di call diventare operazioni del registro che una persona approva; capisce che persone e agenti leggono lo stesso registro con gli stessi codici; vede che si installa a casa sua; chiede una demo.

FIRST VIEWPORT: intestazione con logo animato a sinistra, link alle sezioni, «Richiedi una demo» pieno a destra. Sotto, a sinistra (7/12) il titolo del README in Archivo 125 grande, sottotitolo e di nuovo «Richiedi una demo»; a destra (5/12) la proposta d'esempio: citazione con timestamp, tre operazioni con tessera, codice, confidenza e Approva / Modifica / Rifiuta, una già approvata.

FORM: pagina editoriale a giornate, seed: none (pinned) — «Tono visivo "editoriale sinopia"… fondo carta calda; inchiostro; rosso sinopia come accento raro; Archivo largo (wdth 125) per i titoli; le tessere colorate dei tipi del registro come motivo» e «Hero: titolo e sottotitolo, a fianco una proposta d'esempio. Progetto fittizio "Portale ordini · Esempio"». Interazione firma: Approva stende le giornate della tessera dell'operazione secondo lo stato reale che ne risulta.

FINISH: unreviewed and undocumented is unfinished; this build ends with the finish review, the verdict, DESIGN.md, and every shipping raster carrying its provenance
