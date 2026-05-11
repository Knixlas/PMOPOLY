# Regelbok-implementation — checklista

Tracker för diskrepanser mellan `ÅKEPOL_Regelbok.docx` (källan) och nuvarande implementation. Sorterad **biggest first**. Regelboken ändras inte; kod/data anpassas till regelboken.

Status-emoji: ⬜ ej påbörjad · 🟡 pågår · ✅ klar · ❓ behöver klargörande

---

## A. Arkitektur-skiften (störst påverkan)

### A1. ⬜ 3 skeden — "fas" bara i Skede 2.2 (Genomförande)
**Regelboken (1.4):** Spelet är **3 skeden** — Skede 1 (Projektutveckling), Skede 2 (Planering 2.1 + Genomförande 2.2 på SAMMA bräde), Skede 3 (Förvaltning).
**Koden:** `phase1_*`, `phase2_*`, `phase3_*`, `phase4_*` (4 faser). Backend, UI och companion-app använder phase1-4.
**Bekräftat med dig (2026-05-01):** Du vill ha 3 skeden. Ordet "fas" ska **bara** finnas inuti Skede 2.2 (de 8 utförandefaserna med FAS-kort).
**Plan:**
- Backend: nya identifierare `skede1_*`, `skede2_planering_*`, `skede2_genomforande_*` (där "fas" lever som sub-state), `skede3_*`
- UI/labels: alla "Fas 1/2/3/4" → "Skede 1/2.1/2.2/3"; behåll "Fas 1–8" inuti Genomförandet
- Backwards-compat: aliasera gamla phase-namnen i game state under övergången
**Omfattning:** Stor refaktor — `engine.py`, `config.py`, `phase1.js`–`phase4.js`, `instructions.js`, companion-vyer, save/load.

### A2. ⬜ CEO / CFO / COO-kort (gimmick — bara Företagskultur)
**Regelboken (1.5, 2.3):** "8 st av varje, 24 totalt".
**Faktiska data (`L_personal.csv`):** **6 av varje, 18 totalt** (CEO-1…6, CFO-1…6, COO-1…6). Avvikelse mot regelboken — du har 6 st, inte 8.
**Innehåll:** Namn (Skepparen, Förhandlaren, Värden, Profilen, Klippan, Medlaren, Urmakaren, …), specialisering, kompetenser (STA/KOM/SAM/NOG/INN/ABM), beskrivning, 4 bedrifter, bild-path, färgteman.
**Bekräftat med dig:** Korten är en gimmick / Företagskultur-touch. Enkla.
**Plan:**
- Importera L_personal.csv till `data/0_ledning/L_personal.csv` (eller liknande)
- Setup-steg innan Skede 1: välj 1 CEO + 1 CFO + 1 COO (parallellt, alla samtidigt)
- Lagra på player-state: `ceo`, `cfo`, `coo`
- Visa i companion (kort med namn + specialisering)
- Kompetensbidraget verkar redan finnas i kortdatat — verifiera om det aktiveras i Genomförandet
**Källa:** `C:\Users\niklas.sviden\OneDrive - Åke Sundvalls Byggnads AB\SPELET 2\0. Ledning\L_personal.csv`

### A3. ✅ Branding "ÅKEPOL"/"Åkepol" istället för "PMOPOLY"
Done i akepol-skin (huvudapp) + akepol-companion (companion-vyer). Återstår i: backend strängar, README, dokumentation, domännamn (`pmopoly-production.up.railway.app`).

### A4. ⬜ Dotterbolag (nytt) — 20 bolag, bara namn-input i companion
**Källa:** `L_dotterbolag.csv` — 20 dotterbolag (DB-1…DB-20: Cornelia Stadsutveckling AB, Augustkvarteret AB, Pilbäcken Kvartersbolag, …). Alla har samma beskrivning (dotterbolag till Holiday House Holding AB).
**Bekräftat med dig:** Lämnas utanför companion. Det räcker att spelaren skriver in företagsnamnet vid "login" (vi har redan `placeholder="Ert företagsnamn"` med maxlength 60).
**Status:** Ingen kodändring behövs i companion. Eventuellt visa förslag på namn (random från CSV) som inspiration — men inte hård koppling.

