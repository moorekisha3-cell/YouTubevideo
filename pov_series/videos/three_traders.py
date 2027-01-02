"""Scalper vs Day Trader vs Swing Trader: What's the Difference? (US, general education, fictional company)
Worked example: $10,000 each, $50 stock, 200 shares, cost of 1 cent a share per round trip ($2).
Zip:  40 trades, 24 win 5c (+$240), 16 lose 5c (-$160), costs 40 x $2 = $80 -> $0
Dana: 3 trades, +$180 -$60 -$50 = +$70, costs $6 -> +$64
Walt: 1 trade, $50 -> $53 = +$600, costs $2 -> +$598.  Bad version: reopens at $46 = -$800, costs $2 -> -$802"""
from engine.core import E, Shot as S, Level
VOICE, SPEED = "am_michael", 1.08
META = dict(slug="three_traders", hud="", music="swing", chapter="PART")

ZIP = dict(shirt="#e5453a", pants="#3a3a46", fit="hoodie", hair="messy", hairc="#c98f3f", phase=.2)
DANA = dict(shirt="#3f7fd6", pants="#23232c", fit="vest", hair="long", hairc="#4a3022", phase=1.3)
WALT = dict(shirt="#2e9e5b", pants="#8a6d3b", hair="side", hairc="#9a9aac", glasses=True, phase=2.2)
DEREK = dict(shirt="#f4b73f", pants="#6b4632", hair="messy", hairc="#c98f3f", beard=True, phase=2)
def P(d, x, y=1000, s=1.35, **k): return E("person", x, y, s, **{**d, **k})
def Pt(n, title, bg): return Level(n, title, spoken=f"Part {('one','two','three','four','five','six','seven','eight')[n-1]}. {title}.", bg=bg)
def T(head, vals, win=None, at=.1, y=620, s=1.1, **k): return E("trio", 960, y, s, at=at, head=head, vals=vals, win=win, **k)
ZR = ("room", dict(wall="#f7cfc9", floor="#7a4a44", win=True)); DR = ("room", dict(wall="#cfe0f5", floor="#b98a57", win=True)); WR = ("room", dict(wall="#d5ecd6", floor="#a9805a", win=True))
OUT = ("outdoor", {}); YARD = ("outdoor", dict(homes=True))
def flat(c, **k): return ("flat", dict(c=c, **(k or dict(dots=True))))
WIG = "50 54 49 55 51 57 52 56 53 58 54 57 55"
DAYC = "30 38 34 46 58 54 66 74 70 62 66 58 60"
SWG = "28 34 30 42 50 46 58 66 62 74 82"

