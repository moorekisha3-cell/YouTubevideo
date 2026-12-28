"""Stay Silent On Winning The Lottery (US, comedy + general education)"""
from engine.core import E, Shot as S, Level
VOICE, SPEED = "am_michael", 1.08
META = dict(slug="lottery_silence", hud="PEOPLE WHO KNOW", count=True, music="lofi", chapter="RULE")

YOU = dict(shirt="#4a8f6d", pants="#3f5f9e", hair="short", hairc="#6b4632")
WIFE = dict(shirt="#ef8fb0", fit="dress", hair="long", hairc="#4a3022", phase=1.3)
MOM = dict(shirt="#8a4fc0", fit="dress", hair="bun", hairc="#c9c9d3", glasses=True, phase=.6)
DEREK = dict(shirt="#f4b73f", pants="#6b4632", hair="messy", hairc="#c98f3f", beard=True, phase=2)
BOSS = dict(shirt="#9aa3b5", pants="#23232c", fit="vest", hair="slick", hairc="#6b4632", phase=.8)
LAW = dict(shirt="#2d4f8a", pants="#23232c", fit="suit", hair="bun", hairc="#23232c", phase=.4)
TAX = dict(shirt="#c9a77a", pants="#3a3a46", fit="suit", hair="side", hairc="#9a9aac", glasses=True, phase=1.7)
ADV = dict(shirt="#3a3a46", pants="#3a3a46", fit="suit", hair="short", hairc="#c98f3f", phase=2.4)
SCAM = dict(shirt="#23232c", pants="#23232c", fit="hoodie", hair="short", hairc="#23232c", shades=True, phase=.2)
def P(d, x, y=1000, s=1.35, **k): return E("person", x, y, s, **{**d, **k})
def Ru(n, title, bg): return Level(n, title, spoken=f"Rule {('one','two','three','four','five','six','seven','eight')[n-1]}. {title}.", bg=bg)
HOME = ("room", dict(wall="#f3d9b1", floor="#b98a57", win=True)); NIGHT = ("room", dict(wall="#4c5a86", floor="#4a3f52", night=True))
OFF = ("office", {}); YARD = ("outdoor", dict(homes=True)); ROAD = ("outdoor", dict(road=True))
def flat(c, **k): return ("flat", dict(c=c, **(k or dict(dots=True))))

