# Förvaltning 2.0 – designdokument

Resultat av designsession 2026-05-09. Beskriver den omarbetade Fas 4 där fastigheterna är bärande spelelement, korten ersätter formler, och tre transaktionstyper drivs av en gemensam MV-tabell.

## Bärande designprinciper

1. **Fastigheterna är centrum.** Tidigare projektkort ersätts av fastighetskort. Varje fastighet har ett eget DN-värde som bestäms vid Fas 3-slut baserat på anskaffning, Q-poäng och typens yield-baseline. Skillnader skapas både av storleksvariation och av korten som fastigheten samlar på sig under spelets gång.

2. **Korthögar per fastighet.** Varje fastighet blir en tableau med synliga och hemliga kort. Andra spelare ser energiklass, DN-kort och vissa modifieringar; DD- och händelsekort kan vara dolda.

3. **Hela tal som regel, halvor undantag.** All grundmatte i hela mkr. Procenträkning undviks. Halvsteg endast från energiklass, hanteras med ett 0,5-kort per spelare.

4. **Modulär design.** Grundregeln är enkel och lärbar på 30 minuter. Komplexitet flyttas till expansioner (energiprojekt, lån, förhandling, refinansiering).

5. **Korten ersätter formler.** Tryckta kort och tabeller används istället för räkneregler. Spelaren letar upp, räknar inte.

## Övergången från Fas 3 till Fas 4

Vid Fas 3-slut färdigställs varje fastighet och får tre värden bestämda:

- **DN (årligt)** beräknas som anskaffning × typens yield-baseline. Bostäder (4%): DN = anskaffning × 0,04. Kommersiellt (5%): DN = anskaffning × 0,05. Avrundas till närmaste heltal. Q-poäng kan ge en mindre justering uppåt (premium-fastighet).
- **Energiklass** sätts baserat på H (Hållbarhet) – tabell H 0-1=E, 2-3=D, 4-5=C, 6-8=B, 9-10=A.
- **MV** beräknas via MV-tabellen (DN × startyield för typen).

DN står tryckt på fastighetskortet, energiklass markeras med en clip eller stämpel.

**BRF som särfall.** Bostadsrättsföreningar säljs ut till medlemmar vid Fas 4-start – utvecklaren förvaltar inte fastigheten löpande. BRF säljs för MV plus eventuell extra vinst (säg 10 mkr som standard). Konsekvens- och garantikort kan inte placeras på BRF eftersom utvecklaren inte är i förvaltningsroll.

**Konsekvens- och garantikort.** Spelaren drar både konsekvenskort och tillhörande garantikort. Det fastighet som får konsekvenskortet får också det länkade garantikortet (de stannar tillsammans). Spelaren väljer på vilken fastighet de placeras. BRF:er är immuna mot dessa kort.

Effekten kan vara DN-drag, MV-justering, energiklass-degradering, eller andra saker beroende på korttypen. Ett "hållbarhetsproblem"-konsekvens kan t.ex. degradera energiklassen ett steg snarare än att direkt påverka DN.

**Lånebelopp.** Lånebeloppet är förtryckt på fastighetskortet: **70% × MV vid förvärv, avrundat till närmaste 10 mkr**, capad så lån ≤ MV. Olika fastigheter får olika faktisk belåningsgrad (oftast 60-80%). Det skapar naturlig variation i risk-profil – vissa fastigheter är nästan-överbelånade och känsliga för yieldhöjningar, andra har stora marginaler.

**Övergångsekonomin.** Spelaren ärver byggnadskreditivet från Fas 1-3 som måste lösas vid Fas 4-start. Sekvensen:

1. **Beräkna TB (täckningsbidrag).** TB = byggnadskreditiv - utvecklingskostnad - faktisk byggkostnad. Räknas ut vid övergången baserat på spelarens val i Fas 1-3.

2. **Sälj BRF (om sådan finns).** BRF MV + extra (10 mkr) flödar in i kassan.

3. **Ta nya lån** på övriga fastigheter enligt deras förtryckta lånebelopp. Lånen flödar in i kassan.

4. **Återbetala byggnadskreditivet** i sin helhet.

5. **Slutkassan vid Fas 4-start** = TB + BRF-intäkt + summa nya lån - byggnadskreditiv

Exempel: kreditiv 335, utveckling 25, bygge 275 → TB 35. BRF intäkt 110. Nya lån 70+70+110 = 250. Kassa: 35 + 110 + 250 - 335 = **60 mkr**.

Spelaren börjar Fas 4 med ungefär 30-100 mkr i kassan. Tighter ekonomi än en naiv "spelaren får hela lånet som cash"-modell.

**Om kassan inte räcker att lösa kreditivet.** Då måste fastigheter säljas direkt vid Fas 4-start. Pedagogisk hård lärdom: bygga inom budget i Fas 1-3 är livsavgörande för Fas 4.

## Personal: FC och FS

Båda måste anställas. Inga separata kostnader eller kapacitetstak – varje FC/FS har istället egenskaper som påverkar spelet på fastighetsnivå.

