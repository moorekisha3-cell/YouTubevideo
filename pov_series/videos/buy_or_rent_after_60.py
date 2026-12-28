"""Buy or Rent After 60? Which Leaves You With More Money in the Long Run (US, general education).
Every dollar result comes from buy_or_rent_model.py."""
from engine.core import E, Shot as S, Level
VOICE, SPEED = "am_michael", 1.08
META = dict(slug="buy_or_rent_after_60", hud="SCORE", music="lofi", chapter="ROUND")

G = "#c9c9d3"
BARB = dict(shirt="#3f7fd6", pants="#3a3a46", hair="bun", hairc=G, glasses=True)
RITA = dict(shirt="#e2577e", pants="#3a3a46", hair="bun", hairc=G, phase=1.3)
LAND = dict(shirt="#8a6d3b", pants="#23232c", fit="vest", hair="slick", hairc="#23232c", phase=.8)
ROOF = dict(shirt="#f4b73f", pants="#3f5f9e", fit="overall", hair="short", hairc="#6b4632", hat="cap", phase=2)
SON = dict(shirt="#4fbf60", pants="#3f5f9e", hair="messy", hairc="#4a3022", phase=2.4)
def P(d, x, y=1000, s=1.35, **k): return E("person", x, y, s, **{**d, **k})
def V(year, b, r, win, at=None, y=640, s=1.2, **k): return E("versus", 960, y, s, at=at, year=year, a=("BARB", b), b=("RITA", r), win=win, **k)
def Rd(n, title, bg): return Level(n, title, spoken=f"Round {('one','two','three','four','five','six','seven','eight')[n-1]}. {title}.", bg=bg)
BH = ("room", dict(wall="#cfe0f5", floor="#b98a57", win=True)); RH = ("room", dict(wall="#fbdbe2", floor="#a9805a", win=True))
YARD = ("outdoor", dict(homes=True)); OUT = ("outdoor", {}); OFF = ("office", {})
def flat(c, **k): return ("flat", dict(c=c, **(k or dict(dots=True))))