SHOTS = [
 S(NIGHT, "It's eleven oh four at night. You check the numbers. You check them again. You check them a third time, with your glasses on. You don't wear glasses.",
   [P(YOU, 560, face="flat", pose="hold", out="with your glasses"), P(YOU, 560, at="with your glasses", anim="none", face="shock", pose="hold", glasses=True), E("ticket", 1240, 560, 1.7), E("digital", 1620, 300, .7, text="11:04")], hud=1),
 S(flat("#ffb02f", rays=True), "You just won, one hundred million dollars.",
   [P(YOU, 480, 1050, 1.6, face="shock", acts=[("one hundred", "cheer", "grin")]), E("big", 1270, 520, at="one hundred", text="$100,000,000", size=160, fill="#5fd06f", anim="slam", sfx="win")], pad=.7),
 S(NIGHT, "Then your phone buzzes. It's your cousin Derek. He says, you up? Derek does not know. Derek can never know.",
   [P(YOU, 500, face="grin", acts=[("Then your", "stand", "shock"), ("Derek can never", "stand", "panic")]), E("phone", 1240, 600, 1.5, title="DEREK", body="you up?", ring=True, size=56, sfx="ding")], pad=.6),
 S(("outdoor", dict(night=True)), "This is how you win the lottery, and stay silent.",
   [P(YOU, 960, 1050, 1.3, face="shock", acts=[("stay silent", "stand", "flat")]), E("big", 960, 130, at=.1, text="STAY SILENT ON", size=130, sfx="whoosh"), E("big", 960, 310, at="stay silent", text="WINNING THE LOTTERY", size=170, fill="#ffd23f", anim="slam", sfx="thud")], cam="out", pad=1.0, hud="off"),

 Ru(1, "Tell Nobody", "#e5453a"),
 S(HOME, "Your first instinct, is to call your mom. So let's see how that goes.",
   [P(YOU, 620, face="grin", pose="phone", holding=("smallphone", 1.3, {})), E("bubble", 1240, 380, 1.2, at="call your mom", text="Mom? Are you\nsitting down?", tail=-1)]),
 S(HOME, "You tell mom. Mom tells one person. Her sister. And her sister runs a group chat.",
   [P(MOM, 480, face="shock", pose="phone", holding=("smallphone", 1.3, {}), acts=[("one person", "phone", "grin")]), E("phone", 1300, 600, 1.5, title="COUSINS (41)", body="omg\nOMG\nis this real", at="group chat", size=50, ring=True, sfx="ding")], hud=43),
 S(YARD, "By breakfast, there's a man on your lawn, who says he taught you to swim.",
   [E("house", 420, 880, .85), P(YOU, 760, 1010, 1.2, face="shock", pose="panic"), P(dict(shirt="#58a6ff", pants="#e5453a", hair="short", hairc="#e8e8ee"), 1300, 1010, 1.3, at="there's a man", face="grin", pose="wave"), E("bubble", 1560, 330, 1.1, at="who says", text="Remember me?\nThe pool?", tail=-1)], hud=212, pad=.6),
 S(flat("#2a3466"), "Now rewind. You don't call your mom. You love your mom. But a secret, is the one thing you can't buy back.",
   [E("clock", 960, 470, 2.0, spin=-700, out="You love"), P(YOU, 960, 1040, 1.5, at="You love", face="flat", anim="none"), E("label", 960, 180, 1.3, at="the one thing", text="can't be un-told", size=70, sfx="thud")], hud=1),

 Ru(2, "Protect the Paper", "#2d6fb8"),
 S(flat("#8fd3c4"), "That ticket is worth a hundred million dollars. And in many states, if it isn't signed, it belongs to whoever is holding it.",
   [E("ticket", 960, 520, 2.2), E("arrow", 250, 690, 1.4, at="if it isn't"), E("label", 960, 930, 1.2, at="whoever is", text="finders, keepers", size=66, sfx="sad")]),
 S(("outdoor", dict(night=True)), "Including, technically, a raccoon.",
   [E("raccoon", 760, 950, 1.9), E("ticket", 1270, 760, .9, sfx="ding")], hud=2, pad=.8),
 S(HOME, "So photograph both sides. Lock it somewhere safe. And ask a lawyer how to sign it. Because in some states, signing your own name, can make it harder to keep that name private.",
   [E("ticket", 560, 380, 1.0, move=("Lock it", 1400, 640, .55)), E("safe", 1400, 980, 1.5), P(YOU, 760, face="flat", pose="hold", acts=[("And ask", "phone", "smile")]), E("label", 560, 200, 1.1, at="both sides", text="photo: front + back", size=60, out="And ask"), E("label", 960, 180, 1.2, at="And ask", text="lawyer first, then sign", size=66)]),
 S(flat("#f7e3b8"), "You do have time. But not forever. Deadlines run from about ninety days, to a year, depending on where you bought it. After that, it's a bookmark.",
   [E("calendar", 560, 480, 1.6, text="90", top="DAYS", at="ninety"), E("calendar", 1360, 480, 1.6, text="365", top="DAYS", at="to a year"), E("label", 960, 180, 1.2, text="check your state's deadline", size=64), E("label", 960, 900, 1.3, at="a bookmark", text="$100,000,000 bookmark", size=70, sfx="sad")], pad=.5),

 Ru(3, "Be Extremely Boring", "#6d7488"),
 S(OFF, "On Monday, you go to work. Your boss says, we need to talk about your attitude, and the stapler budget. You say, absolutely, Keith.",
   [E("desk", 960, 1010, 1.3), P(BOSS, 1400, 960, face="angry", pose="point", flip=True), P(YOU, 480, 960, face="flat", acts=[("You say", "hips", "smile")]), E("bubble", 700, 230, 1.2, at="absolutely", text="Absolutely, Keith.", tail=-1)]),
 S(OFF, "You could buy Keith's house. You could buy Keith's street. You refill the stapler.",
   [P(YOU, 560, face="sly", acts=[("You refill", "hold", "flat")]), E("house", 1350, 860, .8, at="Keith's house"), E("label", 1350, 260, 1.2, at="Keith's street", text="KEITH STREET", size=66), E("label", 860, 420, 1.0, at="You refill", text="*click*", size=60, sfx="ding")], pad=.6),
 S(ROAD, "No sports car. No boat. No quitting by karaoke. Nothing says, ask me where I got the money, like a man in cargo shorts, in a Lamborghini.",
   [E("car", 1080, 930, 1.5, lambo=True, c="#ffd23f"), P(YOU, 420, face="grin", acts=[("Nothing says", "stand", "flat")]), E("cross", 1080, 790, 2.2, at="Nothing says", sfx="thud")]),
 S(ROAD, "So you drive the old one. The one that makes the noise.",
   [E("car", 960, 930, 1.6, broken=True), E("label", 1440, 520, 1.2, at="the noise", text="*the noise*", size=64, sfx="sad")], pad=.7),

 Ru(4, "Hire Three People", "#2e9e5b"),
 S(OFF, "Before you claim anything, you build a tiny team. One. A lawyer, who has handled big windfalls. Not Derek's friend, who does parking tickets.",
   [P(LAW, 560, face="smile", pose="hips"), E("label", 560, 300, 1.2, at="A lawyer", text="LAWYER", size=64), P(dict(shirt="#e5453a", pants="#6b4632", fit="vest", hair="slick", hairc="#23232c", shades=True), 1400, at="Not Derek's", face="grin", pose="wave"), E("cross", 1400, 640, 1.8, at="who does", sfx="thud")], hud=3),
 S(OFF, "Two. A tax pro. And three. A financial adviser, who is a fiduciary. That means, they have to put your interests first. Get it in writing.",
   [P(LAW, 380, face="smile"), P(TAX, 900, face="smile", at="A tax pro"), P(ADV, 1440, face="smile", at="A financial"), E("label", 380, 300, 1.1, text="LAWYER", size=60), E("label", 900, 300, 1.1, at="A tax pro", text="TAX PRO", size=60), E("label", 1440, 300, 1.1, at="fiduciary", text="FIDUCIARY", size=60)], hud=5),
 S(flat("#8a4fc0"), "All three are paid to keep quiet. Which already makes them better than Derek, who once live streamed a surprise party. To the surprise.",
   [P(DEREK, 620, 1050, 1.6, face="grin", pose="phone", holding=("smallphone", 1.3, {}), hat="party"), E("phone", 1350, 560, 1.4, title="LIVE", body="shhh\nhe's coming\nin!!", c="#e5453a", size=52, at="live streamed", sfx="ding")], pad=.7),

 Ru(5, "Hide Your Name, If You Can", "#3d4a66"),
 S(flat("#6c9bd2"), "Here's where it gets strange. Whether you can stay anonymous, depends on where you bought the ticket.",
   [E("ticket", 560, 540, 1.5), E("big", 1360, 520, at="depends", text="WHERE?", size=240, fill="#ffd23f", anim="slam", sfx="thud")]),
 S(flat("#6c9bd2"), "Some states let any winner stay secret. Some only protect you above a certain amount. Some let a trust, or a company, claim it for you. And in others, your name goes out to the public.",
   [E("label", 960, 200, 1.5, at=.1, text="1. any winner can stay secret", size=62), E("label", 960, 390, 1.5, at="Some only", text="2. secret above a set amount", size=62), E("label", 960, 580, 1.5, at="Some let a trust", text="3. a trust or company can claim", size=62), E("label", 960, 770, 1.5, at="And in others", text="4. your name goes public", size=62, fill="#ffb3aa", sfx="sad")]),
 S(OFF, "These rules keep changing. So ask the lawyer, before you walk into the lottery office. Not after you're holding the giant check.",
   [P(LAW, 420, face="flat", pose="point"), P(YOU, 1200, face="grin", pose="cheer", at="giant check"), E("contract", 860, 560, .6, title="RULES", out="Not after"), E("paper", 1200, 760, 1.0, w=720, h=300, at="giant check", title="$100,000,000", lines=2, sfx="cash")], pad=.4),
 S(flat("#2a3466"), "One thing, though. You're hiding from cousins. You are never hiding from the I R S. They're the fifth person at the table, and they've already ordered.",
   [P(YOU, 480, face="smile", acts=[("never hiding", "stand", "worried")]), P(dict(shirt="#23232c", pants="#23232c", fit="suit", hair="slick", hairc="#23232c", shades=True), 1350, at="I R S", face="flat", pose="cross"), E("label", 1350, 300, 1.2, at="I R S", text="IRS", size=80, sfx="thud"), E("steak", 920, 860, 1.0, at="already ordered")], hud=6, pad=.6),

 Ru(6, "Shrink the Number", "#e58f3a"),
 S(flat("#f7e3b8"), "The billboard says a hundred million. That's if you take it slowly, in thirty payments. If you want it all now, you get the cash value. Let's say, forty-five million.",
   [E("bars", 960, 900, 1.7, items=(("$100M", 1.0, "#5aa0ff"), ("$45M", .45, "#4fbf60"))), E("label", 798, 965, text="billboard", size=54), E("label", 1122, 965, at="cash value", text="cash value", size=54)]),
 S(flat("#f7e3b8"), "Then, twenty-four percent is held back for federal tax. But the top rate is thirty-seven. So a second, bigger surprise shows up, at tax time.",
   [E("paper", 560, 560, 1.4, title="TAX, PART 1", body="held back:\n24%\n\n$10.8 million", size=60), E("paper", 1360, 560, 1.4, at="top rate", title="TAX, PART 2", body="top rate:\n37%\n\nabout $5.8M\nmore", size=56, sfx="sad")]),
 S(flat("#2e9e5b", rays=True), "You're left with about twenty-eight million. Before state tax. Which is still wonderful. It's just not a hundred. So don't spend like it's a hundred.",
   [P(YOU, 420, 1050, 1.5, face="smile"), E("big", 1200, 480, at=.3, text="$28 MILLION", size=230, fill="#5fd06f", anim="slam", sfx="cash"), E("label", 1200, 760, 1.3, at="Before state", text="before state tax", size=66)], pad=.4),

 Ru(7, "Prepare for the Cousins", "#c8402f"),
 S(YARD, "If this ever leaks, everybody will have an idea. Derek has one already, and he doesn't even know yet. It's a gym. For dogs. Upstairs from his other idea, which was a restaurant. Also for dogs.",
   [P(YOU, 480, face="flat"), P(DEREK, 1100, face="grin", pose="cheer", at="Derek has one"), E("bubble", 1500, 320, 1.2, at="For dogs", text="PLANET\nFETCHNESS", tail=-1, sfx="ding")], pad=.6),
 S(HOME, "You need one sentence, and you say it to everyone. My adviser handles all of that. It's polite. It's boring. And it isn't a no, from you.",
   [P(YOU, 560, face="smile", acts=[("My adviser", "shrug", "happy")]), E("bubble", 1240, 400, 1.7, at="My adviser", text="My adviser handles\nall of that.", tail=-1)]),
 S(flat("#8fd3c4"), "If you do want to help family, plan it. In twenty twenty-seven, you can give any one person up to twenty thousand dollars, without filing a gift tax return. Bigger gifts are allowed. They just come with paperwork.",
   [E("cash", 620, 840, 1.7), E("money", 620, 470, 1.3, at="twenty thousand", text="$20,000 each", sfx="cash"), E("label", 620, 270, 1.2, at="In twenty", text="2027, per person", size=64), E("paper", 1380, 540, 1.35, at="Bigger gifts", title="FORM 709", body="bigger gift?\n\nfile this", size=62)]),
 S(flat("#2a3466"), "And watch for scammers. Some even pretend to be real lottery winners online, giving away money. If a stranger offers you fifty thousand dollars, for a small fee, that's not a winner. That's a guy named Trevor.",
   [P(SCAM, 520, 1040, 1.5, face="sly", pose="phone", holding=("smallphone", 1.3, {})), E("phone", 1320, 580, 1.5, title="\"WINNER\"", body="I won!\nfree $50K\n(fee: $200)", size=46, c="#8a4fc0", at="pretend", sfx="ding"), E("label", 520, 220, 1.3, at="Trevor", text="TREVOR", size=70, sfx="thud")], pad=.6),

 Ru(8, "Silent, Not Lonely", "#ef6f9a"),
 S(HOME, "Now, there's one person we skipped. Your wife. Staying silent, does not mean hiding it from your spouse. She's going to notice the lawyer.",
   [P(YOU, 620, face="worried"), P(WIFE, 1240, at="Your wife", face="flat", pose="cross"), E("label", 1240, 290, 1.2, at="She's going", text="has noticed the lawyer", size=62, sfx="ding")], hud=7),
 S(HOME, "So you sit her down. You tell her everything. She's quiet for a long time. Then she says, is this why you've been so nice to Keith?",
   [E("couch", 1000, 970, 1.6), E("person", 840, 890, 1.3, pose="sit", face="worried", **YOU), E("person", 1180, 890, 1.3, pose="sit", face="flat", acts=[("Then she", "sit", "sly")], **WIFE), E("bubble", 1500, 280, 1.2, at="is this why", text="...is this why\nyou've been nice\nto Keith?", tail=-1)], pad=.7),
 S(flat("#6c9bd2"), "You may have heard, that seventy percent of lottery winners go broke. The group that number gets pinned on, says it never did that research. In a big Swedish study, winners mostly spent it slowly, over many years.",
   [E("big", 620, 340, text="70% GO BROKE", size=120, fill="#ff5a4f"), E("stamp", 620, 640, 1.3, at="says it never", text="NOT PROVEN", anim="slam", sfx="thud"), E("jar", 1420, 880, 1.7, text="SLOWLY", fillp=.8, at="In a big")]),
 S(flat("#6c9bd2"), "So the money doesn't have to ruin you. Rushing might. Park it somewhere safe. Pay off what you owe. And make no giant decisions, for six months.",
   [E("safe", 460, 960, 1.4), E("label", 1240, 260, 1.4, at="Park it", text="1. park it", size=66), E("label", 1240, 450, 1.4, at="Pay off", text="2. pay off debts", size=66), E("label", 1240, 640, 1.4, at="make no", text="3. wait six months", size=66)]),

 S(ROAD, "One year later. Same street. Same car. It still makes the noise. But there's no mortgage. No boss named Keith. And nobody on the lawn.",
   [E("car", 1100, 930, 1.5, broken=True), P(YOU, 420, face="smile", acts=[("But there's", "hips", "happy")]), E("big", 960, 200, text="ONE YEAR LATER", size=130, fill="#ffd23f")]),
 S(("room", dict(wall="#ffd3c2", floor="#7a4a44", stripes=True, win=True)), "You meet Derek for lunch. When the bill comes, he grabs it. I've got this one, he says. I know things are tight.",
   [E("desk", 960, 1000, 1.1, w=700), P(YOU, 420, face="smile", acts=[("I know things", "stand", "shock")]), P(DEREK, 1480, face="smile", pose="shake", flip=True, acts=[("I've got", "shake", "grin")]), E("steak", 960, 770, .7), E("bubble", 1180, 270, 1.2, at="I've got", text="I got this one.\nI know things\nare tight.", tail=1)], pad=1.0),
 S(("room", dict(wall="#ffd3c2", floor="#7a4a44", stripes=True, win=True)), "And for one second. You almost tell him.",
   [P(YOU, 960, 1090, 1.9, face="worried", acts=[("You almost", "stand", "smile")])], cam="push", pad=1.6),
 S(flat("#2e9e5b"), "So here's your list. Tell nobody. Lock up the ticket. Hire three people. Learn your state's rules. Plan on the smaller number. And wait.",
   [E("paper", 960, 540, 2.0, w=560, title="SCREENSHOT THIS", body="1. tell nobody (except spouse)\n2. photograph + lock up ticket\n3. lawyer, tax pro, fiduciary\n4. learn your state's rules\n5. plan on the smaller number\n6. wait six months", size=40)], pad=1.4),
 S(flat("#2d6fb8", rays=True), "The odds of a jackpot like this are around one in three hundred million, so please, don't make it your retirement plan. This is education, not advice. Subscribe. And if you do win. Don't tell us.",
   [E("raccoon", 500, 1000, 1.6, crown=True), E("subscribe", 500, 280, 1.15, at="Subscribe"), E("label", 1350, 300, 1.3, at="one in three", text="1 in ~300,000,000", size=66, out="Subscribe"), E("nextup", 1400, 560, 1.25, at="Subscribe", title="POV: CASINO\nOWNER", c="#7b3fa0")], pad=5.0, hud="off"),
]