### A5. ⬜ Två parallella slutpoängsberäkningar — full-game vs companion
**Regelboken (§9.1, §9.2):** Slutpoäng = Mu × (Fp + EK + TB) ÷ (BTA/1000), där Fp = FV × 30 % × Energibonus.
**Koden:**
- `backend/economics.py:126-179` (`calc_final_score`) — använder f(n) och EK_faktor 0.10/2.00.
- `backend/engine.py:3570-3609` (`_gf_finish`) — använder `score = total_fv + real_ek + tb`, ingen f(n), ingen EK_faktor, ingen `BTA / 1000`-normalisering (utan delar `score / (total_bta/1000)`). **Och** använder bara `fastigheter` (utan sålda BRF) för BTA-divisorn.
**Avvikelse:** Två versioner. Den faktiska slutskärmen i Skede 3 (engine.py) räknar ingen f(n)-multipel och utelämnar sålda BRF från BTA. `economics.calc_final_score` verkar bara användas från companion-pathen.
**Plan:** Konsolidera till en gemensam slutformel. Helst kalla `economics.calc_final_score` även från `_gf_finish`. Säkerställ att BTA-divisorn inkluderar sålda BRF (`player.total_bta` istället för `sum(p.bta for p in player.fastigheter)`).
**Omfattning:** Liten patch men hög påverkan — slutresultatet blir signifikant olika beroende på path.

---

## B. Mekaniska ändringar (medelstora)

### B1. ✅ B-ÄTA flöde
Per din clarification: B-ÄTA går till kassan, ej till TB/TG.
Fixat i `backend/companion.py::_calc_tb` + alla `projectedScore`-faser + dashboard-display + player-summary i `frontend/companion.html`. Uncommittat.

### B2. ⬜ Slutformel — verifiera mot 9.1
**Regelboken:** `Råpoäng = (FV × 30% × Energibonus + Eget kapital + TB) ÷ (BTA / 1000)`
- FV per fastighet = (driftnetto × 4) ÷ (yield/100)
- TB sätts till 0 om ABT-budget var 0 eller negativ
- BTA = placerade projekt + sålda BRF + köpta fastigheter
**Koden:** Profit_score-beräkning i `companion.py::profit_score` och `companion.html::projectedScore()`. Måste granskas formel-för-formel mot 9.1.

### B3. ⬜ Måluppfyllelse-faktor f(n) — regelbokens straffaktor är "måluppfyllelsen"
**Bekräftat med dig (2026-05-01):** Det är **samma sak** som f(n) i regelboken §9.2. Måluppfyllelsen sätts av projektmålen i Skede 1 (Q-krav, H-krav, T-krav) och avgörs av utfallet i Skede 2 (Planering + Genomförande). När utfall ≠ krav → differens → straff på råpoängen. Den är inte kopplad till fastigheterna i Skede 3, utan till Genomförandet.

**Formel (regelboken §9.2 + din linjära förlängning):**
- n = Q-avvikelse + H-avvikelse + T-avvikelse (per §7.7: Q-krav − Q-utfall om Q-utfall lägre, H samma, T-utfall − 12 om T över)

| n | f(n) |
|---|------|
| 0 | 100% |
| 1 | 90% |
| 2 | 82% |
| 3 | 75% |
| 4 | 70% |
| 5 | 65% |
| 6 | 61% |
| 7 | 58% |
| 8 | 55% |
| 9 | 52% |
| 10 | 50% |
| ≥11 | max(0, 50 − (n − 10))% (sjunker 1pp per ytterligare avvikelse, går linjärt till 0 vid n=60) |

**Påverkan:** Vid Skede 2-avslut (§7.7) sparas n stycken "avvikelsekort" framför kvarteret. Vid slutvärdering: råpoäng × f(n) = slutpoäng.

**Koden:** Söker straffaktor-tabellen. Om saknas helt: implementera. Om finns med fel värden: korrigera.

**Plan att implementera:**
- Backend: ny helper `def deviation_factor(n: int) -> float` i `economics.py` eller `models.py`
- Tillämpa multiplikatorn i slutpoäng-beräkningen (`profit_score` när phase4 + final score)
- Säkerställ att n räknas korrekt i §7.7 (Q-, H-, T-avvikelser summerade och sparade på player-state)
- Companion: visa förväntad f(n) under spelet ("Du ligger på 4 fel = 70%") så ni har feedback i realtid

**Status:** Specs klara, redo att implementera.

