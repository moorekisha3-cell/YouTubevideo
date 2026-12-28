"""What They Don't Tell You About Paying Off Your Mortgage (US, general education)"""
from engine.core import E, Shot as S, Level
VOICE, SPEED = "am_michael", 1.08
META = dict(slug="paying_off_mortgage", hud="YOU STILL OWE", music="lofi", chapter="SECRET")

YOU = dict(shirt="#4a8f6d", pants="#3f5f9e", hair="short", hairc="#9a9aac", glasses=True)
WIFE = dict(shirt="#ef8fb0", fit="dress", hair="bun", hairc="#c98f3f", phase=1.3)
BANK = dict(shirt="#2d4f8a", pants="#23232c", fit="suit", hair="slick", hairc="#23232c", phase=.8)
DOUG = dict(shirt="#f4b73f", pants="#6b4632", hair="side", hairc="#a8503c", hat="cap", beard=True, phase=2)
CARL = dict(shirt="#8a4fc0", pants="#3a3a46", hair="messy", hairc="#d9d9e0", old=True, phase=2.6)
CROOK = dict(shirt="#23232c", pants="#23232c", hair="short", hairc="#23232c", hat="beanie", shades=True, phase=.3)
def P(d, x, y=1000, s=1.35, **k): return E("person", x, y, s, **{**d, **k})
def Sec(n, title, bg): return Level(n, title, spoken=f"Secret number {('one','two','three','four','five','six','seven','eight')[n-1]}. {title}.", bg=bg)
HOME = ("room", dict(wall="#f3d9b1", floor="#b98a57", win=True)); NIGHT = ("room", dict(wall="#4c5a86", floor="#4a3f52", night=True))
OFF = ("office", {}); YARD = ("outdoor", dict(homes=True))
def flat(c, **k): return ("flat", dict(c=c, **(k or dict(dots=True))))