### FC-arketyper

Fastighetschefen har två huvudegenskaper (förhandling och motstånd mot konsekvens) plus eventuell specialeffekt. Trade-offs är inbakade så att ingen arketyp är strikt bättre – spelaren väljer baserat på portföljens behov.

| FC-typ | Förhandling | Motstånd konsekvens | Specialeffekt |
|---|---|---|---|
| *Förhandlaren* | +3 | -1 | – |
| *Skölden* | -1 | +3 | – |
| *Generalisten* | +1 | +1 | – |
| *Nätverkaren* | +1 | 0 | drar 1 extra typ-händelsekort/kvartal (väljer typ) |
| *Den lugna* | 0 | +2 | -1 mkr räntedrag på en valfri fastighet |
| *Tekniska experten* | 0 | 0 | +3 på alla energiuppgraderingsslag |

FC- och FS-egenskaper kan inkludera "+X på energiuppgraderingsslag" som en återkommande modifier. Kombineras med Energirevisor-personkort kan en spelare nästan garantera en uppgradering.

*Förhandlingsvärdet* används vid förstavalsmekaniken för nya fastigheter (se nedan).

*Motstånd konsekvens* aktiveras när konsekvenskort dras eller hotar fastighetens DN. Hög motstånd kan blockera kortet helt eller halvera dess effekt (detaljutformning beslutas vid balansering).

### FS-arketyper

Förvaltningsstaben kompletterar FC:n med taktiska egenskaper. Exempel som behöver utvecklas:

- *Margareta "Rivaren"* – tar bort 1 konsekvenskort per omgång
- *Per "Kvalitetsoptimeraren"* – +1 DN på fastighet med högst Q
- *Lars "Spionen"* – får titta på 1 motståndarkort per omgång
- *Sara "Besiktningsgeniet"* – ignorerar första garantibesiktningskortet per fastighet

Egenskapernas styrka kalibreras så att ingen blir överdriven: rivare-typer kan begränsas till X gånger per spel, spioner till en titt utan offentliggörande av innehållet.

### Personkort – taktiska engångsegenskaper

Vid sidan av FC/FS-arketyperna (passiva baseline-bonusar) finns två separata kortlekar med **personkort**: en för FC-personkort och en för FS-personkort. Korten ger engångseffekter som "förhandlingsfördel +3", "avslå fientligt bud", "auto-success vid energiuppgradering", "skicka tillbaka ett konsekvenskort", etc.

**Vid spelets start** drar varje spelare 2 FC-personkort + 2 FS-personkort.

**Vid varje "personalpunkt" på spelbrädet** drar spelaren 1 personkort av valfri typ (FC eller FS).

Personkort är taktiska resurser, inte strategisk baseline. De låter spelaren göra punktinsatser i kritiska ögonblick: avvärja en margin call, kapa förstavalet på en fastighet, skydda en fastighet från ett brutalt händelsekort.

Cap på hand: max 6 personkort totalt (3 FC + 3 FS). Spelaren måste välja vilka som behålls om handen blir full.

## Fastigheter, DN och DN-kort

Varje fastighet har sitt eget DN-startvärde, bestämt vid Fas 3-slut (se övergångssektionen). DN står tryckt på fastighetskortet. På fastigheten placeras dessutom ett **DN-kort** (1, 2, 3, ..., upp till 10) som alltid visar aktuellt synligt DN. När en synlig modifierare läggs till (konsekvens, händelse, energi-uppgrade, type-specifik kort) byts DN-kortet till nya värdet.

**Synligt vs verkligt DN.** Hemliga modifierare (DD, hemliga händelsekort, hemliga storkundsbonusar) ackumuleras dolt hos spelaren. Vid intäktsfasen flyttas pengar enligt verklig summa. Andra spelare gissar utifrån synlig totalsumma och kassainjektionens storlek.

**Värdet av dold DN:**

1. *Extra cash flow varje kvartal* – du tar in mer än andra spelare räknat ut.
2. *Strategisk reveal vid sälj* – du kan exponera dold DN för att kräva högre pris om köparen budar baserat på synligt MV.
3. *Avvärjning av margin call* – vid kris kan du exponera dold DN för att höja effektiv DN och därmed MV, vilket kan lösa margin call:en. Kostnaden är att surprise-effekten försvinner.
4. *Negotiation leverage* – du vet att din fastighet är värd mer än andra tror.

**Cap per fastighet.** Effektiv DN cap:as till **bas-DN × 2**, med absolut maxtak vid 15. Det betyder en fastighet kan max fördubbla sin DN genom energi, uppgraderingar och tillfälliga bonusar. Större projekt har därmed större uppgraderingspotential, vilket belönar att bygga stort i Fas 1-3.

För din portfölj som exempel: HR bas 4 → cap 8. Kontor bas 7 → cap 14. Stadshammen bas 3 → cap 6.

Verkligt DN kan teoretiskt vara högre genom hemliga kort, men marknaden räknar alltid på synligt DN för MV-uppslag. En "maxad" fastighet på synligt cap kan i hemlighet vara värd ännu mer för ägaren – men marknaden känner inte den extra DN:en, så MV är densamma.