### B4. ⚠️ Energiklass-bonus — regelboken har fel, kodens skala är nästan rätt
**Bekräftat med dig (2026-05-01):**
- A = 1,10
- B = 1,05
- C = 1,00 (referens)
- D = 0,95
- E = **0** (hård bestraffning — E-fastighet ger 0 i FV-bidrag)

**Regelboken (§9.1) har fel värden** (säger A=1.20, B=1.15, C=1.10, D=1.05, E=1.00). Behöver uppdateras.

**Koden idag:**
- `backend/config.py:39`: `EK_FV_MODIFIER = {"A": 1.10, "B": 1.05, "C": 1.00, "D": 0.95, "E": 0.90, "F": 0.85}` — fel E (0.90 → 0), extra F-klass
- `frontend/companion.html:649,1479`: `eklMap = {'A':1.10,'B':1.05,'C':1.00,'D':0.95,'E':0.90,'F':0.85}` — samma fel

**Plan:**
- Byt E=0,90 → E=0 i config.py, companion.html (3 ställen)
- Avgör F-klass: ta bort eller F=0?
- Bonus tillämpas BARA vid slutsammanräkning (§9.1)
- Uppdatera regelboken §9.1 + §13 med rätt värden

### B5. ✅ Hörnrutor — Länsstyrelsen höjer, Skönhetsrådet sänker (bekräftat)
**Regelboken (3.7):** Båda "minska Q-krav och/eller H-krav totalt 2 steg".
**Bekräftat med dig:** Avsiktligt ändrat. Länsstyrelsen **höjer** valfritt krav, Skönhetsrådet **sänker**. Symmetri: en push, en pull.
**Status:** Texten i `game.js` är redan korrekt (uncommittad i dina pre-mods).

### B6. ⬜ T-utfall startvärde + tak-justering
**Regelboken (3.1, 5.2):** T-utfall (färgad kub) startar på 12. I **Planeringens setup** (inte tidigare) ökar det med kvarterets HÖGSTA projekts T-värde (max till 14). Kan aldrig sjunka under 8.
**Koden:** Behöver verifieras att T-justeringen sker exakt vid Planeringens setup-steg och att golvet 8 finns överallt.

### B7. ⬜ AC-val: kvarter med lägst ABT-kostnad väljer först
**Regelboken (5.4):** "Kvarteret med lägst ABT-kostnad väljer först. Övriga väljer i tur och ordning."
**Koden:** Verifiera att ordningen sätts dynamiskt baserat på ABT-kost.

### B8. ⬜ Personalstyrkan måste täcka antalet fastigheter (Skede 3)
**Regelboken (8.2):** "Vid köp av fastigheter måste personalens ackumulerade kapacitet vara lika eller över antalet fastigheter ni äger. Personalstyrkan kan inte minskas, även om ni har övertalighet."
**Koden:** Verifiera att köp blockeras om personalkapacitet < antal fastigheter.

### B9. ⬜ Moderbolagslån — konsekvenser i Förvaltningen
**Regelboken (6.2):** Om lån tagits:
- Säljkrav ner till 1 fastighet
- Köpstopp på sekundärmarknaden
- Uppgraderingsstopp för energiklasser
**Koden:** Verifiera att dessa restriktioner är hårda regler i engine.py.

### B10. ⬜ AC-val — regelboken säger "lägst BTA", koden säger "lägst ABT-kostnad"
**Regelboken (§5.1, tmp/regelbok.txt:355):** "Välj Arbetschef. Kvarteret med **lägst BTA** väljer först."
**Koden (`backend/engine.py:1860-1882`):** `candidates.sort(key=lambda p: p.abt_budget)` — sorterar på lägst kvarvarande ABT-budget.
**Avvikelse:** Helt annan storhet styr turordningen. BTA är arean (placerade projekt), ABT-budget är pengarna kvar för Genomförandet. Båda ger fattigaste kvarteret fördel men på olika sätt.
**Plan:** Antingen byt koden till `key=lambda p: p.total_bta` (matchar regelboken), eller uppdatera regelboken §5.1 till "lägst ABT-kostnad" (matchar koden + B7 + PROMPT_FORSLAG.md:205). Notera att även punkt **B7** i denna checklista citerar "lägst ABT-kostnad" från en gammal §5.4 — regelboken har skrivits om sedan dess.
**Beslut behövs:** Vilken storhet ska styra AC-turordning?