SHOTS = [
 S(HOME, "You just made the last payment on your house. Thirty years. Three hundred and sixty payments. You wait for the confetti.",
   [P(YOU, 620, face="smile", acts=[("You wait", "cheer", "grin")]), P(WIFE, 1000, face="smile", acts=[("You wait", "cheer", "grin")]), E("laptop", 1500, 860, 1, body="PAID"), E("big", 960, 230, at="Three hundred", text="360 / 360", size=170, fill="#5fd06f")], hud=0),
 S(HOME, "Nothing happens. No parade. No phone call. And two weeks later, you get a bill.",
   [P(YOU, 620, pose="cheer", face="flat", acts=[("No parade", "stand", "flat"), ("you get a bill", "panic", "shock")]), P(WIFE, 1000, face="flat"), E("envelope", 1450, 560, 1.4, at="two weeks", anim="drop", sfx="thud")], pad=.5),
 S(("outdoor", dict(sky="#9fdcf5")), "This is what they don't tell you, about paying off your mortgage.",
   [E("house", 960, 860, 1.05), E("big", 960, 130, at=.1, text="WHAT THEY DON'T TELL YOU ABOUT", size=92, sfx="whoosh"), E("big", 960, 890, at="paying off", text="PAYING OFF\nYOUR MORTGAGE", size=150, fill="#ffd23f", anim="slam", sfx="thud")], cam="out", pad=1.2, hud="off"),

 Sec(1, "You Buy It Twice", "#e5453a"),
 S(OFF, "Rewind. You borrow three hundred thousand dollars, at six and a half percent. Your payment is about nineteen hundred dollars a month.",
   [E("desk", 1000, 1010, 1.4), P(BANK, 1450, 960, face="grin", pose="shake", flip=True), P(YOU, 460, 960, face="smile", hairc="#4a3022", glasses=False), E("contract", 980, 540, .8, title="30 YEARS"), E("money", 980, 220, 1.1, at="nineteen hundred", text="$1,896 / month", up=False)], hud=300000),
 S(flat("#f7e3b8"), "In month one, sixteen hundred and twenty-five of that is interest. Two hundred and seventy-one dollars goes toward the actual house. That's roughly, one closet door.",
   [E("bars", 660, 930, 1.6, items=(("$1,625", 1.05, "#e5453a"), ("$271", .175, "#4fbf60"))), E("label", 505, 985, text="interest", size=50), E("label", 815, 985, text="your house", size=50), E("door", 1450, 900, 1.2, at="one closet", anim="drop", sfx="thud")], hud=299729),
 S(YARD, "Over thirty years, you'll pay about three hundred and eighty-three thousand dollars, in interest alone. You buy the house twice. You get to live in one of them.",
   [E("house", 560, 900, 1.0), E("house", 1360, 900, 1.0, c="#c9c9d3", at="You buy the house twice"), E("money", 960, 200, 1.1, at="three hundred", text="$382,633 INTEREST", up=False, sfx="cash"), E("cross", 1360, 640, 1.8, at="You get to live", sfx="sad")], pad=.6),

 Sec(2, "Two Words Save You a Fortune", "#2e9e5b"),
 S(HOME, "So you add two hundred dollars a month. That's it. The loan ends about seven years early, and you keep around a hundred and three thousand dollars.",
   [P(YOU, 480, face="smile", pose="hips", acts=[("and you keep", "cheer", "grin")]), E("bill", 960, 420, 1.3, at="two hundred", sfx="cash"), E("label", 960, 560, at="two hundred", text="+$200 / month", size=70), E("calendar", 1500, 420, 1.3, at="about seven", text="-7", top="YEARS"), E("money", 1300, 800, 1.2, at="a hundred and three", text="$103,000 SAVED")]),
 S(OFF, "But extra money doesn't always go where you think. Some servicers treat it as an early payment, for next month.",
   [P(BANK, 1300, face="sly", pose="shrug", talk=("Some", -.2)), P(YOU, 520, face="flat", acts=[("Some servicers", "shrug", "worried")]), E("calendar", 900, 330, 1.2, at="for next", text="NEXT", top="MONTH")]),
 S(flat("#2e9e5b", rays=True), "So you use two words. Principal only. Then you check the next statement, to make sure it worked.",
   [E("big", 960, 420, at="Principal only", text="PRINCIPAL ONLY", size=230, fill="#ffd23f", anim="slam", sfx="thud"), E("label", 960, 720, 1.2, at="Then you check", text="...then check your statement", size=64)], hud=182000),
 S(flat("#c9a77a"), "Trust the system, the way you'd trust a raccoon with a sandwich.",
   [E("raccoon", 700, 930, 1.9), E("sandwich", 1330, 700, 1.3, bite=True, at="a sandwich", sfx="ding")], pad=.7),

 Sec(3, "The Tax Break You Don't Have", "#e58f3a"),
 S(YARD, "At a barbecue, your brother-in-law Doug stops you. Don't pay it off, Doug says. You'll lose the tax write-off.",
   [E("grill", 960, 980, 1.3), P(DOUG, 1400, face="flat", pose="point", flip=True, talk=("Don't pay", -.2)), P(YOU, 500, face="flat", acts=[("You'll lose", "stand", "worried")]), E("bubble", 1330, 250, 1.1, at="Don't pay", text="You'll lose the\nwrite-off!", tail=1)], hud=96000),
 S(flat("#8fd3c4"), "Here's what Doug missed. You only get that deduction if you itemize. And for twenty twenty-six, a married couple filing jointly already gets a standard deduction of thirty-two thousand, two hundred dollars. It's even higher if you're sixty-five or older.",
   [E("paper", 520, 540, 1.35, title="TAX RETURN", body="itemize?\n\n[  ] yes\n[  ] no", size=62), E("label", 1330, 360, 1.2, at="And for", text="standard deduction\n2026, married, joint", size=60), E("money", 1330, 640, 1.5, at="thirty-two thousand", text="$32,200", sfx="cash")]),
 S(HOME, "If your deductions don't add up to more than that, the mortgage write-off is worth zero.",
   [P(YOU, 520, face="flat", pose="read", acts=[("is worth zero", "shrug", "worried")]), E("big", 1280, 520, at="zero", text="$0", size=420, fill="#ff5a4f", anim="slam", sfx="thud")], pad=.5),
 S(flat("#f7e3b8"), "And even when it works, in the twenty-two percent bracket, you spend a dollar on interest, to save twenty-two cents on tax.",
   [E("bars", 960, 930, 1.6, items=(("$1.00", 1.05, "#e5453a"), ("$0.22", .25, "#4fbf60"))), E("label", 805, 985, text="you spend", size=50), E("label", 1115, 985, text="you save", size=50)]),
 S(("sky", {}), "Doug has been doing this for years. Doug also has a boat loan.",
   [E("boat", 960, 830, 2.2, name="S.S. WRITE-OFF"), P(DOUG, 940, 690, .95, face="grin", pose="wave")], pad=.7),

 Sec(4, "The Money Gets Stuck in the Walls", "#8a4fc0"),
 S(YARD, "This one really hurts people. Your neighbor Carl owed sixty thousand dollars. He had sixty thousand in savings. So he paid it all off.",
   [E("house", 1330, 880, .95, c="#d3b3e0"), P(CARL, 560, face="smile", acts=[("So he paid", "cheer", "grin")]), E("cash", 880, 940, 1.1, at="He had", n=7, out="So he paid"), E("money", 560, 260, 1.0, at="So he paid", text="SAVINGS: $0", up=False, sfx="cash")]),
 S(("basement", {}), "Carl felt incredible, for eleven days. Then the furnace died. And it turns out, you can't pay a furnace guy with a hallway.",
   [E("heater", 1300, 960, 1.5, broken=False, out="Then the"), E("heater", 1300, 960, 1.5, at="Then the", anim="none", sfx="thud"), P(CARL, 620, face="grin", pose="hips", acts=[("Then the", "panic", "shock"), ("And it", "sad", "sad")]), E("label", 960, 240, 1.1, at="with a hallway", text="1 hallway = $0", size=70)], pad=.5),
 S(HOME, "His money is in the walls now. To get it out, he has to sell, or borrow it back, at whatever rates are that day.",
   [E("cash", 420, 620, 1.0, n=4, rot=6), E("cash", 1480, 760, 1.0, n=4, rot=-5), E("cash", 1420, 300, .8, n=3), P(CARL, 900, face="worried", pose="shrug")]),
 S(flat("#6c9bd2"), "So before the big payoff, keep an emergency fund. Three to six months of expenses is the usual advice. And be careful pulling the money from a traditional I R A. That withdrawal usually counts as taxable income.",
   [E("jar", 520, 900, 1.9, text="3-6 MONTHS", fillp=.85), E("paper", 1360, 520, 1.3, at="And be careful", title="TRADITIONAL IRA", body="withdraw\n$60,000", size=60), E("stamp", 1360, 790, .9, at="taxable", text="TAXABLE", anim="slam", sfx="thud")]),
 S(flat("#f7e3b8"), "And look at your rate. If your loan costs three percent, and safe savings pay four, rushing can cost you money. If your loan is at seven, paying it down is very hard to beat.",
   [P(YOU, 960, face="flat", pose="shrug", acts=[("rushing", "stand", "worried"), ("paying it down", "cheer", "grin")]), E("label", 400, 330, 1.5, at="three percent", text="loan 3%\nsavings 4%", size=70), E("big", 400, 640, at="rushing", text="SLOW DOWN", size=120, fill="#ffd23f"), E("label", 1520, 330, 1.5, at="is at seven", text="loan 7%\nsavings 4%", size=70), E("big", 1520, 640, at="paying it down", text="ATTACK", size=140, fill="#5fd06f", sfx="ding")]),

 Sec(5, "Your Balance Is Not the Number", "#2d6fb8"),
 S(HOME, "You're almost done. Your statement says you owe nine thousand, two hundred dollars. So you send, nine thousand, two hundred dollars. Wrong.",
   [E("paper", 1350, 520, 1.3, title="STATEMENT", body="Balance:\n\n$9,200", size=80), P(YOU, 560, face="smile", pose="read", acts=[("So you send", "cheer", "grin"), ("Wrong", "stand", "shock")]), E("cross", 1350, 560, 1.7, at="Wrong", sfx="sad")], hud=9200),
 S(flat("#2a3466"), "Interest builds up every single day, until your money lands. The number you need is called the payoff amount. It's the balance, plus that interest, plus any fees.",
   [E("clock", 460, 420, 1.7, spin=260), E("paper", 1300, 540, 1.45, at="The number you", title="PAYOFF AMOUNT", body="balance\n+ daily interest\n+ any fees", size=58)]),
 S(OFF, "Ask for it in writing. Your servicer generally has seven business days to send it. And ask if there's a prepayment penalty. Most loans don't have one. Find out before. Not after.",
   [P(YOU, 480, face="smile", pose="phone", holding=("smallphone", 1.3, {}), talk=("Ask for", "Your servicer")), P(BANK, 1450, face="flat", pose="phone", holding=("smallphone", 1.3, {})), E("calendar", 960, 380, 1.4, at="seven business", text="7", top="BUS. DAYS"), E("label", 960, 740, at="prepayment", text="prepayment penalty?", size=66)]),
 S(flat("#ffb02f", rays=True), "You send the right number. And the balance finally says, zero.",
   [P(YOU, 620, 1050, 1.6, face="smile", acts=[("zero", "cheer", "grin")]), E("big", 1330, 520, at="zero", text="$0.00", size=300, fill="#5fd06f", anim="slam", sfx="win")], hud=0, pad=.8),

 Sec(6, "The Bills Come Home", "#c96f4a"),
 S(HOME, "For years, your lender may have collected your property tax and home insurance, inside your payment. That's called escrow. Now it's over.",
   [E("jar", 960, 940, 1.7, text="ESCROW", fillp=.7), P(BANK, 480, face="smile", pose="point", acts=[("Now it's", "wave", "grin")]), E("label", 1450, 420, at="property tax", text="property tax", size=64), E("label", 1450, 580, at="home insurance", text="home insurance", size=64)]),
 S(("outdoor", {}), "Both bills come straight to you. And the county does not care that you're celebrating. Stop paying property tax, and you can lose a house, that's completely paid for.",
   [E("mailbox", 1330, 960, 1.4), P(YOU, 620, hat="party", face="smile", acts=[("And the county", "stand", "flat"), ("you can lose", "panic", "panic")]), E("big", 960, 200, at="you can lose", text="YES, REALLY", size=140, fill="#ff5a4f", sfx="thud")]),
 S(flat("#8fd3c4"), "The good news. Whatever is left in escrow is yours. The servicer generally has twenty business days to send it back.",
   [E("jar", 560, 900, 1.8, text="ESCROW", fillp=.6), E("arrow", 800, 640, 1.2, at="is yours"), P(YOU, 1350, face="smile", at="is yours", acts=[("The servicer", "cheer", "grin")]), E("label", 960, 260, 1.1, at="twenty business", text="within 20 business days", size=66)]),
 S(HOME, "So make your own escrow. Move a little into savings every month. Call your insurer, and have the lender taken off the policy. And ask your county about senior exemptions. They usually won't call you.",
   [P(YOU, 460, face="smile", pose="phone", holding=("smallphone", 1.3, {})), E("paper", 1330, 530, 1.5, title="TO DO", body="save monthly\nfor taxes\ncall insurer\nask about senior\nexemptions", size=50)]),

 Sec(7, "The Bank Still Has a Claim", "#6d7488"),
 S(OFF, "Here's a strange one. You paid. But on paper, there's still a claim on your house. It's called a lien. And somebody has to file a release with the county, to erase it.",
   [E("house", 1330, 860, .85), P(YOU, 480, face="flat", acts=[("But on paper", "shrug", "worried")]), E("stamp", 1330, 560, 1.1, at="a lien", text="LIEN", anim="slam", sfx="thud"), E("label", 760, 260, 1.1, at="file a release", text="needs: release of lien", size=62)]),
 S(("store", dict(name="COUNTY RECORDS")), "Usually, that happens. Sometimes, it gets lost. And you find out ten years later, in the middle of selling the place.",
   [P(YOU, 480, old=True, face="smile", acts=[("And you find", "panic", "shock")]), E("contract", 1300, 700, .9, title="???", at="it gets lost"), E("label", 960, 260, 1.1, at="ten years", text="10 years later...", size=70)]),
 S(("sky", {}), "By then, the bank's been bought twice. The man who handled your file is retired. He's on a boat. With Doug.",
   [E("boat", 960, 830, 2.2, name="S.S. WRITE-OFF"), P(dict(BANK, hair="side", hairc="#e8e8ee"), 780, 690, .95, face="happy", pose="wave", old=True, shades=True), P(DOUG, 1120, 690, .95, at="With Doug", face="grin", pose="cheer", sfx="ding")], pad=.7),
 S(HOME, "So, two or three months after payoff, check with your county recorder. Get a copy of the release. Put it somewhere fireproof.",
   [E("safe", 1400, 960, 1.4), P(YOU, 560, face="smile", pose="hold"), E("paper", 830, 560, .65, at="Get a copy", title="RELEASED", lines=5, sfx="ding", move=("Put it", 1400, 660, .8))]),

 Sec(8, "Strangers Know Before Your Friends Do", "#3d4a66"),
 S(("outdoor", {}), "That release is a public record. And some people read those for a living. First come the letters. They look official. They offer you a copy of your own deed, for ninety-nine dollars.",
   [E("mailbox", 600, 960, 1.4), E("paper", 1330, 520, 1.4, at="First come", title="FINAL NOTICE", body="get YOUR deed!\n\nonly $99", size=62, fill="#ffe98a", sfx="whoosh")]),
 S(("store", dict(name="COUNTY RECORDS")), "Your county will usually give you one, for a few bucks.",
   [P(dict(shirt="#4fbf60", fit="dress", hair="long", hairc="#23232c"), 1200, face="smile", pose="shake", flip=True), P(YOU, 560, face="smile"), E("paper", 890, 620, .45, title="DEED", lines=4)], pad=.4),
 S(("street", {}), "Then there's the rare one, that's much worse. The F B I has warned about criminals who look for homes with no mortgage, pretend to be the owner, and try to sell them.",
   [E("house", 1300, 880, .95, sign="FOR SALE"), P(CROOK, 500, face="sly", pose="stand", acts=[("pretend", "hips", "sly")]), E("bubble", 640, 260, 1.1, at="pretend", text="Hi! I'm...\n*checks notes*\n...you.")]),
 S(HOME, "Don't panic. Many counties have a free alert, that tells you when something is filed in your name. Sign up. It takes about five minutes.",
   [E("phone", 1250, 620, 1.35, title="COUNTY", body="Alerts: ON\n\ncost: $0", c="#4fbf60", at="a free alert", anim="up", sfx="ding", size=52), P(YOU, 560, face="worried", acts=[("a free alert", "hips", "smile")])], pad=.5),

 S(HOME, "So is it worth it? Here's the honest part. On a spreadsheet, it's sometimes a tie. Sometimes, investing wins.",
   [P(YOU, 520, face="flat", pose="shrug"), E("chart", 1330, 520, 1.3, at="On a spreadsheet")]),
 S(NIGHT, "But a spreadsheet has never been awake at three in the morning, doing math on the ceiling.",
   [E("sleeper", 800, 960, 1.35, face="tired", hair="short", hairc="#9a9aac"), E("digital", 1500, 760, .9, text="3:00"), E("big", 760, 260, at="doing math", text="1,896 x 12 = ???", size=110, fill="#a9b8e8")], pad=.5, hud="off"),
 S(HOME, "Then the first of the month comes. And nothing leaves your account. You check twice. Your credit score may even dip a few points. You finished the biggest loan of your life, and the computer is disappointed in you.",
   [E("calendar", 380, 420, 1.3, text="1", top="PAYMENT"), P(YOU, 880, face="flat", acts=[("You check", "read", "flat"), ("and the computer", "shrug", "happy")]), E("laptop", 1490, 870, 1.05, body="SCORE\n-6  :(", at="Your credit"), E("money", 880, 230, 1.0, at="nothing leaves", text="-$0", sfx="ding", out="Your credit")], hud=0),
 S(("room", dict(wall="#ffe3c0", floor="#b98a57", win=True)), "You make coffee. You look at the kitchen. The ugly tile. The door that sticks. And it hits you. That's your ugly tile. That's your door.",
   [E("door", 1500, 850, 1.25, c="#c96f4a"), E("coffee", 1050, 870, 1.0), P(YOU, 560, face="flat", acts=[("And it hits", "stand", "smile"), ("That's your door", "hips", "happy")]), P(WIFE, 830, face="smile")], cam="push", pad=1.2),
 S(flat("#2e9e5b"), "So here's your list. Payoff amount, in writing. Emergency fund, first. Taxes and insurance, on you. Lien release, on file. County alert, on.",
   [E("paper", 960, 540, 2.0, w=560, title="SCREENSHOT THIS", body="1. payoff amount in writing\n2. emergency fund first\n3. taxes + insurance on you\n4. lien release on file\n5. county alert ON", size=42)], pad=1.4),
 S(flat("#2d6fb8", rays=True), "This is general education, not personal advice, so check the details for your loan and your state. If it helped, subscribe. And somebody, please check on Doug.",
   [E("subscribe", 500, 330, 1.15, at="subscribe"), P(DOUG, 560, 1050, 1.2, face="grin", pose="wave"), E("nextup", 1400, 560, 1.25, at="If it helped", title="MORE MONEY\nSECRETS", c="#2e9e5b")], pad=5.0, hud="off"),
]
