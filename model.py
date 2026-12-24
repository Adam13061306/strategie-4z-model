"""
Model peněžních toků a simulace Monte Carlo pro rodinu Štístkových (strategie 4Z).

Vše v Kč, roční kroky. Rok 1 = první rok po investování.
Spuštění:  python model.py            (s výdajovým pravidlem, jako v reportu)
           python model.py --bez-pravidla
Výsledky jsou při stejném semeni (SEED) vždy stejné.
"""
import sys
import numpy as np

# ------------------------------------------------------------------ předpoklady
START_CAPITAL = 30_000_000
INFLATION = 0.02                     # cíl ČNB
YEARS = 60                           # test "ideálně navždy"
YEARS_TO_90 = 48                     # Martinovi je 42 let

EXPENSES = 140_000 * 12 - 12_900 * 12        # výdaje bez splátky, rostou s inflací
MORTGAGE_PAYMENT = 12_900 * 12               # pevná splátka, roky 1-4
MORTGAGE_PAYOFF = 2_083_700                  # zůstatek na konci fixace (rok 4 = 2030)
SALARY_EACH = 40_000 * 12                    # čistý příjem 80 tis. měsíčně, bez valorizace
RETIRE_MARTIN, RETIRE_WIFE = 25, 28           # důchod v 67 letech
PENSION_EACH = 20_000 * 12                   # státní důchod v dnešních cenách
CHILD_GIFTS = {12: 2_000_000, 14: 2_000_000} # děti v letech 2038 a 2040

GUARDRAIL = "--bez-pravidla" not in sys.argv # výdajové pravidlo
GUARDRAIL_LEVEL, GUARDRAIL_CUT = 0.75, 0.10  # pod 75 % reálné hodnoty -10 % výdajů

BOATS = {   # cena lodi, roční provoz, počet let provozu
    "bez lodi":                  (0,         0,       0),
    "charter 200 tis./rok":      (0,         200_000, 28),
    "ojetá loď 4 mil.":          (4_000_000, 200_000, 28),
    "loď dle přání 8 mil.":      (8_000_000, 400_000, 28),
}

# Dlouhodobé tržní předpoklady (nominálně, pro investora v Kč), ukotvené
# na J.P. Morgan Long-Term Capital Market Assumptions 2027 a výnosech SD ČR.
ASSETS = ["hotovost", "SD ČR", "glob. dluhopisy", "akcie", "zlato"]
MU = np.array([0.035, 0.048, 0.040, 0.070, 0.040])
COSTS = 0.005  # náklady ETF a rozpočet na opční pojistku p. a. (simulace počítá po nákladech)
VOL = np.array([0.005, 0.055, 0.045, 0.165, 0.150])
CORR = np.array([[1.0, 0.2, 0.2, 0.0, 0.0],
                 [0.2, 1.0, 0.7, 0.0, 0.1],
                 [0.2, 0.7, 1.0, 0.0, 0.1],
                 [0.0, 0.0, 0.0, 1.0, 0.1],
                 [0.0, 0.1, 0.1, 0.1, 1.0]])

PORTFOLIOS = {   # hotovost, SD ČR, globální dluhopisy, akcie, zlato
    "Konzervativní 30 % akcií": [0.10, 0.35, 0.20, 0.30, 0.05],
    "Vyvážené 45 % akcií":      [0.08, 0.27, 0.15, 0.45, 0.05],
    "Varianta 29 % SD ČR":      [0.06, 0.29, 0.10, 0.50, 0.05],
    "ZVOLENÉ PORTFOLIO":        [0.06, 0.18, 0.21, 0.50, 0.05],
    "Růstové 55 % akcií":       [0.07, 0.23, 0.10, 0.55, 0.05],
    "Růstové 70 % akcií":       [0.05, 0.15, 0.05, 0.70, 0.05],
}
N_SIMS, SEED = 10_000, 7


# --------------------------------------------------------------- peněžní toky
def withdrawals(boat):
    """Kolik musí portfolio každý rok vyplatit (nominálně, kladné = výběr)."""
    price, run, run_years = boat
    out = np.zeros(YEARS + 1)
    out[0] = price
    for t in range(1, YEARS + 1):
        infl = (1 + INFLATION) ** t
        spend = EXPENSES * infl + CHILD_GIFTS.get(t, 0)
        spend += MORTGAGE_PAYMENT if t <= 4 else 0
        spend += MORTGAGE_PAYOFF if t == 4 else 0
        spend += run * infl if t <= run_years else 0
        income = (SALARY_EACH if t <= RETIRE_MARTIN else PENSION_EACH * infl) \
               + (SALARY_EACH if t <= RETIRE_WIFE else PENSION_EACH * infl)
        out[t] = spend - income
    return out