### B11. ⬜ D20-skala fel i config
**Regelboken (§3.5, §10.1):** ≤5 Allvarligt · 6–17 Standard · 18–20 Bra · 21+ Utmärkt.
**Koden (`backend/config.py:90`):** `D20_THRESHOLDS = [8, 20, 26, 9999]` — översta gränsen 8 (inte 5), nästa 20 (inte 17), bonus 26 (inte 21+).
**Användning:** `data_loader.py:382` mappar trösklarna till kolumnerna `_1_8, _9_20, _21_26, _27_plus` i CSV-händelsekort. Datat följer denna struktur, så kortens text matchar 8/20/26-trösklarna.
**Avvikelse:** Hela händelsekorts-mekaniken körs på fel skala mot regelboken. Antingen är kortens trösklar fel (8/20/26), eller så är regelboken fel (5/17/20/21+).
**Plan:**
- Sannolikt: koden + datat byter till §3.5-skalan (5/17/20/21+) och CSV-kolumnerna döps om till `_1_5, _6_17, _18_20, _21_plus`. Alla händelsekort behöver granskas och omformuleras per ny skala.
- Alternativt: regelboken uppdateras till nuvarande 8/20/26-skala om det är medvetet (men 26 är obegripligt på ett D20 + max 12 erfarenhet = max 32, det betyder att "utmärkt utfall" bara nås med ≥14 erfarenhet — det matchar inte regelbokens "endast nåbart med hög erfarenhet").
**Status:** Omfattande — påverkar alla händelse- och kulturkort. Bekräftelse-beslut behövs först.

### B12. ✅ Slutpoängens BTA-divisor inkluderar inte sålda BRF i `_gf_finish`
**Regelboken (§9.3):** "Vid slutvärderingen räknas total BTA som summan av alla projekt kvarteret PLACERAT på marken (inklusive expansioner), plus BRF som sålts efter Skede 2, plus eventuella fastigheter som köpts på sekundärmarknaden."
**Koden (`backend/engine.py:3587`):** `total_bta = sum(p.bta for p in player.fastigheter)` — BRF är borttagna från `fastigheter` vid Skede 3-setup (`engine.py:2943-2944`), så de räknas inte med. Köpta fastigheter på sekundärmarknaden läggs däremot till `fastigheter`.
**Avvikelse:** Sålda BRF saknas i BTA-divisorn, vilket ger orättvist högt jämförelsetal för kvarter som sålt mycket BRF. Detta är exakt det regelboken §9.3 vill förhindra.
**Plan:** Byt till `total_bta = player.total_bta` (som räknar alla `self.projects`, inkl. sålda BRF) i `_gf_finish`. Säkerställ att köpta fastigheter också ligger i `self.projects` (eller utöka summan).
**Omfattning:** En rad, men effekten är stor.

### B13. ⬜ START_Q_KRAV / START_H_KRAV = 4 i config, regelboken säger 6
**Regelboken (§3.1):** "Sätt två grå/svarta spelmarkörer på scoreboarden: Q-krav = 6 och H-krav = 6."
**Koden:**
- `backend/config.py:16-17`: `START_Q_KRAV = 4`, `START_H_KRAV = 4`
- `backend/models.py:322-323`: `q_krav: int = 6`, `h_krav: int = 6` (default på Player-dataclassen)
- `backend/engine.py:11`: importerar `START_Q_KRAV, START_H_KRAV` (jag har inte verifierat var de skrivs över models.py-defaulten — sök användning)
**Avvikelse:** Två sanningar i koden. Models.py är rätt mot regelboken; config.py säger 4. Risk: om någon refaktor använder config-värdena startar Q/H-krav på 4 (felaktigt).
**Plan:** Ta bort `START_Q_KRAV`/`START_H_KRAV` från `config.py` (eller sätt = 6) och säkerställ att inget annat i koden använder dessa konstanter med fel värde.