SHOTS = [
 S(YARD, "Meet Barb and Rita. They're twins. They're sixty-five. And on the same day, they each sell a house, and walk away with four hundred thousand dollars.",
   [P(BARB, 620, face="smile", acts=[("walk away", "cheer", "grin")]), P(RITA, 1300, face="smile", acts=[("walk away", "cheer", "grin")]), E("label", 620, 330, at="Meet Barb", text="BARB", size=70), E("label", 1300, 330, at="Rita", text="RITA", size=70), E("money", 960, 170, 1.2, at="four hundred", text="$400,000 EACH", sfx="cash")]),
 S(YARD, "Barb buys a smaller place, in cash. Rita rents the one next door, and invests her money.",
   [E("house", 480, 860, .8, c="#a9c8f0"), E("house", 1440, 860, .8, c="#f5b3c4"), P(BARB, 800, 1010, 1.15, face="grin", pose="hips"), P(RITA, 1120, 1010, 1.15, face="grin", pose="hips"), E("stamp", 480, 560, .9, at="in cash", text="BOUGHT", anim="slam", sfx="thud"), E("stamp", 1440, 560, .9, at="Rita rents", text="RENTED", anim="slam", sfx="thud")]),
 S(flat("#2a3466"), "Twenty years later, one of them has a hundred and seventy-five thousand dollars more than the other. So. Who won?",
   [V("YEAR 20", "$ ???", "$ ???", None, at=.1), E("money", 960, 170, 1.2, at="a hundred and seventy", text="$175,000 APART", up=False, sfx="cash")], pad=1.0),
 S(OUT, "Buy or rent, after sixty? Which one leaves you with more money, in the long run?",
   [E("house", 960, 830, .85), E("big", 960, 170, at=.1, text="BUY OR RENT AFTER 60?", size=142, fill="#ffd23f", sfx="whoosh"), E("big", 960, 950, at="more money", text="WHICH LEAVES YOU WITH MORE?", size=100, anim="slam", sfx="thud")], cam="out", pad=1.0),

 Rd(1, "The Rules", "#2d6fb8"),
 S(flat("#8fd3c4"), "To make it fair, both sisters spend exactly the same amount every year. Whoever has the cheaper housing, invests the difference.",
   [P(BARB, 380, face="smile"), P(RITA, 1540, face="smile"), E("label", 960, 380, 1.3, at="exactly", text="same budget", size=70), E("label", 960, 600, 1.3, at="invests", text="cheaper one invests\nthe difference", size=60), E("coin", 960, 830, 1.5, at="the difference", sfx="ding")]),
 S(flat("#f7e3b8"), "Our numbers. A four hundred thousand dollar home. Or the same home, for two thousand a month. Homes and rent both rise three percent a year. Investments earn five.",
   [E("paper", 960, 560, 1.75, w=560, title="THE NUMBERS", body="home: $400,000\nrent: $2,000 / month\nhome prices: +3% a year\nrent: +3% a year\ninvestments: +5% a year", size=46)]),
 S(RH, "Your numbers will be different. We'll get to that. Barb already has hers, on a laminated sheet.",
   [P(RITA, 480, face="flat", pose="shrug"), P(BARB, 1000, face="grin", pose="hold", at="Barb already", sfx="ding"), E("paper", 1400, 600, .9, at="laminated", title="BARB'S PLAN", lines=6)], pad=.6),

 Rd(2, "The Door Fee", "#e5453a"),
 S(OFF, "Buying a home costs money, just to walk in. Say two percent. Eight thousand dollars. Gone, before Barb owns a single spoon.",
   [E("desk", 1000, 1010, 1.4), P(LAND, 1450, 960, face="grin", pose="shake", flip=True), P(BARB, 460, 960, face="smile", acts=[("Gone", "panic", "shock")]), E("contract", 980, 540, .8, title="CLOSING"), E("money", 960, 200, 1.2, at="Eight thousand", text="-$8,000", up=False, sfx="cash")]),
 S(YARD, "And selling is worse. Agents, fees, fixing that one weird outlet. We'll use eight percent. Some guides say ten, or more.",
   [E("house", 1300, 880, .95, c="#a9c8f0", sign="FOR SALE"), P(BARB, 520, face="flat", pose="shrug", acts=[("Some guides", "panic", "worried")]), E("big", 760, 220, at="eight percent", text="8% TO SELL", size=140, fill="#ff5a4f", sfx="thud")]),
 S(flat("#e2577e", rays=True), "So if Barb changes her mind after one year, she's about thirty-five thousand dollars behind. Rita just, gives notice.",
   [V("YEAR 1", "$385K", "$420K", 1, at=.1, y=560), E("label", 960, 940, 1.2, at="gives notice", text="\"Dear landlord, bye.\"", size=60, sfx="ding")], pad=.8),
 S(OUT, "Round two goes to Rita. She celebrates, by not fixing anything.",
   [E("couch", 1150, 960, 1.4), E("person", 1150, 890, 1.35, pose="sit", face="happy", **RITA), E("coffee", 660, 900, 1.0), E("big", 960, 200, text="RITA +1", size=150, fill="#ffd23f", at="goes to Rita", sfx="win")], pad=.4),

 Rd(3, "The Rent Goes Up", "#8a4fc0"),
 S(RH, "Then the letter comes. Every year, the same letter. Your rent is going up. It says, thank you for being a valued resident.",
   [P(RITA, 560, face="smile", acts=[("Your rent", "read", "worried")]), E("envelope", 1350, 560, 1.4, at="the letter", anim="drop", sfx="thud", out="Your rent"), E("paper", 1350, 560, 1.4, at="Your rent", title="VALUED RESIDENT", body="rent: UP\n\nlove,\nthe landlord", size=60)]),
 S(flat("#f7e3b8"), "At three percent a year, two thousand a month becomes thirty-five hundred, by year twenty. Same kitchen. Same drawer that doesn't close.",
   [E("bars", 660, 930, 1.6, items=(("$2,000", .6, "#e2577e"), ("$3,507", 1.05, "#e5453a"))), E("label", 505, 985, text="year 1", size=50), E("label", 815, 985, text="year 20", size=50), E("fridge", 1450, 960, 1.1, broken=False, at="Same kitchen")]),
 S(RH, "Add up all twenty years, and Rita pays about six hundred and forty-five thousand dollars in rent.",
   [P(RITA, 560, face="flat", acts=[("six hundred", "panic", "shock")]), E("money", 1250, 420, 1.3, at="six hundred", text="$644,889", up=False, sfx="cash"), E("rain", 960, 540, at="in rent", n=10)]),
 S(BH, "Barb doesn't pay rent. Barb would like everyone at Thanksgiving to know that.",
   [P(BARB, 960, face="sly", pose="hips"), E("bubble", 1420, 330, 1.2, at="Barb would", text="No rent.\nJust saying.", tail=-1)], pad=.6),

 Rd(4, "The House Fights Back", "#e58f3a"),
 S(BH, "But a paid-off house still sends bills. Property tax. Insurance. Repairs. We used two and a half percent of the home's price. That's ten thousand dollars, in the first year.",
   [P(BARB, 460, face="smile", acts=[("Repairs", "shrug", "worried")]), E("label", 1300, 260, 1.2, at="Property tax", text="property tax", size=62), E("label", 1300, 420, 1.2, at="Insurance", text="insurance", size=62), E("label", 1300, 580, 1.2, at="Repairs", text="repairs", size=62), E("money", 1300, 800, 1.2, at="ten thousand", text="$10,000 / year", up=False, sfx="cash")]),
 S(YARD, "And it doesn't arrive politely, in monthly pieces. Nothing happens for six years. Then the roof guy looks up, and goes, ooh.",
   [E("house", 1300, 880, 1.0, c="#a9c8f0"), P(BARB, 420, 1010, 1.2, face="smile", acts=[("goes", "panic", "panic")]), P(ROOF, 800, 1010, 1.2, at="Then the roof", face="flat", pose="point"), E("bubble", 880, 300, 1.2, at="ooh", text="Ooooh.", tail=-1, sfx="sad")], pad=.7),
 S(flat("#6c9bd2"), "Never, in the history of roofs, has ooh cost less than nine thousand dollars.",
   [P(ROOF, 560, 1050, 1.6, face="grin", pose="shrug"), E("ladder", 1000, 1000, 1.2), E("big", 1450, 480, at="nine thousand", text="$9,000+", size=190, fill="#ff5a4f", anim="slam", sfx="thud")], pad=.5),
 S(flat("#2e9e5b"), "Still. Over twenty years, Barb spends about two hundred and seventy thousand, to live there. Rita spends about six forty-five. And Barb invests that gap, every single year.",
   [E("label", 960, 180, 1.2, text="20 years of housing costs", size=62), V("", "$269K", "$645K", 0, at="about two hundred", y=560), E("arrow", 330, 880, 1.2, at="Barb invests"), E("label", 760, 880, 1.2, at="Barb invests", text="invested", size=62)]),

 Rd(5, "Rita's Secret Weapon", "#2e9e5b"),
 S(OFF, "So why isn't this over? Because Rita has four hundred thousand dollars, that isn't trapped in drywall. At five percent, it earns twenty thousand in the first year.",
   [P(RITA, 480, face="sly", pose="hips"), E("chart", 1300, 560, 1.3), E("money", 1250, 200, 1.2, at="twenty thousand", text="+$20,000", sfx="cash")]),
 S(RH, "But this only works, if Rita leaves it alone. No panic selling. No helping her nephew, launch a food truck, for dogs.",
   [P(RITA, 480, face="flat", acts=[("for dogs", "shrug", "flat")]), E("safe", 960, 960, 1.0), P(SON, 1480, at="No helping", face="grin", pose="pointL"), E("bubble", 1440, 260, 1.2, at="launch", text="It's called\nBARK-B-Q.", tail=1, sfx="ding")], pad=.7),
 S(flat("#2a3466"), "And real markets don't pay a smooth five percent. Some years, they fall off a cliff. If that happens early, while she's pulling out rent, it hurts a lot more.",
   [E("chart", 1240, 540, 1.6, up=True, out="Some years"), E("chart", 1240, 540, 1.6, up=False, at="Some years", anim="none", sfx="sad"), P(RITA, 420, face="flat", acts=[("Some years", "panic", "panic")])]),

 Rd(6, "The Final Score", "#c8402f"),
 S(flat("#2d6fb8", rays=True), "Okay. If they both cash out, after five years, Rita's ahead, by about twelve thousand dollars.",
   [V("YEAR 5", "$498K", "$511K", 1, at=.1)]),
 S(flat("#2d6fb8", rays=True), "In year seven, Barb passes her. By year ten, Barb leads, by about twenty-nine thousand.",
   [V("YEAR 7", "$565K", "$563K", 0, at=.1, out="By year ten"), V("YEAR 10", "$681K", "$652K", 0, at="By year ten", anim="none", sfx="ding")]),
 S(flat("#ffb02f", rays=True), "And after twenty years, Barb wins. One point two four million, to one point oh six. The house did it. Slowly. While leaking.",
   [V("YEAR 20", "$1.24M", "$1.06M", 0, at=.1), E("money", 960, 180, 1.2, at="Barb wins", text="BARB +$175,000", sfx="win")], pad=.6),
 S(BH, "Barb has already ordered the T-shirt. But hold on. Barb. Sit down.",
   [P(BARB, 960, face="grin", pose="cheer", acts=[("But hold", "stand", "flat"), ("Sit down", "stand", "worried")]), E("label", 1450, 420, 1.2, text="#1 HOMEOWNER", size=62), E("bubble", 480, 330, 1.2, at="But hold", text="Barb. Sit.", tail=1, sfx="thud")], pad=.7),

 Rd(7, "Rita Demands a Recount", "#e2577e"),
 S(flat("#8fd3c4"), "Change one number. Say the same house rents for fifteen hundred, instead of two thousand. Now Rita wins at year twenty, by about seventy-nine thousand.",
   [E("label", 960, 180, 1.3, text="rent: $2,000", size=70, out="Now Rita"), E("label", 960, 180, 1.3, at="Now Rita", text="rent: $1,500", size=70), V("YEAR 20", "$982K", "$1.06M", 1, at="Now Rita", sfx="ding"), P(RITA, 960, face="sly", pose="hips", out="Now Rita")]),
 S(flat("#8fd3c4"), "Or keep the rent, and let investments earn seven percent, instead of five. Rita wins again. By about a hundred and ninety thousand.",
   [E("label", 960, 180, 1.3, text="investments: 7%", size=70), V("YEAR 20", "$1.36M", "$1.55M", 1, at="Rita wins again", sfx="ding"), E("chart", 960, 640, 1.3, out="Rita wins again")]),
 S(OFF, "And Barb paid cash. If she borrows half the price, at seven percent, her lead gets a lot smaller. She doesn't pull ahead until year fourteen.",
   [P(LAND, 1540, face="grin", pose="hips"), P(BARB, 400, face="worried"), E("calendar", 960, 380, 1.5, at="until year", text="14", top="YEAR", sfx="thud"), E("label", 960, 760, 1.2, at="borrows half", text="$200,000 loan at 7%", size=62)]),
 S(flat("#f7e3b8"), "So here's the shortcut. Take the price of the home. Divide it by one year of rent, for the same kind of home.",
   [E("label", 960, 200, 1.4, text="THE SHORTCUT", size=80), E("big", 960, 480, at="the price", text="HOME PRICE", size=170, fill="#5aa0ff"), E("big", 960, 640, at="Divide it", text="÷", size=150), E("big", 960, 810, at="one year", text="ONE YEAR OF RENT", size=170, fill="#ff8fae")], pad=.5),
 S(flat("#f7e3b8"), "Under about fifteen, buying tends to win. Over about twenty, renting tends to win. In between, it comes down to one question. How long will you stay?",
   [E("label", 960, 180, 1.4, text="price ÷ yearly rent", size=70), E("big", 460, 420, at="Under about", text="UNDER 15", size=130, fill="#5aa0ff"), E("label", 460, 580, 1.3, at="buying tends", text="leans BUY", size=66), E("big", 1460, 420, at="Over about", text="OVER 20", size=130, fill="#ff8fae"), E("label", 1460, 580, 1.3, at="renting tends", text="leans RENT", size=66), E("big", 960, 840, at="How long", text="HOW LONG WILL YOU STAY?", size=130, fill="#ffd23f", anim="slam", sfx="thud")], pad=.8),

 Rd(8, "What the Calculator Can't See", "#3d4a66"),
 S(("room", dict(wall="#cfe0f5", floor="#b98a57")), "At sixty-five, stairs are free exercise. At eighty-one, stairs have opinions. If you think you'll move again within seven years or so, that door fee comes right back.",
   [E("steps", 1250, 960, 1.3), P(BARB, 560, face="grin", pose="hips", acts=[("At eighty", "sad", "tired")]), E("label", 760, 230, 1.2, at="seven years", text="moving soon? lean rent", size=62)]),
 S(YARD, "But a landlord can sell the place, or decide not to renew. You could be seventy-eight, and house hunting, against your will.",
   [E("house", 1530, 880, .95, c="#f5b3c4", sign="SOLD"), P(LAND, 880, 1010, 1.2, face="grin", pose="wave"), P(RITA, 420, 1010, 1.2, face="flat", acts=[("You could", "panic", "shock")]), E("suitcase", 620, 1010, 1.0, at="house hunting", sfx="thud")], pad=.4),
 S(BH, "Barb's money is safe from bad markets. It's also safe from Barb. If she needs forty thousand dollars for care, she can't sell the bathroom.",
   [P(BARB, 520, face="smile", acts=[("If she needs", "shrug", "worried")]), E("toilet", 1300, 960, 1.4), E("label", 1300, 420, 1.2, at="sell the bathroom", text="1 bathroom, as is", size=62, sfx="ding")], pad=.6),
 S(flat("#6c9bd2"), "And taxes. When you sell your main home, you can generally keep up to two hundred and fifty thousand of the profit, tax free. Five hundred thousand for a couple filing jointly.",
   [E("house", 420, 900, .8), E("label", 1240, 220, 1.2, text="profit on your main home", size=62), E("money", 1240, 460, 1.3, at="two hundred and fifty", text="$250,000 single", sfx="cash"), E("money", 1240, 680, 1.3, at="Five hundred", text="$500,000 joint", sfx="cash")]),
 S(flat("#6c9bd2"), "And if your spouse dies, you may only have two years, to sell and still use the bigger number. Most people find that out, in year three.",
   [E("calendar", 640, 470, 1.8, text="2", top="YEARS"), P(BARB, 1350, 1040, 1.5, face="flat", pose="read", acts=[("in year three", "stand", "shock")])], pad=.7),

 S(YARD, "So, who should you be? If you'll stay ten years or more, can pay mostly cash, and still have savings left over, be Barb.",
   [E("house", 1350, 880, .95, c="#a9c8f0"), P(BARB, 620, face="smile", acts=[("be Barb", "cheer", "grin")]), E("big", 760, 200, at="be Barb", text="BE BARB", size=190, fill="#5aa0ff", anim="slam", sfx="win")]),
 S(RH, "If you might move, if buying would empty the bank account, or if rent is cheap where you live, be Rita.",
   [P(RITA, 620, face="smile", acts=[("be Rita", "cheer", "grin")]), E("suitcase", 1200, 980, 1.3), E("big", 960, 200, at="be Rita", text="BE RITA", size=190, fill="#ff8fae", anim="slam", sfx="win")]),
 S(("sky", {}), "But Rita only wins, if she actually invests the money. If she just spends it, the house beats her every time. A house is a savings account, that yells at you.",
   [E("boat", 960, 830, 2.2, name="S.S. SAVINGS"), P(RITA, 940, 690, .95, face="sly", pose="hips", acts=[("the house", "shrug", "worried")]), E("label", 960, 180, 1.2, at="actually invests", text="rent + invest = works\nrent + spend = doesn't", size=60)], pad=.7),
 S(("room", dict(wall="#ffe3c0", floor="#b98a57", win=True)), "Twenty years later, the twins have coffee. Barb has more money. Rita has been to Portugal, four times. They both think they won.",
   [P(BARB, 560, face="smile", acts=[("They both", "hips", "sly")]), P(RITA, 1360, face="smile", acts=[("They both", "hips", "sly")]), E("desk", 960, 1000, .9, w=460), E("coffee", 960, 800, .8)], cam="push", pad=1.2),
 S(flat("#2e9e5b"), "So here's your list. Divide price by yearly rent. Count the years you'll stay. Never empty your savings to buy. And if you rent, invest the rest.",
   [E("paper", 960, 540, 2.0, w=560, title="SCREENSHOT THIS", body="1. price ÷ yearly rent\n2. how many years will I stay?\n3. never empty savings to buy\n4. if I rent, invest the rest", size=42)], pad=1.4),
 S(flat("#2d6fb8", rays=True), "We left out taxes on investments, and H O A fees, so run your own numbers. This is education, not advice. Subscribe. And tell us below. Are you a Barb, or a Rita?",
   [P(BARB, 400, 1050, 1.2, face="grin", pose="wave"), P(RITA, 720, 1050, 1.2, face="grin", pose="wave"), E("subscribe", 560, 280, 1.15, at="Subscribe"), E("nextup", 1400, 560, 1.25, at="And tell us", title="PAYING OFF\nYOUR MORTGAGE", c="#2e9e5b")], pad=5.0),
]