def required_return(flows, years=YEARS, keep_real=0.0):
    """Nejnižší stálý roční výnos, při kterém peníze vydrží (metoda půlení)."""
    def end_real(r):
        w = START_CAPITAL - flows[0]
        for t in range(1, years + 1):
            w = w * (1 + r) - flows[t]
            if w < 0:
                return -1e12
        return w / (1 + INFLATION) ** years
    lo, hi = 0.0, 0.2
    for _ in range(80):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if end_real(mid) < keep_real else (lo, mid)
    return hi


# ------------------------------------------------------------ Monte Carlo
def simulate(weights, flows, rng):
    """10 000 náhodných průběhů trhů, roční rebalancování, výsledky v dnešních Kč."""
    w = np.array(weights)
    cov = np.outer(VOL, VOL) * CORR
    mu_log = np.log1p(MU - COSTS) - 0.5 * np.diag(cov)          # lognormální výnosy
    z = rng.standard_normal((N_SIMS, YEARS, len(ASSETS)))
    port_r = np.expm1(mu_log + z @ np.linalg.cholesky(cov).T) @ w
    wealth = np.full(N_SIMS, START_CAPITAL - flows[0], dtype=float)
    path = np.zeros((N_SIMS, YEARS + 1)); path[:, 0] = wealth
    alive = np.ones(N_SIMS, bool)
    for t in range(1, YEARS + 1):
        infl = (1 + INFLATION) ** t
        out = np.full(N_SIMS, flows[t])
        if GUARDRAIL:                                       # výdajové pravidlo
            low = wealth / (1 + INFLATION) ** (t - 1) < GUARDRAIL_LEVEL * START_CAPITAL
            out = np.where(low, out - GUARDRAIL_CUT * EXPENSES * infl, out)
        wealth = wealth * (1 + port_r[:, t - 1]) - out
        alive &= wealth > 0
        wealth = np.where(alive, wealth, 0.0)
        path[:, t] = wealth
    return path / (1 + INFLATION) ** np.arange(YEARS + 1), alive


def main():
    rng = np.random.default_rng(SEED)
    cov = np.outer(VOL, VOL) * CORR
    base = withdrawals(BOATS["bez lodi"])

    print("POŽADOVANÁ NÁVRATNOST (stálý nominální výnos p. a.)")
    print(f"  peníze vydrží do Martinových 90 let   {required_return(base, YEARS_TO_90):6.2%}")
    print(f"  peníze vydrží 60 let                 {required_return(base):6.2%}")
    print(f"  majetek si zachová reálnou hodnotu   {required_return(base, keep_real=START_CAPITAL):6.2%}")
    for name, boat in list(BOATS.items())[1:]:
        print(f"  + {name:34s} {required_return(withdrawals(boat)):6.2%}")

    print("\nOČEKÁVANÝ VÝNOS A KOLÍSAVOST")
    for name, w in PORTFOLIOS.items():
        w = np.array(w)
        print(f"  {name:26s} {w @ MU:6.2%}   po nákladech {w @ MU - COSTS:6.2%}   kolísavost {np.sqrt(w @ cov @ w):6.2%}")

    print(f"\nMONTE CARLO, {N_SIMS:,} scénářů, výdajové pravidlo: {'ano' if GUARDRAIL else 'ne'}"
          .replace(",", " "))
    for bname, boat in BOATS.items():
        flows = withdrawals(boat)
        print(f"\n  {bname.upper()}")
        print(f"  {'portfolio':26s} {'do 90 let':>9s} {'60 let':>7s} {'15 let medián':>14s}"
              f" {'15 let 5 %':>11s} {'60 let medián':>14s}   (mil. Kč, dnešní ceny)")
        for pname, w in PORTFOLIOS.items():
            real, alive = simulate(w, flows, rng)
            print(f"  {pname:26s} {(real[:, YEARS_TO_90] > 0).mean():9.1%} {alive.mean():7.1%}"
                  f" {np.median(real[:, 15]) / 1e6:14.1f} {np.percentile(real[:, 15], 5) / 1e6:11.1f}"
                  f" {np.median(real[:, -1]) / 1e6:14.1f}")

    shock = np.array([0.035, 0.03, 0.02, -0.30, -0.10])   # akcie -30 %, zlato -10 %
    loss = np.array(PORTFOLIOS["ZVOLENÉ PORTFOLIO"]) @ shock
    print(f"\nZÁTĚŽOVÝ TEST: akcie -30 % v prvním roce -> zvolené portfolio {loss:.1%}")


if __name__ == "__main__":
    main()