DN-kort range utökas till 1-15 för att täcka stora fastigheter. MV-tabellen utökas motsvarande.

## Kvartalsintäkt och restkort

Spelet körs i kvartal men DN är angiven som årligt värde på fastighetskorten. Vid intäktsfasen varje kvartal:

1. Spelaren summerar total årlig DN över alla sina fastigheter
2. Dividerar med 4 (avrundning nedåt)
3. Det är kvartalets cash-intäkt

Eftersom årlig DN sällan är delbar med 4 uppstår en residual (0-3 mkr per kvartal). Denna hanteras med **restkort**.

**Restkortsmekaniken**

Varje spelare har 3 restkort vid årets början. Restkort är inte ett strategiskt val – de hanterar avrundning automatiskt:

- 0 ifrån (perfekt landning, total DN delbar med 4): inget händer
- 1 ifrån (residual 1 mkr): spendera 1 restkort
- 2 ifrån (residual 2 mkr): spendera 2 restkort
- 3 ifrån (residual 3 mkr): spendera 3 restkort

Restkort spenderas automatiskt och ger 1 mkr extra cash per kort. Om spelaren saknar restkort tas förlusten – livet är orättvist.

**Återställning.** Vid årets början får varje spelare 3 nya restkort, max 3 i hand. Detta tvingar spelaren att tänka inom en finanspolitisk horisont per år.

**Praktisk implementation.** En kompakt referenstabell på spelplanen visar kvartalscash + restkort för olika DN-totaler. För DN > 10 dekomponerar spelaren i tiotal + entaler.

## Energiklass och uppgraderingar

Energiklass sätts vid Fas 3-slut baserat på H-värdet:

| H-värde | Energiklass |
|---|---|
| 9-10 | A |
| 6-8 | B |
| 4-5 | C |
| 2-3 | D |
| 0-1 | E |

Energiklass påverkar bara DN. MV följer naturligt eftersom MV = DN / yield.

| Klass | DN modifier |
|---|---|
| A | +2 |
| B | +1 |
| C | 0 |
| D | -1 |
| E | -2 |

Total energi-swing: ±2 DN. Inga halvsteg – energin är alltid hela mkr. (0,5-kortet är därmed struket ur spelet.)

**Bas-DN vs effektiv DN.** Fastighetskortet visar *bas-DN* (anskaffning × yield-baseline, oberoende av energiklass). Energi-modifier läggs till för att få *effektiv DN*, som visas på DN-kortet placerat under fastigheten.

Exempel: Stadshammen anskaffning 80 vid bostäder-yield 4% → bas-DN 3. Med energiklass B (+1) → effektiv DN 4 visas på DN-kortet. Efter uppgradering till A → effektiv DN 5.

För MV-uppslag används effektiv DN i MV-tabellen.

**Energiklass-clipset är en label, inte en effekt.** DN-kortet bär den faktiska DN-effekten (inklusive energi-modifiern inbakad). Energiklass-clipset är en visuell etikett som visar vilken klass fastigheten är i – vilket behövs för:

- Vissa kort-effekter målar mot klass ("Hållbarhetsproblem – degradera energiklass ett steg"). Då behöver alla se vilken klass fastigheten är i.
- Visuell signal vid bordet – en A-klass premium-fastighet är direkt igenkännbar.
- Cap-uträkning – när energi inte längre kan höjas (redan A) vet alla.

När energi uppgraderas eller degraderas: clipset byts AND DN-kortet uppdateras med +1 eller -1 för att reflektera ny effektiv DN.

### Köpbara uppgraderingar i Fas 4

| Upgrade | Kostnad | Tärningskast | Effekt | Cap |
|---|---|---|---|---|
| Energiuppgradering (per steg) | 5 mkr | D20 ≥ 10 | +1 energiklass-steg, +1 DN | upp till A |
| Renovering | 30 mkr | D20 ≥ 8 | +1 DN | max +2 DN |
| Hyresgästanpassning | 20 mkr | D20 ≥ 12 | +1 DN | en gång per fastighet |
| Smart building tech | 40 mkr | D20 ≥ 10 | +1 DN och +1 energiklass-steg | en gång per fastighet |
| Tillbyggnad | 80 mkr | D20 ≥ 14 | +1 DN | kräver byggrätt |

Vid misslyckat tärningskast: kostnaden är ändå spenderad, ingen uppgradering sker. Spelaren kan försöka igen senare kvartal.

FC- och FS-egenskaper kan ge "+X på energiuppgraderingsslag" som modifier till tärningskastet, vilket sänker risken för misslyckande. Personkort som "Energirevisor" kan ge auto-success för en specifik uppgradering.

I expansionen kan kostnaden istället följa en *scaling*: E→D 3 mkr, D→C 5 mkr, C→B 8 mkr, B→A 12 mkr. Det belönar tidiga uppgraderingar och gör A-klass till en premium-investering.