### B14. ⬜ Garantibesiktning räknar avvikelse direkt istället för antal dragna konsekvenskort
**Regelboken (§7.4):** "Slutligen dras garantibesiktningskort: **ett per draget konsekvenskort** enligt CFO:s anteckningar (T + Q + H), plus ett per leverantör på nivå 1 eller 2 som sparats på scoreboarden."
**Notera (§7.3 ruta "Q- och H-loopen kan rulla på"):** "Vissa Q- och H-konsekvenskort har utfall som drar utfallet ytterligare nedåt, då saknas fler steg och ni får dra fler kort."
**Koden (`backend/engine.py:2636-2641`):**
```
q_short = max(0, player.q_krav - player.pl_q)
h_short = max(0, player.h_krav - player.pl_h)
t_over = max(0, player.pl_t - 12)
total_cards = low_suppliers + q_short + h_short + t_over
```
**Avvikelse:** Koden räknar **avvikelsen vid skedesslut**, inte antal **faktiskt dragna** konsekvenskort. Om konsekvenskort drar utfallet ytterligare nedåt (regelboken §7.3-ruta), så har spelaren dragit fler konsekvenskort än `q_short` — men koden räknar fortfarande bara den slutliga differensen. Färre garantikort dras än regelboken kräver.
**Plan:**
- Lagra `dragna_konsekvenskort_t`, `_q`, `_h` per spelare under konsekvenshanteringen (§7.1–7.3).
- Använd summan i §7.4 istället för slutavvikelsen.
**Omfattning:** Medium — kräver att konsekvenskorts-loopen håller räkning på antal dragningar.

---

## C. Spelmoment att verifiera

### C1. ⬜ Hörnrutor — pos 1, 7, 13, 19 på 24-rutors bräde
**Regelboken (3.7, 3.1):** 24 rutor i ring, 4 hörnrutor på pos 1, 7, 13, 19.
**Koden:** `backend/config.py` BOARD_SQUARES — verifiera positioner och typer matchar.

### C2. ⬜ 13 planeringssteg + 8 utförandefaser
**Regelboken (5.3, 6.7):** 13 PL-steg, 8 GF-faser. 80 kulturkort totalt (delas).
**Koden:** Datamängderna i `data/2_planering/` och `data/3_genomforande/` — räkna. `GF_Faskort_utforande.csv` har 32 rader, måste granskas (8 faser × 4 utfall = 32?).

### C3. ⬜ Mark = 4×4 (16 celler), Tomt = 16×16 (256 celler)
**Regelboken (3.2):** Mark är ursprungliga byggrätten 4×4. Tomt är hela området 16×16.
**Koden:** Pussel-logik i `frontend/js/puzzle.js`. Verifiera dimensioner.

### C4. ⬜ Markexpansion = 5 Mkr per styck
**Regelboken (3.7):** "Markexpansion kostar 5 Mkr per styck. Beloppet dras från anskaffningssumman."
**Koden:** Verifierat — `frontend/companion.html:359` använder `+ self.mark_expansions * 5`.

### C5. ⬜ Q-krav, H-krav startvärde = 6 (från Detaljplanen)
**Regelboken (3.1):** Båda startar på 6. Justeras endast under Skede 1.
**Koden:** Initial-värden i game state. Verifiera.

### C6. ⬜ Riskbuffert-regler
**Regelboken (3.6):**
- Omslag: max 1 Rb per slag, max 1 omslag per slagomgång (ingen tredje serve)
- Sänka krav vid Skede 1→2: 1 Rb = 1 steg, T ≥ 8, Q/H ≥ 0
**Koden:** Verifiera reroll-logik och kravsänkning.

### C7. ⬜ D20 + erfarenhet, max 12, gäller INTE nämndbeslut
**Regelboken (4.1, 10):** Erfarenhetstaket är 12. Vid nämndbeslut: D20 + nämndbonus från PC, **erfarenhet räknas INTE**.
**Koden:** Verifiera båda fallen.

### C8. ⬜ Kvartertyp BOSTÄDER / BOSTAD+1 / ÖVRIGA
**Regelboken (4.4):** Klassas efter projektmix när pusslet är klart. Påverkar händelsekort i PL och FAS-kort i GF.
**Koden:** Verifiera klassificeringslogik och hur kvartertyp påverkar kort-utfall.

### C9. ⬜ Köp/sälj på sekundärmarknad
**Regelboken (8.6):**
- Bud läggs på totala marknadsvärdet, men bara 30% kontant, 70% låne­finansiering
- Lägsta accepterade bud = 80% av MV
- Banken köper alltid tillbaka för 80%
- DD-kort dras vid varje köp
**Koden:** Verifiera mekanik i Förvaltningen.

