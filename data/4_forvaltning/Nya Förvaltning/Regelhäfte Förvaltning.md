# Regelhäfte – ÅKEPOL Fas 4: Förvaltning

## Översikt

Du har avslutat byggandet. Dina färdigställda fastigheter ska nu förvaltas, hyras ut, möjligtvis uppgraderas, och kanske säljas vidare. Spelet pågår i fyra kvartal (Q1–Q4) av ett år. Vid årets slut räknas vinnaren ut.

Under förvaltningsfasen ska du:

- Samla in kvartalsintäkter från dina fastigheter
- Hantera oförutsedda händelser (hyresgäster försvinner, marknaden vänder, miljöproblem upptäcks)
- Köpa nya fastigheter på marknaden
- Sälja fastigheter strategiskt
- Förbättra dina fastigheter genom energiuppgraderingar
- Möjligen avvärja en margin call-kris

Det finns ingen "rätt" strategi. Vissa spelare bygger en stor portfölj med många fastigheter. Andra polishar några premium-fastigheter till maximalt värde. Båda kan vinna.

## Spelets centrala koncept

**DN (driftnetto)** är det årliga nettot från en fastighet, uttryckt i miljoner kronor. En fastighet med DN 5 ger 5 mkr/år.

**MV (marknadsvärde)** är vad fastigheten är värd just nu. MV beräknas som DN dividerat med yielden för fastighetstypen. Du slår alltid upp MV i den stora MV-tabellen på spelplanen.

**Yield** är räntemarknadens "hyresavkastningsförväntning". Den rör sig under spelet. Lägre yield = högre MV (samma DN är mer värd). Högre yield = lägre MV.

**Lån** är vad banken lånat ut för att finansiera dina fastigheter. Lånet är fast hela spelet (70% av MV vid förvärv). Räntan är också fast (4%). Bägge står förtryckta på fastighetskortet.

**Kvartalscash** är den kontanta intäkten du får varje kvartal. Beräknas som total DN dividerat med 4 (årligt → kvartalsvis).

## Vad du behöver vid bordet

- 1 spelplan med MV-tabell, marknadskartan, kvartalsräknare, "fastigheter ut på marknaden"-yta
- Dina fastighetskort (förvärvade i Fas 1-3)
- DN-kort med värden 1-15 (de finns i en gemensam pott)
- Energiklass-clips A-E (i en gemensam pott)
- Ett FC-kort + ett FS-kort som du valt
- 2 FC-personkort + 2 FS-personkort i hand
- 3 restkort i hand
- Tärningar D10 och D20

Gemensamma resurser på bordet:

- Händelsekortlekar – en per typ (kontor, handel, industri, bostäder)
- Omvärldskortleken
- Kvartalskortleken (med kort för Q1, Q2, Q3, Q4)
- DD-kortleken
- Konsekvenskortleken (från Skede 2.2)
- Garantikortleken (från Skede 2.2)
- Stoppkort (i händelsekortlekarna)
- Röda margin call-markörer

## Övergången från Fas 3 till Fas 4

För varje av dina färdigställda fastigheter, gör i ordning:

### 1. Sätt energiklass

Baserat på H-poängen (Hållbarhet) som fastigheten fick i Fas 1-3:

| H-poäng | Energiklass |
|---|---|
| 9-10 | A |
| 6-8 | B |
| 4-5 | C |
| 2-3 | D |
| 0-1 | E |

Placera rätt energiklass-clip på fastigheten.

### 2. Bestäm effektiv DN

Bas-DN står förtryckt på fastighetskortet. Effektiv DN = bas-DN + energi-modifier:

- Klass A: +2 DN
- Klass B: +1 DN
- Klass C: 0
- Klass D: -1 DN
- Klass E: -2 DN

Ta DN-kort med rätt värde ur potten och placera under fastigheten.

**Exempel:** Hyresrätt med bas-DN 4 och energiklass C → effektiv DN 4. Placera DN-kort "4". Om det istället var klass A → effektiv DN 6.

### 3. Lånebelopp