Total cap på effektiv DN: bas-DN × 2 per fastighet, absolut max 15 (se Fastigheter, DN och DN-kort).

## Marknadskartan – två yielder

Två separata yieldspår på spelplanen:

- **Bostäder**: startyield 4%, spann 2%-6%
- **Kommersiellt**: startyield 5%, spann 3%-7%

Pekare visar nuvarande yield. Tre omvärldskort ligger uppvända i kön framför kartan – spelarna ser vad som väntar de tre kommande kvartalen.

**Rörelser.** Omvärldskorten påverkar yielden i 0,5pp-steg. Det finns *ett* speciellt 1pp-kort i leken som ger större drag. Maximal swing över tre kvartal blir därför 2pp i någon riktning.

**Swap-mekaniken.** Vissa omvärldskort har en swap-egenskap: "Byt ett av de tre kommande korten med ett från toppen av leken." Detta skapar disruption i en annars förutsägbar prognos. Den dragande spelaren väljer vilket framtidskort som byts. Det utbytta kortet läggs synligt i en "förkastat"-hög så all info blir publik.

**Yielden påverkar bara MV, inte DN.** DN modifieras enbart genom kort (typer, energiklass, upgrades, konsekvens, händelse, DD, varning). Yielden påverkar bara värdering vid köp, sälj, fientliga bud och tvångsförsäljning.

## MV-tabellen

Tryckt på spelplan eller separat referenstavla. Yield i kolumn, synligt DN i rad. Varje cell innehåller tre värden i format **Tvång / Normal / Fientlig**.

Beräkning: MV = effektiv DN / yield (där effektiv DN inkluderar energi-modifier). Tvång = 0,7 × MV, Normal = 1,0 × MV, Fientlig = 1,2 × MV. Avrundning till närmaste 5 mkr för läsbarhet. Ingen separat "energi-MV-justering" – energin är redan inbakad i DN.

Fientligt bud-multiplikatorn justerades från 1,5 till 1,2 eftersom säljaren också har stoppkort som försvar. Vid 1,5 + stoppkort blev fientliga bud i praktiken aldrig genomförbara – för dyra för köparen och alltför enkla att avvärja. Med 1,2 är de fortfarande ett verkligt premium men ekonomiskt rimliga.

Centrala spannet:

| DN | 3% | 3,5% | 4% | 4,5% | 5% | 5,5% | 6% |
|---|---|---|---|---|---|---|---|
| 3 | 70/100/150 | 60/85/130 | 55/75/115 | 45/65/100 | 40/60/90 | 40/55/80 | 35/50/75 |
| 4 | 95/135/200 | 80/115/170 | 70/100/150 | 60/90/135 | 55/80/120 | 50/75/110 | 45/65/100 |
| 5 | 115/165/250 | 100/145/215 | 90/125/190 | 80/110/165 | 70/100/150 | 65/90/135 | 60/85/125 |
| 6 | 140/200/300 | 120/170/255 | 105/150/225 | 95/135/200 | 85/120/180 | 75/110/165 | 70/100/150 |
| 7 | 165/235/350 | 140/200/300 | 125/175/265 | 110/155/235 | 100/140/210 | 90/125/190 | 80/115/175 |

Fullständig tabell täcker 2-7% i 0,5pp-steg och DN 1-10. Effektiv DN (inkl. energi-modifier) används som rad-uppslag.

## Köp- och säljmekaniker

**Frivillig försäljning.** Vid kvartalsslut kan en fastighet säljas till "marknaden" (banken) för normal MV (1,0× cellen). Spelaren förlorar DN-flöde men får cash direkt.

**Fientligt bud.** Vilken spelare som helst kan lägga ett fientligt bud på en motståndares fastighet för 1,2× synligt MV. Mottagaren MÅSTE sälja om hen inte har ett "stoppkort" som dragits från händelsekortleken. Hemliga kort på fastigheten flyttar med vid försäljning.

**Tvångsförsäljning.** Triggas av margin call (lån > MV) eller negativ kassa efter alla utgifter. Auktion utlyses; lägstapris = 0,7× synligt MV. Andra spelare lägger bud, högsta vinner. Om ingen budar går fastigheten till banken för 0,7×. Hemliga kort avslöjas vid tvångsauktion (ej säljarens val).

**Förhandlad försäljning** (expansion). Två spelare kan komma överens om eget pris. Inte grundregel – undviker att förhandling drar ut spelflödet.

## Förstaval vid nya fastigheter

När en ny fastighet kommer ut på marknaden och flera spelare är intresserade avgörs förstavalet i tre nivåer:

**Nivå 1 – Förkjöpsrätt-kort.** Spelare med matchande typ-bunden förkjöpsrätt-kort (se Korttyper) kan spela det. Endast en spelare spelar → vinner direkt och köper.

**Nivå 2 – Tärningskast vid flera kort.** Om flera spelare spelar matchande förkjöpsrätt-kort: de går till tärningskast mellan sig. Korten förbrukas oavsett utfall.

**Nivå 3 – Tärningskast utan kort.** Om inga matchande kort spelas: alla intresserade spelare tärningskastar.