### C10. ⬜ BRF-försäljning efter Skede 2
**Regelboken (7.6):** Intäkt = MV − anskaffning + rörlig intäkt (slå projektkortets tärning).
**Koden:** Verifiera formel och tärningsslag i engine.py.

### C11. ⬜ Garantibesiktning antal
**Regelboken (7.4):** 1 garantibesiktningskort per draget konsekvenskort + 1 per leverantör nivå 1-2 sparad. Alltid ≤ 0.
**Koden:** Verifiera räkneformel.

### C12. ⬜ Energiförbättring 3 Mkr/steg, flera per kvartal
**Regelboken (8.8):** "Höj energiklass ett steg per gång till en fast kostnad av 3 Mkr per steg. Ni kan göra flera höjningar samma kvartal om kvarteret har råd."
**Koden:** Verifiera kostnad och tak per kvartal.

### C13. ⬜ Per-kvartal-limit på antal unika projekt-energiuppgraderingar
**Regelboken (§8.8):** "Ni kan göra **flera höjningar** samma kvartal om kvarteret har råd." Inget tak nämnt.
**Koden (`backend/engine.py:3287`):** `ENERGY_UPGRADE_PROJECTS_PER_QUARTER = {1: 3, 2: 2, 3: 1, 4: 0}` — hård limit på antal unika projekt per kvartal.
**Avvikelse:** Koden är striktare än regelboken. Antingen ska limiten bort, eller så ska regelboken §8.8 uppdateras till att förklara taket.
**Plan:** Bekräfta med Niklas: är taket avsiktligt (spel-balans + spelplan)? Om ja, lägg in det i regelboken §8.8. Om nej, ta bort konstanten och låt ekonomin styra (man kan inte uppgradera om man inte har råd).

### C14. ⬜ Kvartertyp-terminologi: STAPLAD/KOMPLEX vs BOSTAD+1/ÖVRIGA
**Regelboken (§4.4):** Tre kvarterstyper är **BOSTÄDER**, **BOSTAD+1**, **ÖVRIGA**.
**Koden (`backend/models.py:421-426`):** Returnerar "BOSTÄDER", "STAPLAD", "KOMPLEX".
**Förekomst:** `engine.py:2200-2201`, `companion.py`, FAS-kort-CSV (`req_b/req_s/req_k`), troligen även frontend.
**Avvikelse:** Helt annan terminologi i kod + data jämfört med regelboken. Påverkar UI/labels och CSV-fältnamn.
**Plan:**
- Rename `STAPLAD` → `BOSTAD+1`, `KOMPLEX` → `ÖVRIGA` i kod.
- Uppdatera FAS-kortens kolumner: `Negativt B/S/K` → `Negativt B/B1/Ö` (eller behåll bokstavskoder och dokumentera mappningen).
- Synka labels i frontend och companion.
**Omfattning:** Medium — söka-och-ersätta i kod + CSV, plus UI-strängar.

### C15. ⬜ Köp/sälj på sekundärmarknaden blockerad i Q4
**Regelboken (§8.3, §8.6):** "Hantera köp/sälj på sekundärmarknaden om bolagsledningen vill" — sker varje kvartal Q1–Q4.
**Koden (`backend/engine.py:3349`):** `if q > 3 or room.f4_no_trading: _f4_finish_player_turn(...)` — marknaden stängs efter Q3.
**Avvikelse:** Regelboken nämner inte att Q4 ska låsa marknaden. Slutvärdering sker först **efter** alla 4 kvartal (§8.11), så Q4-affärer borde gå att göra innan slutvärdering.
**Plan:** Bekräfta intentionen. Om Q4 ska tillåtas: ändra `q > 3` → `q > 4`. Om Q4 ska låsas: dokumentera i regelboken §8.6 eller §8.11.

---

## D. Småfix (kosmetiska / terminologi)

### D1. ⬜ Skedesnamn i UI
"Fas 1: Projektutveckling" → "Skede 1: Projektutveckling"
"Fas 2: Planering" → "Skede 2.1: Planering"
"Fas 3: Genomförande" → "Skede 2.2: Genomförande"
"Fas 4: Förvaltning" → "Skede 3: Förvaltning"

### D2. ⬜ Anskaffning vs anskaffningskostnad
**Regelboken (5.1):** "Skriv inte anskaffningskostnad" — anskaffningen är budget, aldrig kostnad.
**Koden:** Sök efter "anskaffningskostnad" och byt mot "anskaffning".