Lånebeloppet är förtryckt på fastighetskortet (70% × MV vid förvärv, avrundat till närmaste 10 mkr, capat så lån ≤ MV). Spelaren har inget val – det är vad det är.

Räntekostnaden är också tryckt på kortet (lånebelopp × 4% / 4, avrundat till närmaste mkr) och dras varje kvartal.

Olika fastigheter får olika faktisk belåningsgrad. En fastighet med MV 100 kan ha lån 70 (70%), en annan med MV 125 kan ha lån 90 (72%). Vissa fastigheter är naturligt riskigare (hög belåning, känsliga för yieldhöjningar) och andra säkra (låg belåning, stora marginaler).

### 4. Övergångsekonomi (kreditiv-återbetalning)

Vid Fas 4-start måste byggnadskreditivet från Fas 1-3 lösas. Räkna ut din slutkassa enligt:

1. **TB (täckningsbidrag)** = byggnadskreditiv - utvecklingskostnad - faktisk byggkostnad
2. **BRF säljs** (om sådan finns) = MV + 10 mkr extra vinst
3. **Nya lån tas** på övriga fastigheter (summan av lånebeloppen från fastighetskorten)
4. **Återbetala kreditivet** i sin helhet

**Slutkassa = TB + BRF-intäkt + summa nya lån - byggnadskreditiv**

Exempel: Kreditiv 335. Utveckling 25. Bygge 275. TB = 35.
BRF MV 100 → intäkt 110.
Övriga lån: 70 + 70 + 110 = 250.
Slutkassa: 35 + 110 + 250 - 335 = **60 mkr**.

Om kassan inte räcker att lösa kreditivet → sälj fastigheter direkt vid Fas 4-start (förlust för dig).

### 5. Konsekvens- och garantikort

Drag konsekvenskort från Skede 2.2-leken plus tillhörande garantikort. De är länkade och måste placeras tillsammans på samma fastighet. Du väljer vilken fastighet (BRF-fastigheter är immuna).

Effekten kan vara DN-drag, MV-justering eller energi-degradering – står på korten.

### 6. DD-kort

Drag ett DD-kort per fastighet. Behåll dolt – läs själv. Innehållet kan vara positivt (ankarhyresgäst som ger +1 DN dolt) eller negativt (legal tvist som drar -1 DN dolt). Avslöjas vid försäljning eller tvångsauktion.

### 7. Personal

Välj en FC-arketyp och en FS-arketyp ur de tillgängliga (ditt val är permanent för hela spelet).

Drag 2 FC-personkort och 2 FS-personkort. Personkort är engångsanvändning – när du spelar ett, släng det.

### 8. Restkort

Restkort är ett bokföringssystem för avrundning av kvartalsintäkten. Du börjar med 0 restkort och tar emot dem under spelets gång.

**Hur de funkar:** När din total DN delas med 4 uppstår ofta en residual (0,25, 0,50 eller 0,75 mkr som "stryks bort" vid avrundning nedåt). Du tar emot 1 restkort per 0,25 mkr i residual:

- Residual 0,25 mkr → 1 restkort
- Residual 0,50 mkr → 2 restkort
- Residual 0,75 mkr → 3 restkort

**När du har 4 restkort, konverteras de automatiskt till 1 mkr extra cash** (de representerar 4 × 0,25 = 1 mkr ackumulerat). Du har därför aldrig fler än 3 restkort i hand efter en intäktsfas – den fjärde triggar konvertering.

Restkort persisterar mellan kvartal och år. De är inte ett spel-strategiskt val utan ren bokföring.

### 9. BRF-fastigheter (sammanfattning)

Bostadsrätter är redan sålda till bostadsrättsföreningen. Vinsten (MV - anskaffning) är redan i din kassa. BRF-fastigheter förvaltas inte under Fas 4 – de är immuna mot konsekvenskort, händelsekort och allt annat. De räknas inte i din DN-portfölj.

## Yield-marknaden

På spelplanen finns två yield-spår: ett för bostäder (startyield 4%) och ett för kommersiellt (startyield 5%).

