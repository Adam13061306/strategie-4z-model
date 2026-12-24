# Strategie 4Z: model peněžních toků a simulace Monte Carlo

Model k investiční strategii **„Svoboda čekat"** pro fiktivní rodinu Štístkových
(počáteční kapitál 30 000 000 Kč), zpracované pro soutěž v portfoliovém managementu.

## Co model dělá
1. **Peněžní toky.** Rok po roku na 60 let spočítá, kolik musí portfolio rodině vyplatit.
   Zahrnuje výdaje, příjmy, splacení hypotéky v roce 2030, peníze pro děti (2038 a 2040),
   státní důchod a varianty s lodí.
2. **Požadovaná návratnost.** Metodou půlení intervalu najde nejnižší stálý roční výnos,
   při kterém peníze vydrží (do 90 let, 60 let, se zachováním reálné hodnoty, s lodí).
3. **Simulace Monte Carlo.** 10 000 náhodných průběhů trhů pro pět tříd aktiv
   s korelacemi (lognormální výnosy, Choleského rozklad, roční rebalancování).
   Volitelně s výdajovým pravidlem: klesne-li portfolio pod 75 % výchozí reálné hodnoty,
   rodina sníží výdaje o 10 %.
4. **Zátěžový test.** Pokles akcií o 30 % v prvním roce.

## Hlavní předpoklady
| Předpoklad | Hodnota |
|---|---|
| Inflace | 2 % (cíl ČNB) |
| Výdaje rodiny | 140 000 Kč měsíčně, rostou s inflací |
| Čistý příjem | 80 000 Kč měsíčně, bez valorizace, do 67 let |
| Státní důchod | 20 000 Kč měsíčně na osobu v dnešních cenách |
| Hypotéka | zůstatek 2 083 700 Kč splacen v roce 2030 |
| Děti | 2 000 000 Kč každé, v letech 2038 a 2040 |
| Očekávané výnosy | ukotveny na J.P. Morgan Long-Term Capital Market Assumptions 2027 a výnosech SD ČR |

## Hlavní výsledky (zvolené portfolio, výdajové pravidlo)
| Ukazatel | Výsledek |
|---|---:|
| Požadovaná návratnost, peníze vydrží 60 let | 4,76 % p. a. |
| Očekávaný výnos portfolia (před náklady) | 5,61 % p. a. |
| Očekávaný výnos portfolia po nákladech (simulace počítá s ním) | 5,11 % p. a. |
| Pravděpodobnost, že peníze vydrží do Martinových 90 let | 71,6 % |
| Medián majetku za 15 let (dnešní ceny) | 25,1 mil. Kč |
| Zátěžový test, akcie −30 % | −14,3 % |

Úplný výstup je v souboru [`vysledky.txt`](vysledky.txt).

## Spuštění
```
pip install numpy
python model.py                 # s výdajovým pravidlem (jako v reportu)
python model.py --bez-pravidla  # bez výdajového pravidla
```
Výsledky jsou díky pevnému semeni náhodného generátoru vždy stejné.

*Model slouží jako podklad soutěžní práce. Nejde o investiční doporučení.*

## Výběr akcií

Bodovací systém a jeho výsledky pro všechny posuzované akcie jsou v souboru [hodnoceni-akcii.md](hodnoceni-akcii.md).