**Tärningskasts-formeln:**

> Total = (antal egda fastigheter, max +5) + FC förhandlingsvärde + D10-slag

Högsta värdet vinner. Lika resultat → ny tärning bara mellan de oavgjorda.

D10 är medvetet vald: ger underdog en chans (luck-component är märkbar) men belönar etablering och FC-val (skill-component dominerar i längden). En etablerad spelare med stark FC vinner i 70-80% av fallen, en underdog med tur kapar förstavalet i resten.

Cap på fastighetsantal-bonus (+5) förhindrar runaway-effekten där en stor portfölj automatiskt cementerar fördelen.

## Korttyper

### Händelsekort per typ

Differentieringen mellan kontor/handel/industri/bostäder kommer från omvärldskortens fördelning, inte från räkneregler:

- *Bostäder* = få och milda kort (trygghet)
- *Kontor* = många, ofta i kluster (cyklisk)
- *Handel* = trendknutna (volatilt åt båda håll)
- *Industri* = sällsynta men stora utslag (boom or bust)

Exempelkort:

- "Förlorad hyresgäst kontor -1 DN" (direkt och synlig)
- "Handelsdöd i centrum – alla handel -1 DN och +1 varningskort var" (direkt)
- "Industriboom – alla industri +2 DN" (direkt och permanent)
- "Premiumkontor sökes – drag 1 FS-personkort" (om uppskjuten effekt önskas, sker via personkort istället)

**Designprincip: alla händelse-, omvärlds- och kvartalskort har antingen DIREKT effekt eller skapar ett kort som kan spelas senare.** Ingen "i två omgångar"-mekanik – den blev tråkig att tracka. Om uppskjuten påverkan behövs så får kortet säga "drag ett FC- eller FS-kort", som spelaren kan timinga själv.

### Förkjöpsrätt-kort (typ-bundna)

Varje typ-händelsekortlek (kontor, handel, industri, bostäder) innehåller några förkjöpsrätt-kort som binder spelaren till sin specialisering:

- *Kontorsmarknadens insider* (kontorsleken): "Spela när en kontorsfastighet kommer ut på marknaden. Du får automatiskt förstaval (om ingen annan spelar matchande kort)."
- *Bostadsproducents kontakt* (bostadsleken): samma fast för bostäder
- *Handelsmäklarens nyhet* (handelsleken): handel
- *Industrioperatörens tip* (industrileken): industri

Synergin: en specialist drar fler kort av sin typ → får fler förkjöpsrätt-kort av rätt sort. Specialiserad portföljstrategi belönas utan att straffa breddspelaren – breddspelaren har bredare kortportfölj men färre per typ.

### Konsekvens- och garantibesiktningskort

Dras vid Fas 3-slut. Spelaren får både konsekvenskort och tillhörande garantikort i en *länkad par*. Båda placeras på samma fastighet (länket bryts inte). Spelaren väljer fritt på vilken fastighet de placeras med två restriktioner:

- BRF-fastigheter är immuna – inga konsekvens/garantikort kan placeras där
- Vissa kort är typ-bundna och kan bara placeras på matchande fastighetstyper (t.ex. "Otäta tak" inte på parkeringsdäck)

**Effekttyper.** Konsekvenskort kan slå mot olika dimensioner – inte bara DN:

- *DN-drag*: vanligaste, sänker fastighetens årliga intäkt
- *MV-justering*: sänker försäljningsvärdet utan att röra DN
- *Energiklass-degradering*: ett "hållbarhetsproblem" kan flytta fastigheten ett steg ner i energitabellen, vilket ger både DN- och MV-effekt
- *Räntepåslag*: vissa konsekvenser kan tvinga refinansiering till sämre villkor (expansion)

Riskbuffert kan användas för att ta bort ett konsekvens/garantikort. FC-egenskaper (Skölden, Den lugna) kan reducera eller blockera effekten.

### DD-kort (Due Diligence)

Hanteras dolt per fastighet. Innehåll varierar från positivt (ankarhyresgäst, marknadsfördel) till negativt (legal tvist, miljörisk). Avslöjas vid försäljning eller tvångsauktion.

### Händelsekort per fastighet

Dras varje omgång (ett per fastighet). Hemliga eller synliga beroende på korttyp.

### Varningskort

Specialkort som inte ger omedelbar DN-effekt. Vid *tre varningskort på samma fastighet* avslöjas alla, fastigheten får permanent -1 DN-kort offentligt, korten flyttas till händelsehistorik. Kan inte tas bort efter triggning. Skapar långsamt tickande risk – och förhandlingsläge för köp/sälj på fastigheter med två varningar.

**Underkategori: Energi-varningskort.** Vissa varningskort är energi-relaterade ("Hållbarhetsbrist upptäcks", "Underhållssatsning uppskjuten"). Vid *tre energi-varningskort på samma fastighet* sänks energiklassen ett steg automatiskt (motsvarande -1 DN och nytt energi-clip). Detta är den enda mekanism utöver konsekvenskort vid Fas 3-slut som kan sänka energiklass – vanliga händelsekort kan inte spontant degradera energi.

