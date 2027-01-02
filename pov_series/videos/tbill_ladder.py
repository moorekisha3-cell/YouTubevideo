"""How To Invest In T-Bills And Get Paid Every Month (US, general education)
Rates: auctions of Dec 28, 2026 (13-week: 4.365% discount, 4.475% investment rate).
$10,000 13-week bill: price 10,000 x (1 - .04365 x 91/360) = $9,889.66 -> $110.34 at maturity.
Three bills a month apart = 12 maturities a year = $1,324 on about $29,670. $1,000 a month needs about $272,000.
After 22% federal tax: 4.475% x .78 = 3.49%, against 3.7% inflation (CPI, 12 months to Nov 2026)."""
from engine.core import E, Shot as S, Level
VOICE, SPEED = "am_michael", 1.08
META = dict(slug="tbill_ladder", hud="", music="lofi", chapter="STEP")

BARB = dict(shirt="#3f7fd6", pants="#3a3a46", hair="bun", hairc="#c9c9d3", glasses=True)
DEREK = dict(shirt="#f4b73f", pants="#6b4632", hair="messy", hairc="#c98f3f", beard=True, phase=2)
SAM = dict(shirt="#2d4f8a", pants="#c8402f", fit="suit", hair="side", hairc="#e8e8ee", beard=True, phase=.7)
def P(d, x, y=1000, s=1.35, **k): return E("person", x, y, s, **{**d, **k})
def St(n, title, bg): return Level(n, title, spoken=f"Step {('one','two','three','four','five','six','seven','eight')[n-1]}. {title}.", bg=bg)
def L(y, at, text, x=1300, size=62, **k): return E("label", x, y, 1.3, at=at, text=text, size=size, **k)
HOME = ("room", dict(wall="#f3d9b1", floor="#b98a57", win=True)); OFF = ("office", {}); YARD = ("outdoor", dict(homes=True))
def flat(c, **k): return ("flat", dict(c=c, **(k or dict(dots=True))))
NAVY, MINT, SKY, CREAM = flat("#2a3466"), flat("#8fd3c4"), flat("#6c9bd2"), flat("#f7e3b8")