### D3. ⬜ Termordlista i regelboken finns — bygg in i companion-tooltips
Termer som STA/KOM/SAM/NOG/INN/ABM, BTA/BYA, ABT-budget vs ABT-kostnad etc. har klara definitioner i §11–12.

### D4. ⬜ Länsstyrelsen-hörnrutan sänker, regelboken säger sänka, B5-beslutet säger höja
**B5 är bekräftad:** Länsstyrelsen höjer Q/H-krav, Skönhetsrådet sänker (asymmetri push/pull).
**Koden (`backend/engine.py:387-395`):** Länsstyrelsen sänker `h_krav` med 2. Skönhetsrådet sänker `q_krav` med 2. Båda sänker.
**Regelboken (§3.7):** Båda sänker totalt 2 steg.
**Avvikelse mot bekräftad design:** Koden följer regelboken (båda sänker), inte B5-beslutet (Länsstyrelsen höjer). Behöver patchas så Länsstyrelsen höjer (`player.h_krav += 2` eller väljbart Q/H +2).
**Plan:** Ändra `engine.py:387-395` så Länsstyrelsen höjer Q och/eller H valfritt med totalt 2 steg. Skönhetsrådet är redan rätt (sänker Q med 2; kanske byt till "valfritt Q/H sänk 2 steg" enligt regelboken). Uppdatera companion-instruktionstext (verifierad rätt i `game.js`).

---

## E. Övrigt / oklara

### E1. ❓ Energiklass F finns i koden men inte i regelboken
Regelboken §9.1 listar bara A–E. Koden har F-klass i `eklMap` (värde 0.85). **Fråga: tas F bort eller behålls?**

### E2. ❓ EK-faktor i score (0.10 om EK ≥ 0, 2.00 om < 0)
Finns i `companion.html` profit_score. Inte i regelboken. **Är detta avsiktligt?**

### E3. ❓ Yieldkort uppdaterar yield löpande
**Regelboken (8.5, 8.11):** Marknadsvärde varierar mellan kvartalen pga yieldkort. Kolla att frontend reagerar på yield-uppdatering varje kvartal.

### E4. ❓ Datamängdsavvikelser — CSV vs §1.5
**Regelbokens §1.5 listar antal kort per typ.** Jämförelse mot CSV:erna i `data/`:

| Korttyp | Regelboken §1.5 | Faktiskt antal i CSV | Status |
|---------|----------------|----------------------|--------|
| Projektkort | 45 | 45 (`PU_projekt.csv`) | OK |
| Händelsekort PU (politik/dialog) | 52 | 40 (`PU_poldia.csv`) | **−12 saknas** |
| PL-händelsekort | 56 | 56 (`PL_Händelsekort.csv`) | OK |
| Konsekvenskort | 32 | 32 (`GF_konsekvenskort.csv`) | OK |
| Garantibesiktning | 44 | 48 (`GF_garantibesiktning.csv`) | **+4 extra** |
| Kulturkort | 80 | 80 (`GF_kultur.csv`) | OK |
| F-händelsekort | 10 per typ × 4 = 40 | 80 (`F_händelsekort.csv`) | **dubbelt** (data har 4×20?) |
| Omvärldskort | 16 | 16 (`F_omvärldskort.csv`) | OK |
| Yieldkort | 16 per typ = 32 | 32 (`F_yield.csv`) | OK |
| DD-kort | 15 | 16 (`F_DD.csv`) | **+1 extra** |
| Kvartalskort | 8 per kvartal × 4 = 32 | 32 (`F_kvartal.csv`) | OK |
| F-personal | 8 FC + 15 FS = 23 | 24 (`F_personal.csv`) | **+1 extra** |
| CEO/CFO/COO | 24 (8 per) | 18 (6 per) | A2 bekräftad gimmick |

**Frågor:**
- Är dessa avvikelser avsiktliga eller buggar i datan? Bör regelboken §1.5 uppdateras till faktiska antal, eller bör datan justeras till regelbokens antal?