Energi-varningskort kommer både från Skede 2.2-leken (om du inte byggt med god hållbarhet i Fas 1-3) och från typ-händelsekortlekarna under Fas 4. Det skapar långsiktig konsekvens av Fas 1-3-besluten även när Fas 4 är igång.

### Omvärldskort

Påverkar marknadskartan (yielden) eller hela bordet samtidigt. Vissa har swap-egenskap.

### Stoppkort

Dras från händelsekortleken. Kan användas för att avvärja fientliga bud.

## Lån och ränta

### Grundspelet

70% belåning, 4% ränta. Båda fasta hela spelet. Vid Fas 3-övergång belånas varje fastighet automatiskt till 70% × MV vid övergångstillfället, avrundat till närmaste 50 mkr. Spelaren får lånebeloppet som kontant kassainjektion.

**Lån och räntekostnad är förtryckta på fastighetskortet.** Eftersom belåningsgrad och räntesats är fasta i grundspelet, kan dessa kalkyleras vid produktionstillfället och stå tryckta direkt på varje fastighetskort. Inga separata lånekort, lån-clickers eller räntetabeller behövs.

På fastighetskortet står:

- Anskaffning (förtryckt)
- Bas-DN (förtryckt: anskaffning × yield-baseline)
- Lånebelopp (förtryckt: 70% × MV vid förvärv, avrundat till närmaste 10 mkr, capat så att lån ≤ MV)
- Räntekostnad/kvartal (förtryckt: lånebelopp × 4% / 4, avrundat till närmaste mkr)

Spelaren läser direkt på fastighetskortet. Inga uppslag i räntetabell behövs i grundspelet.

**Lånebeloppet är fast – ingen valmöjlighet vid förvärv.** Designern väljer det vid produktion enligt avrundningsregeln. Konsekvensen: olika fastigheter får olika *faktisk* belåningsgrad. En fastighet med MV 100 får lån 70, en med MV 125 får lån 90, en med MV 150 får lån 110. Vissa fastigheter är därmed naturligt riskigare än andra. Det är feature, inte bug – speglar verkligheten där olika fastighetstyper har olika belåningsprofiler.

**Förvärv av fastighet.** Köparen betalar förvärvspriset (1,0 × MV vid normalt köp, 1,2× vid fientligt bud, 0,7× vid tvångsförsäljning) ur sin kassa och tar över det förtryckta lånet. Net cash flow för köpare = lånebelopp - förvärvspris.

Exempel: Tegeludden MV 125, lån 100.
- Normalt köp (förvärvspris 125): köpare betalar 125 ur kassa, tar lån 100. Net: -25 mkr.
- Fientligt bud (förvärvspris 150): köpare betalar 150 ur kassa, tar lån 100. Net: -50 mkr.
- Tvångsförsäljning (förvärvspris 87,5): köpare betalar 87,5 ur kassa, tar lån 100. Net: +12,5 mkr (cash bonus).

För övergångsfastigheter (Fas 3 → 4) får spelaren lånebeloppet direkt som cash injection (ingen förvärvskostnad eftersom hen redan äger fastigheten).

**Räntedrag varje kvartal.** Spelaren summerar räntekostnaderna från sina fastighetskort. En enkel addition. Inga uppslag behövs.

**Återbetalning vid spelets slut.** Lånebeloppet (också förtryckt) dras från slutkassan. Räntekostnaden under spelets gång plus återbetalningen utgör hela kostnaden för belåningen.

**Margin call – säkerhetscheck-rutinen.** Vid varje yield-rörelse (kvartalsstart efter att omvärldskort dragits) går spelaren igenom sina fastigheter:

1. Slå upp aktuellt MV i MV-tabellen (effektiv DN × aktuell yield, normal-värdet i cellen)
2. Läs lånebeloppet på fastighetskortet
3. Jämför

Om MV < lånebelopp → margin call. **Lägg en RÖD MARKÖR på fastigheten.**

Den röda markören är pedagogiken: synlig över hela bordet, alla ser vem som är i kris, spelaren kan inte glömma. Tills markören är borta är fastigheten i krishantering.

**Resolutionsval vid margin call (grundspel):**

1. *Exponera dold DN.* Om spelaren har dold DN på den krisande fastigheten, kan hen välja att exponera den. Den nya synliga DN höjer effektiv DN och därmed MV. Om nytt MV ≥ lånebelopp, margin call:en löses och röd markör tas bort. Kostnaden är att surprise-effekten försvinner – andra spelare ser nu fastighetens fulla värde.

2. *Tvångsförsäljning.* Auktion utlyses vid 0,7× cellen. Andra spelare kan buda. Om ingen budar går fastigheten till banken för 0,7×. Brist täcks från kassan eller via Moderbolagstillskott. Resterande hemliga kort på fastigheten avslöjas vid tvångsauktion.

I grundspelet finns inga refinansieringsmöjligheter (de tillkommer i expansionen).

