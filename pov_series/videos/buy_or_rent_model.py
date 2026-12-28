"""Numbers behind buy_or_rent_after_60.py. Run: python3 pov_series/videos/buy_or_rent_model.py
Both people start with the same cash and spend the same total each year; whoever's housing is cheaper invests the difference.
Not modelled: tax on investment gains, HOA fees, moving costs, uneven market years."""
def run(years, price=400000, rent=2000, invest=.05, home=.03, rentup=.03, own=.025, costup=.03, buy=.02, sell=.08, loan=0, rate=.07):
    m = rate / 12; pay = loan * m / (1 - (1 + m) ** -360) * 12 if loan else 0
    side = loan - price * buy; port = price; h = price; r = rent * 12; o = price * own; bal = loan
    for _ in range(years):
        budget = max(r, o + pay)
        side = side * (1 + invest) + budget - o - pay; port = port * (1 + invest) + budget - r
        for _ in range(12): bal -= pay / 12 - bal * m
        r *= 1 + rentup; o *= 1 + costup; h *= 1 + home
    return round(h * (1 - sell) + side - bal), round(port)   # buyer, renter
def crossover(**k): return next((n for n in range(1, 41) if (lambda a: a[0] > a[1])(run(n, **k))), None)
if __name__ == "__main__":
    for name, k in {"base": {}, "rent 1400": dict(rent=1400), "rent 1500": dict(rent=1500), "rent 1600": dict(rent=1600), "rent 2500": dict(rent=2500), "invest 4%": dict(invest=.04), "invest 6%": dict(invest=.06), "invest 7%": dict(invest=.07),
                    "home 2%": dict(home=.02), "own 3.5%": dict(own=.035), "loan 200k": dict(loan=200000), "loan 300k": dict(loan=300000)}.items():
        print(f"{name:10} crossover {crossover(**k)}", *[f"y{n}: {a:,} v {b:,} ({a-b:+,})" for n in (1, 3, 5, 10, 20) for a, b in [run(n, **k)]], sep=" | ")
    print("rent in year 20:", round(2000 * 1.03 ** 19), " total rent:", round(sum(24000 * 1.03 ** i for i in range(20))), " total owning:", round(sum(10000 * 1.03 ** i for i in range(20))))