### E5. ❓ Hörnrute-positioner i Skede 1-brädet
**Regelboken (§3.7, snabbreferens):** "24 rutor i ring med fyra hörnrutor". Specificerar inte exakt position.
**Koden (`backend/config.py:120-145`):** Hörnrutorna ligger på pos 1 (Stadsbyggnadskontoret/start), 7 (Stadshuset), 15 (Länsstyrelsen), 19 (Skönhetsrådet).
**Anmärkning:** På ett 24-rutors bräde är de naturliga "hörnen" pos 1, 7, 13, 19 (var 6:e ruta). Koden hoppar 7→15 (åtta steg) och 15→19 (fyra steg), vilket är asymmetriskt.
**Fråga till Niklas:** Är pos 15 + 19 medvetet (matchar fysisk spelbrädesdesign)? Eller bör Länsstyrelsen flyttas till pos 13 för symmetri?

### E6. ❓ GF_Faskort_utforande.csv — 31 rader, regelboken säger "Ett per utförandefas (8 st)"
**Regelboken (§1.5):** "FAS-kort: Ett per utförandefas (8 st), tre kolumner per kvartertyp och fyra utfallsnivåer."
**Datat:** 31 rader. Fördelning per fas:
- Fas 1: A,B,C,D (4)
- Fas 2: A,B,C,D (4)
- Fas 3: A,B,C,D (4)
- Fas 4: A,B,C,D (4)
- Fas 5: A,B,C,D,E (5)
- Fas 6: A,B,C (3)
- Fas 7: A,B,C,D (4)
- Fas 8: A,B,C (3)
**Avvikelse:** Olikt antal kort per fas (3–5). Regelboken antyder 1 kort per fas, datat antyder att flera kortvarianter dras slumpvis per fas. Strukturen är oklart dokumenterad.
**Fråga:** Är 31 kort rätt (varieras per fas), eller ska det vara 8 (ett per fas)? Bör §1.5 förtydligas?

---

## Loggning

| Datum | Punkt | Status | Noter |
|-------|-------|--------|-------|
| 2026-05-01 | A3 | ✅ | akepol-skin + akepol-companion mergat/pushat |
| 2026-05-01 | B1 | ✅ | B-ÄTA flödar till kassan, inte TB/TG. Uncommittat i working tree. |
| 2026-05-01 | A1 | bekräftat | 3 skeden, "fas" bara i Skede 2.2 |
| 2026-05-01 | A2 | bekräftat | L_personal.csv har 6/6/6 = 18 kort (inte 24 som regelboken säger). Gimmick-stil. |
| 2026-05-01 | A4 | bekräftat | L_dotterbolag.csv lämnas utanför companion — företagsnamn-input räcker |
| 2026-05-01 | B5 | bekräftat | Länsstyrelsen höjer, Skönhetsrådet sänker — avsiktlig avvikelse från regelboken |
| 2026-05-01 | B3 | specat | Måluppfyllelse = f(n) från regelboken §9.2 + linjär till 0 vid n≥11. Ej kopplat till fastigheter, kopplat till Genomförandet. |
| 2026-05-01 | B4 | ✅ | Energiklass: A=1.10, B=1.05, C=1.00, D=0.95, E=0. F-klass borttagen. Regelbok + Verksamhetsplan uppdaterade i OneDrive. Commit `fba6b74` på `slutformel-fix`. |
| 2026-05-01 | B3 | ✅ | f(n) implementerat i `backend/economics.py` (`deviation_factor`, `calc_deviation_n`) + applicerat på slutpoäng + display i companion. Commit `fba6b74` på `slutformel-fix`. |
| 2026-05-01 | B2 | ✅ | Grundformel `+ TG` → `+ TB` (Mkr) per §9.1. TB=0 om ABT-budget ≤ 0. Commit `fba6b74` på `slutformel-fix`. |
| 2026-05-11 | A5, B10–B14, C13–C15, D4, E4–E6 | sveps-upptäckt | Regelvakts heltäckande svep av aktuell `ÅKEPOL_Regelbok.docx` (2026-05-03) mot kod + data identifierade 13 nya punkter. Mest kritiskt: B11 (D20-skala fel), B12 (BTA utelämnar sålda BRF), A5 (två slutformler), B10 (AC-val BTA vs ABT). |
| 2026-05-11 | B12 | ✅ | BTA-divisor i `_f4_final_valuation` (engine.py:3586-3590) räknar nu placerade projekt (inkl. sålda BRF via `player.total_bta`) + köpta sekundärmarknadsfastigheter. Matchar `economics.calc_final_score`. Commit-hash: uncommittad. |