**Pedagogisk insikt: yieldsynligheten är spelarens försvar.** Tre omvärldskort ligger uppvända i kön framför marknadskartan. Spelaren ser tre kvartal framåt och kan beräkna när margin call kommer trigga. Att frivilligt sälja innan dess (för normalt MV) är ofta klokare än att invänta tvångsauktionen (för 0,7×). Spelet belönar proaktiv marknadsläsning, inte reaktiv panik.

**Moderbolagstillskott** (oförändrad): nödknapp vid likviditetskris, 100 mkr per block, 5 mkr avgift dras från EK.

### Expansionsmodulen

Tre nya komponenter:

*Räntebana* som parallell spelplan visar marknadsräntan kvartal för kvartal. Räntan rör sig via dedikerade ränta-omvärldskort. **Marknadsräntan gäller endast NYA lån** (vid förvärv eller refinansiering). Befintliga lån är låsta vid sin originalränta – som i verkligheten är räntan oftast bunden vid lånets uppläggning.

*Lånekortskomponenter* utökas modulärt:

- 20 lånekort (lånebelopp 50-1000 mkr i 50-steg)
- 4 belåningsgrads-clips (50/60/70/80%) fästs på lånekortet
- 5 ränta-färgade chips (3/4/5/6/7%) markerar fastighetens räntelås
- Total ~29 unika designs, ~120 fysiska bitar i en låda med dividers

*Refinansieringskort* tillåter spelaren att frivilligt byta ut lånekort:

- Vid favorable yield-rörelse (yield faller, MV stiger): refinansiera upp för att frigöra cash, eller refinansiera till lägre belåningsgrad för trygghet
- Vid margin call: amortera ner till lägre lånebelopp eller refinansiera till lägre belåningsgrad istället för tvångsförsäljning
- *Höja belåningsgrad i pågående spel*: spelaren kan vid valfritt kvartal byta lånekort till högre belåningsgrad (50→70, 70→80) för akut kassainjektion. Räntedraget ökar samtidigt och margin call-risken stiger dramatiskt. Strategiskt verktyg vid likviditetskris men ofta dyrt i längden.

*Yield-händelsekort* (expansion-only): vissa nya händelsekort innehåller yield-rörelser direkt. "Räntehöjning från Riksbanken – kommersiellt yield +1pp i Q3." Det dragna kortet ÄR kvartalets yield-rörelse, inte en separat yield-kort. Skapar mer variation och mindre förutsägbarhet i marknaden.

| Lager | Grundspel | Expansion |
|---|---|---|
| Lån + ränta tracking | Förtryckt på fastighetskortet | Lån-clicker eller lånekort + ränta-chips |
| Belåningsgrad | 70% × MV vid förvärv, fast | Spelaren väljer 50/60/70/80% vid förvärv |
| Räntenivå | 4% fast hela spelet | Marknadsränta (3-7%) sätts vid varje nytt lån |
| Räntelås | Implicit 4% | Per fastighet, märkt med ränta-chip |
| Räntetabell | Inte behövs (förtryckt) | Behövs för uppslag per fastighet |
| Margin call | → tvångsförsäljning | → välj amortera, refinansiera, eller sälj |
| Räntebanan | Saknas | Parallell spelplan, drivs av omvärldskort |

## Slutformeln – tre skeden

Var och en landar runt 20 i ett rimligt utfall, så summan kan jämföras direkt utan vägning.

| Skede | Formel | Typvärde |
|---|---|---|
| 1 Utveckling | Anskaffningsvärde / 100 mkr | 10-25 |
| 2 Byggande | TG (saldo-%) | ~20 |
| 3 Förvaltning | Total DN (mkr) + Kassa / 100 mkr | 15-25 |

**Skede 1** belönar volym och värde i förvärven. Belastar Skede 2 (mer förvärv = mer ABT-användning).

**Skede 2** belönar budgetdisciplin under byggandet. TG enligt befintlig regel bevaras.

**Skede 3** kombinerar löpande DN-flöde och ackumulerad slutkassa. Kassa räknas men inte tungt – kassa/100 ger 1-3 poäng vid normal slutkassa, max ~5 vid aggressiv försäljningsstrategi.

**Straffaktorintegration.** Befintlig straffaktor (Q/H/T-baserad) appliceras som procentmultiplikator på summan: straffaktor × (Skede 1 + 2 + 3) = slutpoäng.

**Exempel:**

- Anna (breddspelare): Anskaffning 1 800, TG 22%, DN 18, kassa 140 → 18 + 22 + 18 + 1,4 = **59,4**
- Björn (prestigespelare): Anskaffning 2 400, TG 14%, DN 12, kassa 280 → 24 + 14 + 12 + 2,8 = **52,8**

Anna vinner trots att Björn har större portfölj. Slutformeln belönar helhet över specialisering.

## Expansionsmoduler

Designprincip: grundspelet är komplett och lärbart på en kväll. Expansioner adderar djup utan att destabilisera kärnan.

