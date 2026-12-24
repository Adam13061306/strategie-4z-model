# Bodovací systém pro výběr akcií

Každá akcie, která připadala v úvahu, prošla stejným bodovacím systémem. Údaje byly
dohledány 9. 11. 2026 z veřejných zdrojů (Yahoo Finance, Stock Analysis, MarketBeat,
Morningstar, Investing.com, MarketScreener a další). Kde se zdroje lišily, platilo méně
příznivé číslo. Chybějící údaj = 0 bodů.

## Kritéria (každé −1, 0 nebo +1)

| Kritérium | +1 | 0 | −1 |
|---|---|---|---|
| A. Cena vůči vlastní historii (forward P/E ÷ průměrné P/E za 5 let) | < 0,85 | 0,85–1,0 | > 1,0 |
| B. Cena vůči růstu (PEG = forward P/E ÷ očekávaný růst EPS v %) | < 1,5 | 1,5–2,2 | > 2,2 |
| C. Vstupní bod (odstup od 52týdenního maxima) | ≥ 15 % pod | 5–15 % pod | < 5 % pod |
| D. Potenciál k průměrné cílové ceně analytiků | > 20 % | 5–20 % | < 5 % |
| E. Kvalita (ROIC > 15 %, čistý dluh / EBITDA < 2, FCF marže > 15 %) | splněno vše | 2 ze 3 | ≤ 1 |
| F. Riziko události v příštích 4 týdnech | žádné | známé, zvládnutelné | ohrožuje tezi |

**Pravidlo překryvu.** Pokud akcie už tvoří ≥ 2 % jádrového globálního ETF, samostatná
pozice zdvojuje sázku, a potřebuje proto o bod navíc.

**Verdikt.** ≥ +3 koupit ihned · +1 až +2 koupit při poklesu · ≤ 0 zamítnout.

Před akciemi stojí vstupní podmínka, kterou body nenahradí: **příkop**, tedy trvalá
konkurenční výhoda.

## Výsledky (9. 11. 2026)

| Akcie | A | B | C | D | Překryv | Součet | Verdikt |
|---|---|---|---|---|---|---:|---|
| **TSMC** | 16 vs. ~18 = 0,89 → 0 | 16 ÷ 27 % = 0,6 → +1 | −23 % → +1 | +56 % → +1 | — | **+3** | koupit ihned |
| **Schneider Electric** | průměr n/a → 0 | 22 ÷ 16,9 % = 1,3 → +1 | −27 % → +1 | +44 % → +1 | — | **+3** | koupit ihned |
| **ASML** | průměr n/a → 0 | n/a → 0 | −26 % → +1 | +63 % → +1 | — | **+2** | koupit při poklesu |
| **Alphabet** | průměr n/a → 0 | n/a → 0 | −30 % → +1 | +40 % → +1 | −1 | **+1** | koupit při poklesu |
| Amazon | n/a → 0 | n/a → 0 | −10 % → 0 | +26 % → +1 | −1 | 0 | zamítnuto |
| Microsoft | 0,85 → 0 | 1,85 → 0 | −5 % → 0 | +14 % → 0 | −1 | −1 | zamítnuto |
| Visa | n/a → 0 | 2,0 → 0 | −4 % → −1 | +4 % → −1 | — | −2 | zamítnuto |
| Berkshire Hathaway | n/a → 0 | n/a → 0 | −2 % → −1 | pod cenou → −1 | — | −2 | zamítnuto |
| Roche | n/a → 0 | 1,9 → 0 | −2,5 % → −1 | pod cenou → −1 | — | −2 | zamítnuto |

Kritéria E a F nebyla v tomto kole hodnocena jednotlivě a mají u všech akcií 0 bodů.
Kvalitu nahradila vstupní podmínka příkopu.

**Výjimka.** ASML a Alphabet systém doporučil koupit až při dalším poklesu. Časové okno
soutěže na čekání neposkytlo prostor a obě akcie již byly 26 a 30 % pod ročním maximem,
proto byly koupeny ihned. Report tuto výjimku rozebírá v sebereflexi.