SHOTS = [
 S(HOME, "This is Barb. Every month, the United States government sends Barb money. She doesn't work there. She's never even been to Washington.",
   [P(BARB, 560, face="happy", pose="hold"), E("coffee", 820, 800, .8), E("money", 1340, 420, 1.7, at="sends Barb", text="+$110", sfx="cash"), L(640, "She doesn't", "not an employee")]),
 S(HOME, "Her cousin Derek, is also after a monthly profit. Derek is on his third app. Derek is down four hundred dollars.",
   [P(DEREK, 560, face="grin", pose="phone", holding=("smallphone", 1.3, {}), acts=[("down four", "stand", "cry")]), E("chart", 1300, 520, 1.5, up=False, at="third app"), E("money", 1300, 950, 1.1, at="four hundred", text="-$400", up=False, sfx="sad")]),
 S(flat("#2e9e5b", rays=True), "Barb uses T bills. Here's how they work, how to get one to pay you every month, and the part nobody mentions. How much money it really takes.",
   [P(BARB, 960, 1060, 1.08, face="smile", acts=[("how to get", "cheer", "grin")]), E("big", 960, 150, at=.1, text="HOW TO INVEST IN", size=110, sfx="whoosh"), E("big", 960, 330, at="T bills", text="T-BILLS", size=220, fill="#ffd23f", anim="slam", sfx="thud"), E("big", 400, 620, at="every month", text="EVERY\nMONTH", size=110, fill="#7fe08f"), E("big", 1520, 620, at="How much money", text="HOW\nMUCH?", size=110, fill="#ff7a70")], pad=.9),

 St(1, "Know What It Is", "#2d6fb8"),
 S(OFF, "A T bill, is a short loan. Except this time, you're the bank. And the person asking for money, is Uncle Sam.",
   [P(BARB, 420, face="smile", pose="cross"), P(SAM, 1400, at="And the person", face="worried", pose="hold"), E("bubble", 1060, 300, 1.3, at="Uncle Sam", text="Just until\nThursday.", tail=1, sfx="ding")], pad=.5),
 S(MINT, "You lend for as little as four weeks, or as long as a year. At the end, you get your money back, plus a little extra. That extra, is your profit.",
   [E("calendar", 480, 520, 1.9, text="4", top="WEEKS", out="or as long"), E("calendar", 480, 520, 1.9, at="or as long", anim="none", text="52", top="WEEKS"), E("arrow", 860, 520, 1.3), E("cash", 1360, 700, 2.0, n=6), E("coin", 1360, 300, 1.8, at="little extra", sfx="cash"), E("label", 1360, 850, 1.3, at="your profit", text="+ a little extra", size=66)]),
 S(MINT, "It's backed by the US government, so it's considered one of the safest places to put cash. Which is also why, it will never make you rich.",
   [E("safe", 520, 900, 1.5), P(BARB, 1300, face="smile", acts=[("never make", "shrug", "flat")]), E("bubble", 1560, 300, 1.2, at="never make", text="I'm fine\nwith that.", tail=-1)], pad=.5),

 St(2, "Learn the Trick", "#8a4fc0"),
 S(CREAM, "T bills don't send you interest checks. You buy them at a discount. You pay a bit less than ten thousand dollars. And when it ends, you get, exactly ten thousand.",
   [E("tbill", 560, 480, 1.35), E("label", 560, 860, 1.3, at="bit less", text="you pay less", size=62), E("arrow", 1090, 480, .9, at="when it ends"), E("big", 1540, 480, at="exactly ten", text="$10,000", size=160, fill="#5fd06f", anim="slam", sfx="cash"), E("label", 1540, 700, 1.3, at="exactly ten", text="you get this back", size=62)]),
 S(CREAM, "Real example. In late December, twenty twenty-six, a thirteen week bill cost about nine thousand, eight hundred and ninety dollars. Thirteen weeks later, it pays ten thousand. That's a hundred and ten dollars. For waiting.",
   [E("tbill", 560, 480, 1.35, price="$9,890"), E("big", 1420, 330, at="it pays", text="$10,000", size=170, fill="#5fd06f"), E("big", 1420, 560, at="a hundred and ten", text="+$110", size=250, fill="#ffd23f", anim="slam", sfx="win"), E("label", 1420, 790, 1.2, at="For waiting", text="about 4.5% a year", size=66)], pad=.6),
 S(HOME, "But look at the problem. That's one payday, every three months. Barb wants one, every month. So Barb, builds a ladder.",
   [P(BARB, 480, face="flat", acts=[("builds a", "hips", "grin")]), E("calendar", 1200, 480, 1.9, text="3", top="MONTHS", out="builds a"), E("ladder", 1200, 960, 1.55, at="builds a", sfx="thud")], pad=.6),

 St(3, "Build the Ladder", "#2e9e5b"),
 S(NAVY, "In January, she buys one thirteen week bill. In February, she buys another. In March, a third.",
   [E("calendar", 420, 400, 1.5, text="JAN", top="BUY"), E("calendar", 960, 400, 1.5, at="In February", text="FEB", top="BUY"), E("calendar", 1500, 400, 1.5, at="In March", text="MAR", top="BUY"), E("tbill", 420, 790, .8), E("tbill", 960, 790, .8, at="she buys another", sfx="ding"), E("tbill", 1500, 790, .8, at="a third", sfx="ding")]),
 S(NAVY, "Now watch. In April, the first one finishes. She keeps the hundred and ten dollars, and buys a new one. In May, the second one finishes. In June, the third. And then it just, keeps going.",
   [E("rungs", 960, 560, 1.0, keys=((0, 3), (1.2, 3), (1.9, 3.35), (6.7, 3.95), (7.4, 4.35), (8.6, 4.95), (9.4, 5.35), (10.6, 5.9), (12.3, 12)))], pad=1.0),
 S(HOME, "Three bills. Each one takes three months. But one of them, is always finishing. So there's a payday, about every month.",
   [P(BARB, 500, face="smile", acts=[("payday", "cheer", "grin")]), E("tbill", 1300, 250, .68), E("tbill", 1300, 520, .68), E("tbill", 1300, 790, .68), E("coin", 1660, 250, 1.3, at="always finishing"), E("coin", 1660, 520, 1.3, at="payday"), E("coin", 1660, 790, 1.3, at="every month", sfx="cash")], pad=.5),
 S(HOME, "Can't wait until April? Start with a four week bill, and an eight week bill, as well as the thirteen. They pay less. But they pay sooner. Derek, this was for you.",
   [P(DEREK, 480, face="worried", acts=[("Derek", "point", "happy")]), E("calendar", 960, 480, 1.25, at="four week", text="4", top="WEEKS"), E("calendar", 1300, 480, 1.25, at="eight week", text="8", top="WEEKS"), E("calendar", 1640, 480, 1.25, at="the thirteen", text="13", top="WEEKS"), L(800, "pay sooner", "smaller, but sooner")]),

 St(4, "Open an Account", "#e58f3a"),
 S(SKY, "You have two doors. Door one, is Treasury Direct. It's the government's own website. You can start with just a hundred dollars. It looks like it was built, during a different war.",
   [E("laptop", 540, 860, 1.5, body="TreasuryDirect\n.gov"), L(300, "hundred dollars", "starts at $100", size=70), P(BARB, 1300, 1040, 1.2, at="It looks", face="flat", pose="shrug")]),
 S(SKY, "And check the address. It ends in dot gov. If it ends in anything else, you're about to fund somebody's boat.",
   [E("big", 960, 300, at="dot gov", text=".GOV", size=300, fill="#5fd06f", anim="slam", sfx="thud"), E("boat", 960, 900, 1.5, at="somebody's boat", name="YOUR MONEY", sfx="whoosh")], pad=.6),
 S(SKY, "Door two, is a regular brokerage account. Most big ones let you buy new T bills online, with no fee. Usually a thousand dollars minimum. And it's much easier to sell early.",
   [E("phone", 520, 600, 1.45, title="BROKER", body="Buy new\nT-bills", size=56), L(300, "no fee", "no fee online", size=66), L(510, "a thousand", "usually $1,000 minimum", size=62), L(720, "easier to sell", "easier to sell early", size=62)]),

 St(5, "Place the Order", "#3f7fd6"),
 S(OFF, "New bills are sold at auction. Don't panic. You don't need a paddle. You choose, non-competitive. That means, I'll take whatever rate everybody else gets.",
   [P(BARB, 480, face="shock", pose="panic", acts=[("You choose", "stand", "smile")]), E("bubble", 980, 290, 1.2, at="You don't need", text="Going once...", tail=-1, out="You choose"), E("big", 1300, 430, at="non-competitive", text="NON-COMPETITIVE", size=115, fill="#ffd23f", sfx="ding"), L(640, "whatever rate", "= I'll take the going rate", size=58)]),
 S(OFF, "Thirteen week bills are sold every single week. So if you miss one, don't worry. Another one comes along, like a bus. Except this bus, pays you.",
   [P(BARB, 420, face="smile", acts=[("pays you", "cheer", "grin")]), E("calendar", 1060, 300, 1.35, text="1", top="A WEEK"), E("bus", 1300, 980, 1.5, at="like a bus", sfx="whoosh"), E("money", 1520, 330, 1.5, at="pays you", text="+$110", sfx="cash")], pad=.4),
 S(OFF, "Then, turn on auto reinvest. Brokers often call it, auto roll. When a bill ends, it buys the next one, and the extra lands in your account. You do nothing. Barb is excellent at nothing.",
   [E("phone", 1340, 600, 1.45, title="SETTINGS", body="AUTO-ROLL\n[ ON ]", size=48, at="auto reinvest", sfx="ding"), P(BARB, 560, face="smile", acts=[("You do nothing", "hips", "sleep")])], pad=.6),

 St(6, "Do the Honest Math", "#c8402f"),
 S(NAVY, "Now, the part nobody mentions. Three ten thousand dollar bills, pay about a hundred and ten dollars a month. To get that, you had to lock up, almost thirty thousand dollars.",
   [E("cash", 420, 860, 1.9, n=6), E("cash", 760, 860, 1.9, n=6), E("big", 590, 330, at="lock up", text="$30,000", size=170, sfx="thud"), E("arrow", 1100, 560, 1.0, at="a hundred and ten"), E("big", 1560, 560, at="a hundred and ten", text="$110", size=230, fill="#5fd06f", sfx="cash"), E("label", 1560, 760, 1.2, at="a month", text="a month", size=64)], pad=.4),
 S(NAVY, "With three one thousand dollar bills, it's eleven dollars a month. That's lunch. Without the drink.",
   [E("big", 960, 530, at="eleven dollars", text="$11", size=280, fill="#5fd06f", anim="slam", sfx="sad"), E("sandwich", 960, 870, 1.25, at="lunch", bite=True), E("tbill", 420, 210, .75, face="$1,000"), E("tbill", 960, 210, .75, face="$1,000"), E("tbill", 1500, 210, .75, face="$1,000")], pad=.6),
 S(NAVY, "And to make a thousand dollars a month? At these rates, you'd need about, two hundred and seventy thousand dollars.",
   [E("big", 960, 300, at="a thousand dollars", text="$1,000 A MONTH?", size=150), E("big", 960, 620, at="two hundred and seventy", text="$270,000", size=290, fill="#ff5a4f", anim="slam", sfx="thud")], pad=.9),
 S(CREAM, "Now compare that with your savings account. If your bank pays half a percent, thirty thousand dollars earns you, about twelve dollars a month. Barb gets a hundred and ten. But if your bank already pays four and a half, you can stay right where you are.",
   [E("label", 560, 250, 1.3, text="your bank: 0.5%", size=64), E("big", 560, 520, at="about twelve", text="$12", size=240, fill="#ff5a4f", sfx="sad"), E("label", 1360, 250, 1.3, at="Barb gets", text="T-bills: 4.5%", size=64), E("big", 1360, 520, at="a hundred and ten", text="$110", size=240, fill="#5fd06f", sfx="cash"), E("label", 960, 840, 1.3, at="But if", text="bank already pays 4.5%? stay put", size=62)], pad=.4),
 S(HOME, "So this isn't a way to get rich. It's a way to get paid, for money you were already keeping safe.",
   [P(DEREK, 440, face="sad"), P(BARB, 960, face="smile", pose="hips"), E("jar", 1480, 920, 1.8, text="SAVINGS", fillp=.8)], pad=.5),

 St(7, "Know What Can Go Wrong", "#3d4a66"),
 S(CREAM, "One. Rates change. Every time a bill ends, the next one pays whatever the new rate is. Your hundred and ten, could become ninety. Or sixty.",
   [E("label", 420, 260, 1.3, text="1. rates change", size=66), E("bars", 1260, 920, 1.5, at="Your hundred", items=(("$110", 1.0, "#4fbf60"), ("$90", .82, "#f4b73f"), ("$60", .55, "#e5453a"))), P(BARB, 420, 1040, 1.15, face="flat")]),
 S(CREAM, "Two. Selling early. Wait until the end, and you know exactly what you'll get. Sell before that, and you take the market price, which could be a little less than you paid. And Treasury Direct won't sell it for you. You have to move it to a broker first.",
   [L(260, 0.1, "2. selling early", x=480, size=66), E("clock", 480, 660, 1.6, spin=200), L(420, "market price", "you take the market price", size=58), L(660, "move it to", "TreasuryDirect: move to a\nbroker first", size=54)]),
 S(HOME, "And remember, auto reinvest locks that money up again, for another thirteen weeks. So if you have a wedding coming, or a roof, switch it off, at least a week before the bill ends.",
   [P(BARB, 460, face="smile", acts=[("locks that", "stand", "worried")]), E("safe", 1280, 900, 1.3, out="switch it off"), E("phone", 1340, 600, 1.45, at="switch it off", title="SETTINGS", body="AUTO-ROLL\n[ OFF ]", size=48, c="#e5453a", sfx="ding")], pad=.4),
 S(CREAM, "Three. Taxes. You skip state and local income tax. But you still owe federal. And four, inflation. Prices just rose three point seven percent in a year. After tax, four and a half percent, barely keeps up.",
   [L(250, 0.1, "3. taxes", x=400, size=66), L(250, "four, inflation", "4. inflation", x=1400, size=66), E("stamp", 400, 490, .8, at="state and local", text="STATE: $0", fill="#2e9e5b", sfx="ding"), E("stamp", 400, 740, .8, at="still owe", text="FEDERAL: YES", sfx="thud"), E("big", 1400, 520, at="three point seven", text="3.7%", size=230, fill="#ff5a4f"), E("label", 1400, 780, 1.2, at="barely keeps", text="roughly a tie", size=64, sfx="sad")], pad=.5),

 St(8, "Decide If It's You", "#2d6fb8"),
 S(YARD, "T bills are good for money you'll need soon. A house deposit. A tax bill. An emergency fund, if you keep some cash on the side. They're not for money you won't touch for thirty years.",
   [E("house", 420, 900, .8, units=1), E("paper", 960, 600, 1.0, title="TAX BILL", at="A tax bill"), E("jar", 1400, 920, 1.5, text="OH NO FUND", fillp=.7, at="emergency"), E("label", 960, 200, 1.3, at="They're not", text="not for 30-year money", size=64, fill="#ffb3aa", sfx="thud")]),
 S(HOME, "Too much work? There's a lazy version. A government money market fund, holds T bills and similar things for you, and pays out every month. It takes a small fee, and the rate moves every day. But you never touch a ladder.",
   [E("sleeper", 700, 980, 1.3, face="sleep", hair="bun", hairc="#c9c9d3"), E("label", 1350, 250, 1.2, at="government money", text="government money market fund", size=54), L(440, "every month", "pays monthly", x=1400, size=60), L(620, "small fee", "small yearly fee", x=1400, size=60)], pad=.4),
 S(HOME, "And if you have credit card debt, pay that first. You don't earn four percent, while paying twenty. Derek. Derek, look at me.",
   [P(DEREK, 480, face="grin", acts=[("Derek.", "stand", "worried")]), P(BARB, 1460, face="flat", acts=[("Derek.", "pointL", "angry")]), E("cardreader", 960, 560, 1.2, at="credit card")], pad=.7),
 S(flat("#2e9e5b"), "Screenshot this. Buy one thirteen week bill, three months in a row. Turn on auto reinvest. Collect the extra each month. Check the rate. And keep spare cash, so you never have to sell early.",
   [E("paper", 960, 540, 2.0, w=560, title="SCREENSHOT THIS", body="1. buy one 13-week bill a month\n2. do that 3 months in a row\n3. turn on auto reinvest\n4. keep the extra each month\n5. keep spare cash on the side", size=42)], pad=1.6),
 S(flat("#2d6fb8", rays=True), "This is education, not advice, and rates will have moved by the time you see it. Subscribe. And tell us below. Are you a Barb, or a Derek?",
   [P(BARB, 360, 1050, 1.1, face="grin", pose="wave"), P(DEREK, 720, 1050, 1.1, face="grin", pose="wave"), E("subscribe", 540, 280, 1.15, at="Subscribe"), E("nextup", 1460, 560, 1.15, at="And tell us", title="WHICH TRADER\nARE YOU?", c="#7b3fa0")], pad=5.0),
]