| Expansion | Vad den lägger till |
|---|---|
| Energiprojekt | Detaljerad uppgraderingsspelplan: solpaneler, bergvärme, isolering, smarta system. Egna kostnader, krav, händelsekort. Gröna lån. |
| Lån och ränta | Variabla räntor, lånegrader, refinansiering. Räntehändelser i omvärldsleken. |
| Förhandling | Förhandlade försäljningar mellan spelare, alliansbyggande sent i spelet. |
| Marknadsdjup | Differentierad volatilitet per fastighetstyp. Sentiment-spår. |
| Renovering | Detaljerad renoveringsspelplan motsvarande Energiprojekt. |

## Öppna frågor inför nästa session

1. Detaljerad utformning av FC/FS-egenskaper: hur många egenskaper per kort, balansering av starka egenskaper (Spionen, Rivaren) mot svagare.
2. Konkret kortleksdesign per typ (kontor/handel/industri/bostäder): antal kort, effektspann, frekvens.
3. Faktisk MV-tabell utbredd för alla yieldlägen (2-7% i 0,5pp-steg, DN 1-15).
4. Räntekort-detaljer för expansionen (DN-drag per kombination av lånebelopp och räntenivå).
5. Avstämning av hela 70/100-spreaden mot förväntad spellängd.
6. **Slutformelns Skede 3 cap-behov.** Vid testspel landade Skede 3 på 35 (mot typvärde 15-25). Behövs en cap eller normalisering så Skede 3 inte dominerar slutformeln vid stora dolda DN-portföljer.
7. **Förskolans status** – är förskola kommersiellt eller samhällsfastighet med egen yield? Vid testspel användes 5%, men det kan motivera en tredje yield-kategori "Samhälle".
8. **Lån-återbetalning vid spelets slut.** Säljs alla fastigheter automatiskt och pengarna går till lån + slutkassa? Eller behåller spelaren fastigheterna och endast lånet återbetalas (med risk för negativ slutkassa)?
9. **Konkret antal kort att trycka.** DN-kort 1-15 (uppskattat 70-90 kort), modifier-kort för dolt DN i hand (uppskattat 30-50), energiklass-clips, varningskort, etc.

## Lärdomar från testspel (Q1-Q4)

- Restkort tar slut tidigt om man har många fastigheter med varierande DN. 3 per år räcker för ~3 fastigheter, blir tunt vid 4+.
- HR-uppgraderingen (B → A) gav stort värde över hela Fas 4 – energiuppgradering är en stark strategi när man har Energirevisor-personkort.
- Stadsängen som hög-belåningsspel (150 mkr lån på 156 mkr MV) var risk men yielden gick spelarens väg – Q4 yieldsänkning ökade marginalerna dramatiskt.
- Försäljning av småfastighet (Förskola) i Q2 var bra likviditetsgrepp utan stor strategisk förlust.
- Dold DN ackumulerade till stort värde över Q1-Q4 (slutligen 7 mkr verkligt vs 0 synligt). Skapar surprise-effekt vid slutformel.

## Komponentinventering – grundspelet (slutgiltig)

Designen är optimerad för att minimera fysiska komponenter genom att förtryck'a allt som inte ändras under spelet.

| Kategori | Komponent | Antal | Anteckning |
|---|---|---|---|
| **Fastigheter** | Fastighetskort | 36 | Inkluderar förtryckt DN, lånebelopp, räntekostnad |
| | DN-kort 1-15 | ~80 | Ett per fastighet, byts vid DN-förändring |
| | Energiklass-clips A-E | ~40 | Ett per fastighet, byts vid uppgradering/degradering |
| **Personal** | FC-kort | 10 | Arketyper med passiva egenskaper |
| | FS-kort | 10 | Arketyper med passiva egenskaper |
| | Personkort (FC + FS) | ~50 | Engångseffekter, dras vid personalpunkt |
| **Händelser** | Typ-händelsekort | 60 | 15 × 4 typer, inkl. förkjöpsrätt-kort |
| | Omvärldskort | 10 | Påverkar yielden eller alla spelare |
| | Kvartalskort | 10 | Q1, Q2, Q3, Q4-specifika händelser |
| | DD-kort | 30 | Dolda, dras vid Fas 3-4-övergång |
| **Skede 2.2** | Konsekvenskort | 30 | Inkl. energi-konsekvenskort |
| | Garantikort | 30 | Linkade till konsekvenskort |
| **Markörer** | Restkort | 15 | 3 per spelare, återställs vid årsstart |
| | Röda margin call-markörer | 15 | Visuell signal vid kris |
| **Tabeller** | MV-tabell | 1 | Tryckt på spelplan, yields × DN |
| **Tärningar** | D10, D20 | 1 av varje | D10 för förstaval, D20 för uppgraderingar |

**Total: ~390 fysiska kort + markörer.**

Inga lånekort, inga lån-clickers, inga räntetabeller behövs i grundspelet – allt är förtryckt på fastighetskorten.

Expansionerna (lån/ränta, energiprojekt, förhandling, marknadsdjup, renovering) tillkommer med egna kort och komponenter och bygger på grundspelets struktur.