I kön framför marknadskartan ligger TRE omvärldskort uppvända – Q2, Q3, Q4. Spelarna ser tre kvartal framåt vad som komma skall.

Yield rör sig i 0,5-procentsteg via omvärldskorten. Bostäders yield kan röra sig mellan 2% och 6% (max ±2pp från startvärdet 4%). Kommersiellts yield mellan 3% och 7% (max ±2pp från startvärdet 5%). I leken finns enstaka 1pp-kort som ger större drag.

## Spelets flöde – kvartal för kvartal

Varje kvartal följer denna ordning. Aktiv spelare turas om enligt spelplanen.

### 1. Yield låses

Vänd det kvartal-aktuella omvärldskortet i kön. Justera yield-pekaren på marknadskartan enligt kortets text. Det här är kvartalets yield-rörelse.

### 2. Säkerhetscheck

För varje av dina fastigheter:

a) Slå upp aktuellt MV i MV-tabellen (effektiv DN × aktuell yield, normal-värdet)
b) Jämför med lånebeloppet på fastighetskortet
c) Om MV < lån → avslöja dold DN på fastigheten. Effektiv DN ökar och MV räknas om.
d) Om MV fortfarande < lån: tvångsförsäljning. Auktion vid 0,7× MV. Andra spelare kan buda. Brist täcks från kassan eller via Moderbolagstillskott.

### 3. Marknad

Nya fastigheter dras till marknadens "FASTIGHETER"-yta:

| Kvartal | Antal nya fastigheter |
|---|---|
| Q1 | 3 |
| Q2 | 2 |
| Q3 | 1 |
| Q4 | 0 |

Anmäl intresse om du vill köpa. Förstaval avgörs i ordning:

1. **Förkjöpsrätt-kort.** Spela ett matchande typ-bundet förkjöpsrätt-kort (kontorskort på kontorsfastighet, etc.). Är du ensam som spelar ett, vinner du direkt.
2. **Tärningskast vid flera kort.** Om flera spelare spelar matchande kort, går ni till tärningskast. Korten förbrukas oavsett.
3. **Tärningskast vid inga kort.** Alla intresserade spelare tärningskastar.

Tärningskast: D10 + (antal egda fastigheter, max +5) + FC förhandlingsvärde. Högsta vinner.

Förvärvskostnad = MV - lån. Lån täcker 70% av MV.


### 4. Omvärld

Drag ett omvärldskort. Effekten är direkt – ingen uppskjuten påverkan. Vanliga effekter:

- Yield-rörelse på en av marknaderna
- Bordövergripande DN-justering på en typ
- Ny händelse i någon spelares portfölj
- Swap-effekt (byt ett kort i yield-kön)


### 5. Ekonomi (intäktsfas)

Ekonomifasen sker INNAN du drar nya händelsekort. Det betyder att dolda DN-effekter från händelsekort dragna i Steg 6 räknas FRÅN nästa kvartals intäktsfas, inte från denna.

a) **Summera total effektiv DN** över alla dina fastigheter (synligt + dolt sedan tidigare kvartal). Räkna i ditt huvud, andra spelare ser bara synligt DN.

b) **Dela med 4** (avrunda nedåt). Detta är din kvartalscash i mkr.

c) **Hantera residual med restkort.** Om summan inte är jämnt delbar med 4, uppstår en residual i 0,25-mkr-steg. Ta restkort: 1 per 0,25 mkr residual. Om du nu har 4+ restkort, autokonvertera 4 av dem till 1 mkr extra cash.

d) **Summera räntekostnader** från dina fastighetskort. Enkel addition.

e) **Cash flow** = (b + eventuell konvertering) - d.

**Exempel:** Du har fastigheter med total effektiv DN 19 mkr/år. 19/4 = 4,75 → 4 mkr cash. Residual 0,75 mkr → ta 3 restkort.

- Hade du 0 restkort innan: nu 3 i hand. Cash detta kvartal = 4 mkr.
- Hade du 1 restkort innan: nu 4 → autokonvertera till 1 mkr cash. Cash detta kvartal = 4 + 1 = 5 mkr. Restkort efter: 0.
- Hade du 2 restkort innan: nu 5 → autokonvertera 4 → 1 mkr cash + 1 restkort kvar. Cash detta kvartal = 5 mkr.