SHOTS = [
 S(flat("#2a3466"), "Nine thirty a.m. The opening bell rings. Three people buy the exact same stock. A company called, Bob's Bananas.",
   [E("candles", 960, 560, 1.5, moves=DAYC, title="BOB'S BANANAS", dur=5), E("banana", 1500, 250, 1.5, at="Bob's")]),
 S(flat("#2a3466"), "By nine thirty-one, Zip has already sold it. By four o'clock, Dana has sold it. And Walt? Walt is fishing. He'll check on it Thursday.",
   [P(ZIP, 380, 1030, face="grin", pose="cheer"), P(DANA, 960, 1030, face="smile", pose="hips", at="By four"), P(WALT, 1540, 1030, face="happy", at="And Walt"), E("label", 380, 260, 1.2, text="9:31 a.m.", size=66), E("label", 960, 260, 1.2, at="By four", text="4:00 p.m.", size=66), E("label", 1540, 260, 1.2, at="Thursday", text="Thursday-ish", size=66, sfx="ding")]),
 S(flat("#ffb02f", rays=True), "One is a scalper. One is a day trader. One is a swing trader. Here's the difference. And why most people lose money, finding out.",
   [P(ZIP, 380, 1060, 1.2, face="grin"), P(DANA, 960, 1060, 1.2, face="smile"), P(WALT, 1540, 1060, 1.2, face="smile"), E("big", 380, 320, at="a scalper", text="SCALPER", size=78, fill="#ff7a70", sfx="whoosh"), E("big", 960, 320, at="a day trader", text="DAY TRADER", size=78, fill="#7db4ff", sfx="whoosh"), E("big", 1540, 320, at="a swing trader", text="SWING TRADER", size=78, fill="#7fe08f", sfx="whoosh"), E("big", 960, 130, at="the difference", text="WHAT'S THE DIFFERENCE?", size=130, fill="#ffd23f", anim="slam", sfx="thud")], pad=.9),

 Pt(1, "The Only Question", "#2d6fb8"),
 S(flat("#8fd3c4"), "All three are doing the same thing. Buying something, and hoping to sell it for more. The real difference, is one question. How long do you hold it?",
   [P(ZIP, 300, face="smile"), P(DANA, 1620, face="smile"), E("arrow", 820, 560, 1.4), E("coin", 620, 560, 2.0), E("coin", 1230, 560, 2.8), E("big", 960, 200, at="How long", text="HOW LONG?", size=190, fill="#ffd23f", anim="slam", sfx="thud")]),
 S(flat("#8fd3c4"), "A scalper holds for seconds, to minutes. A day trader holds for minutes, to hours, and is out before the market closes. A swing trader holds for days, to weeks.",
   [T("HOLDING TIME", ("seconds", "hours", "days"), names=("SCALPER", "DAY TRADER", "SWING TRADER"), y=600), E("label", 410, 900, 1.1, at="to minutes", text="to minutes", size=58), E("label", 960, 900, 1.1, at="out before", text="never overnight", size=58), E("label", 1510, 900, 1.1, at="to weeks", text="to weeks", size=58)]),
 S(YARD, "Think of it like fishing. Zip grabs minnows, with his hands. Dana fishes one pond, and goes home at dinner. Walt drops a line, and takes a nap.",
   [P(ZIP, 300, face="panic", pose="hold"), E("fish", 500, 790, 1.0), P(DANA, 820, at="Dana fishes", face="smile", pose="hold"), E("rod", 985, 800, .95, at="Dana fishes"), P(WALT, 1400, at="Walt drops", face="sleep", pose="hold"), E("rod", 1565, 800, .95, at="Walt drops")], pad=.5),

 Pt(2, "The Scalper", "#e5453a"),
 S(ZR, "Zip wants pennies. Lots of pennies. He buys two hundred shares at fifty dollars, and sells them five cents higher. That's ten dollars. It took forty seconds.",
   [P(ZIP, 380, face="grin", pose="hold"), E("candles", 1240, 520, 1.25, moves=WIG, title="1 SECOND CHART", dur=3, marks=((3, "BUY", 2.2), (8, "SELL", 4.0))), E("money", 1240, 930, 1.1, at="ten dollars", text="+$10", sfx="cash")]),
 S(ZR, "Then he does it again. And again. Scalpers can make dozens of trades a day. Some make hundreds. Zip hasn't blinked since Tuesday.",
   [P(ZIP, 480, face="shock", acts=[("Zip hasn't", "panic", "shock")]), E("big", 1240, 380, at="And again", text="x 40", size=300, fill="#ff7a70", anim="slam", sfx="thud"), E("coffee", 1000, 900, 1.0, at="Zip hasn't"), E("coffee", 1260, 900, 1.0, at="blinked"), E("coffee", 1520, 900, 1.0, at="Tuesday")], pad=.5),
 S(flat("#f7cfc9"), "But look closer. Zip wins twenty-four trades, and loses sixteen. That's sixty percent. That's good. He's up eighty dollars.",
   [E("bars", 620, 900, 1.6, items=(("+$240", 1.0, "#4fbf60"), ("-$160", .667, "#e5453a"))), E("label", 468, 960, text="24 wins", size=52), E("label", 772, 960, text="16 losses", size=52), E("money", 1400, 520, 1.5, at="eighty dollars", text="+$80", sfx="cash")]),
 S(flat("#f7cfc9"), "Then come the costs. Say, one penny a share, each round trip. Forty trades. Two dollars each. Eighty dollars. Zip worked all day, like a hummingbird, and made, nothing.",
   [P(ZIP, 460, 1040, 1.5, face="smile", acts=[("Eighty dollars", "stand", "shock"), ("made, nothing", "sad", "cry")]), E("label", 1300, 260, 1.3, at="Forty trades", text="40 trades x $2", size=68), E("money", 1300, 460, 1.3, at="Eighty dollars", text="-$80 costs", up=False), E("big", 1300, 740, at="nothing", text="$0", size=330, fill="#ffd23f", anim="slam", sfx="sad")], pad=.8),
 S(ZR, "So a scalper lives or dies, on tiny costs, fast tools, and total focus. One sneeze, and it's a long term investment.",
   [P(ZIP, 560, face="flat", acts=[("One sneeze", "panic", "panic")]), E("label", 1300, 260, 1.3, at="tiny costs", text="tiny costs", size=68), E("label", 1300, 430, 1.3, at="fast tools", text="fast tools", size=68), E("label", 1300, 600, 1.3, at="total focus", text="total focus", size=68), E("bubble", 860, 270, 1.3, at="sneeze", text="ACHOO", tail=-1, sfx="thud")], pad=.7),

 Pt(3, "The Day Trader", "#3f7fd6"),
 S(DR, "Dana wants the big move of the day. Not every wiggle. Just the good part. She waits. She picks. She makes a few trades, and she's gone by the closing bell.",
   [P(DANA, 400, face="smile", pose="hips"), E("candles", 1250, 540, 1.3, moves=DAYC, title="5 MINUTE CHART", dur=4, marks=((2, "BUY", 4.2), (6, "SELL", 6.0)))]),
 S(flat("#cfe0f5"), "Today she makes three. One wins a hundred and eighty. Two lose, sixty, and fifty. After six dollars in costs, she's up sixty-four dollars.",
   [E("money", 520, 300, 1.2, at="a hundred and eighty", text="+$180", sfx="cash"), E("money", 520, 480, 1.2, at="sixty, and", text="-$60", up=False), E("money", 520, 660, 1.2, at="fifty.", text="-$50", up=False), E("money", 520, 840, 1.0, at="six dollars", text="-$6 costs", up=False), P(DANA, 1000, face="flat", acts=[("she's up", "hips", "smile")]), E("big", 1500, 520, at="sixty-four", text="+$64", size=230, fill="#5fd06f", anim="slam", sfx="win")]),
 S(DR, "Her superpower, is sleep. She owns nothing overnight. If Bob's Bananas catches fire at midnight, Dana finds out at breakfast, like a normal person.",
   [P(DANA, 560, face="happy", pose="hold"), E("coffee", 820, 800, .8), E("phone", 1380, 580, 1.4, title="NEWS", body="banana\nfire", at="catches fire", size=60, c="#e5453a", sfx="ding")], pad=.6),
 S(DR, "Her problem, is that it's a job. She has to be there, for hours, watching. And on a slow day, the hardest trade to make, is none.",
   [P(DANA, 480, face="tired"), E("candles", 1250, 540, 1.3, moves="50 51 50 51 50 50 51 50 51 50 51 50", title="SLOW DAY", dur=3, lo=44, hi=58), E("label", 1250, 960, 1.2, at="is none", text="do nothing. it's hard.", size=62, sfx="ding")], pad=.5),

 Pt(4, "The Swing Trader", "#2e9e5b"),
 S(WR, "Walt wants the whole swing. He buys on Monday, at fifty dollars. Nine days later, he sells at fifty-three. Six hundred dollars. One trade. He has a day job. And a canoe.",
   [P(WALT, 400, face="smile", pose="hips"), E("candles", 1250, 520, 1.3, moves=SWG, title="DAILY CHART", dur=4, marks=((1, "BUY", 2.6), (9, "SELL", 6.0))), E("money", 1250, 950, 1.1, at="Six hundred", text="+$600", sfx="cash")]),
 S(("room", dict(wall="#4c5a86", floor="#4a3f52", night=True)), "Sounds perfect. Here's the catch. Walt sleeps, while holding it. And news doesn't sleep.",
   [E("sleeper", 860, 960, 1.35, face="sleep", hair="side", hairc="#9a9aac", c="#2e9e5b"), E("phone", 1560, 560, 1.1, title="2:14 AM", body="BOB HAS\nLEFT\nBANANAS", ring=True, dark=True, hand=False, size=46, at="And news", sfx="ding")], pad=.6),
 S(WR, "In the other version, the stock closes at fifty. And opens at forty-six. It never stopped in between. That's called a gap. Walt is down eight hundred dollars, before he finds his glasses.",
   [E("candles", 1250, 520, 1.3, moves="56 62 54 64 60 20 28 16 24", title="THE GAP", dur=3, gap=4, marks=((4, "GAP", 3.2),)), P({**WALT, "glasses": False}, 400, face="smile", acts=[("opens at", "stand", "shock"), ("Walt is down", "panic", "panic")]), E("money", 1250, 950, 1.1, at="eight hundred", text="-$800", up=False, sfx="sad")], pad=.5),
 S(flat("#d5ecd6"), "A stop order can help. But in a gap, it may sell at the new price, not the price you picked. So swing traders usually keep each bet small, and plan the exit, before they buy.",
   [E("stop", 480, 560, 1.5), E("label", 1260, 300, 1.3, at="it may sell", text="a stop is not a guarantee", size=62, fill="#ffb3aa"), E("label", 1260, 520, 1.3, at="keep each", text="1. small bets", size=66), E("label", 1260, 720, 1.3, at="plan the exit", text="2. exit plan first", size=66)]),

 Pt(5, "Side by Side", "#8a4fc0"),
 S(flat("#2a3466"), "Same ten thousand dollars. Same stock. Zip made forty trades. Dana made three. Walt made one.",
   [T("TRADES", ("40", "3", "1"), size=170)]),
 S(flat("#2a3466"), "Time at the screen. Zip, every second. Dana, most of the day. Walt, maybe twenty minutes, in the evening.",
   [T("SCREEN TIME", ("all of it", "most of it", "20 min"))]),
 S(flat("#2a3466"), "What can ruin them. For Zip, it's costs. For Dana, it's boredom. She starts making trades, just to feel something. And for Walt, it's whatever happens overnight.",
   [T("BIGGEST ENEMY", ("costs", "boredom", "overnight"))], pad=.4),
 S(flat("#2a3466"), "And in our example? Zip, zero. Dana, sixty-four. Walt, either up about six hundred, or down about eight hundred. Same Walt. Same plan. Different Tuesday.",
   [T("RESULT", ("$0", "+$64", "+$598"), at=.1, out="down about"), T("RESULT", ("$0", "+$64", "-$802"), at="down about", anim="none", sfx="sad")], pad=.7),

 Pt(6, "The Bill at the End", "#e58f3a"),
 S(flat("#f7e3b8"), "Then, taxes. In a regular account, if you hold for a year or less, your profit is usually taxed like ordinary income. That's all three of them.",
   [T("TAX ON PROFITS", ("ordinary", "ordinary", "ordinary"), y=520, s=1.1), E("stamp", 960, 890, 1.0, at="all three", text="SAME BILL", anim="slam", sfx="thud")]),
 S(flat("#f7e3b8"), "And there's a trap, called the wash sale. Sell at a loss, then buy the same stock back, within thirty days, and you usually can't claim that loss right now. Zip does that about every ninety seconds.",
   [E("calendar", 520, 520, 1.8, text="30", top="DAYS"), E("label", 520, 900, 1.2, at="within thirty", text="before or after", size=62), P(ZIP, 1350, 1040, 1.5, face="smile", acts=[("you usually", "stand", "worried"), ("Zip does", "panic", "panic")])], pad=.6),

 Pt(7, "The Rule That Changed", "#c8402f"),
 S(flat("#6c9bd2"), "If you've watched other videos about this, you've heard of the twenty-five thousand dollar rule. Day trade too often in a margin account, and you needed at least that much.",
   [E("laptop", 470, 800, 1.2, body="OLD VIDEO"), E("big", 1340, 480, at="twenty-five", text="$25,000", size=230, fill="#ffd23f", anim="slam", sfx="thud"), E("label", 1340, 700, 1.2, at="Day trade too", text="\"pattern day trader\" rule", size=62)]),
 S(flat("#6c9bd2"), "That rule is gone. Regulators dropped it, in June of twenty twenty-six. Now, the limit is based on how much risk you're carrying, during the day. But brokers have until late twenty twenty-seven to switch over, and can set their own minimums. So ask yours.",
   [E("big", 960, 340, text="$25,000", size=230, fill="#ffd23f"), E("cross", 960, 340, 2.0, at="is gone", sfx="thud"), E("label", 960, 640, 1.3, at="June of", text="ended June 4, 2026", size=66), E("label", 960, 840, 1.3, at="But brokers", text="brokers can phase it in until Oct 2027", size=58)]),
 S(YARD, "Which means it's now much easier to start day trading. With less money. This is not entirely good news. Derek has downloaded an app.",
   [P(DEREK, 960, face="grin", pose="phone", holding=("smallphone", 1.3, {}), at="Derek", sfx="ding"), P(DANA, 420, face="flat", acts=[("This is not", "stand", "worried")]), E("bubble", 1380, 330, 1.3, at="has downloaded", text="I'm basically\na hedge fund.", tail=-1)], pad=.8),

 Pt(8, "The Honest Part", "#3d4a66"),
 S(flat("#2a3466"), "In one study from Brazil, they followed people who day traded, for more than three hundred days. Ninety-seven percent of them, lost money.",
   [E("big", 960, 420, at="Ninety-seven", text="97%", size=420, fill="#ff5a4f", anim="slam", sfx="thud"), E("label", 960, 800, 1.4, at="lost money", text="lost money", size=80), E("calendar", 960, 440, 1.8, text="300+", top="DAYS", out="Ninety-seven")], pad=.6),
 S(flat("#2a3466"), "And in a huge study from Taiwan, fewer than one percent of day traders, could reliably beat their costs, year after year. Most people aren't bad at clicking. They're just up against computers, that never sneeze.",
   [E("big", 560, 400, at="fewer than one", text="UNDER 1%", size=200, fill="#ff5a4f", anim="slam", sfx="thud"), P(ZIP, 560, 1040, 1.0, face="worried"), E("laptop", 1400, 820, 1.25, body="01101\n(calm)")], pad=.6),
 S(OUT, "So which one are you? If you love speed, and hate lunch, you're a Zip. If you can sit still for six hours, and do nothing on purpose, you're a Dana. If you have a job, and patience, and can sleep through bad news, you're a Walt.",
   [P(ZIP, 400, face="smile", acts=[("you're a Zip", "cheer", "grin")]), P(DANA, 960, face="smile", acts=[("you're a Dana", "cheer", "grin")]), P(WALT, 1520, face="smile", acts=[("you're a Walt", "cheer", "grin")]), E("label", 400, 300, 1.2, at="you're a Zip", text="SCALPER", size=62), E("label", 960, 300, 1.2, at="you're a Dana", text="DAY TRADER", size=62), E("label", 1520, 300, 1.2, at="you're a Walt", text="SWING TRADER", size=62)]),
 S(OUT, "And there's a fourth type. This is Barb. Barb bought a boring index fund, years ago, and forgot the password.",
   [P(dict(shirt="#3f7fd6", pants="#3a3a46", hair="bun", hairc="#c9c9d3", glasses=True), 960, 1020, 1.5, face="happy", pose="wave"), E("big", 960, 210, at="This is Barb", text="INVESTOR", size=170, fill="#ffd23f", sfx="win")], pad=1.0),
 S(flat("#2e9e5b"), "If you still want to try, practice with fake money first. Only risk what you can afford to lose. Count your costs. Plan the exit. And never trade the rent.",
   [E("paper", 960, 540, 2.0, w=560, title="SCREENSHOT THIS", body="1. practice with fake money\n2. only risk what you can lose\n3. count every cost\n4. plan the exit first\n5. never trade the rent", size=42)], pad=1.4),
 S(flat("#2d6fb8", rays=True), "This is education, not advice, and Bob's Bananas isn't real. Subscribe. And tell us below. Are you a Zip, a Dana, a Walt, or a Barb?",
   [P(ZIP, 260, 1050, 1.1, face="grin", pose="wave"), P(DANA, 540, 1050, 1.1, face="grin", pose="wave"), P(WALT, 820, 1050, 1.1, face="grin", pose="wave"), E("subscribe", 540, 280, 1.15, at="Subscribe"), E("nextup", 1460, 560, 1.15, at="And tell us", title="POV: CASINO\nOWNER", c="#7b3fa0")], pad=5.0),
]