Räntekostnad 4 mkr i alla scenarion. Netto kvartal: 0 mkr (om inget konverterades) eller +1 mkr (om 4 restkort konverterades).


### 6. Fastigheter (händelsekort)

Drag ett händelsekort per av dina fastigheter, från typ-leken som matchar fastigheten. Effekten är antingen:

- **Direkt och synlig.** Uppdatera DN-kortet på fastigheten omedelbart.
- **Direkt men dolt.** Behåll kortet i hand. Det räknas i din verkliga DN-summering men syns inte för andra.
- **Engångseffekt.** T.ex. en kapitalkostnad som dras nu.

Om kortet skapar en **uppskjuten effekt** står det "drag ett FC- eller FS-personkort" – det extra personkortet kan användas senare som du själv väljer. Inga "i två omgångar"-effekter förekommer.

### 7. Kvartalskort

Drag det kvartalskort som matchar aktuellt kvartal. Ofta en bordövergripande händelse, en bonus-möjlighet, eller ett tilldelningstillfälle (drag ett personkort, etc.).

### 8. Energiuppgradering

Du kan investera i energiuppgraderingar på dina fastigheter:

| Kvartal | Max antal fastigheter |
|---|---|
| Q1 | 3 |
| Q2 | 2 |
| Q3 | 1 |
| Q4 | 0 |

Per uppgradering:

- **Kostnad:** 5 mkr per steg
- **Tärningskast:** D20 ≥ 10 för success
- **Effekt vid success:** +1 energiklass (byt clip) + 1 effektiv DN (byt DN-kort)
- **Effekt vid fail:** Kostnaden är ändå spenderad. Ingen uppgradering.

Du kan göra flera steg på samma fastighet samma kvartal (om du har råd). Energiklass kan inte gå förbi A.

FC- eller FS-egenskaper kan ge "+X på energiuppgraderingsslag" som modifier till tärningskastet. Personkort som "Energirevisor" kan ge auto-success för en specifik uppgradering.



### 9. Säljval (frivillig försäljning)

Du kan sälja en av dina fastigheter till banken för normal MV (1,0× cellen). Lånet återbetalas av proceeds, resten går till din kassa.

**Exempel:** Du säljer en fastighet med MV 60 och lån 50 mkr. Banken betalar 60. Lån 50 dras automatiskt. Du får 10 mkr i kassan. Fastigheten försvinner ur din portfölj.

### 10. Fientligt bud (på andras fastigheter)

Du kan lägga ett fientligt bud på en motståndares fastighet för 1,2× MV. Säljaren MÅSTE sälja om hen inte har ett stoppkort i hand.

Hemliga kort på fastigheten flyttar med vid försäljning – köparen får dem dolda.

**Exempel:** Du budar på en motståndares HR. MV är 100 mkr. Bud: 100 × 1,2 = 120 mkr. Motspelaren har inget stoppkort. Hen tvingas sälja. Du betalar 120 från din kassa, hen får 120 minskat med fastighetens lån. Du tar över fastigheten och dess lån.

## Slutet av spelet (efter Q4)

Året är slut. Dags för slutskedet:

1. **Avslöja alla dolda kort.** DD-kort, dolda händelsekort – allt blir publikt.
2. **Återbetala lån.** Alla lån dras från slutkassan. Om kassan inte räcker, säljs fastigheter automatiskt till bankvärde tills lån är täckta.
3. **Beräkna slutformeln:**

| Skede | Formel | Typvärde |
|---|---|---|
| 1 Utveckling | Anskaffningsvärde / 100 mkr | 10-25 |
| 2 Byggande | TG från Fas 2-3 (saldo-%) | ~20 |
| 3 Förvaltning | Total verklig DN + slutkassa / 100 | 15-25 |

Summa multiplicerat med straffaktor (Q/H/T-baserad) = slutpoäng.

Högsta poäng vinner.

