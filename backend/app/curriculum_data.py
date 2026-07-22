"""
The Billion-Dollar Syllabus — curriculum source data.

Transcribed from the program artifact (8 modules, 16 weeks). Consumed by
scripts/seed.py to populate the modules/assignments tables. Edit this file
and re-run the seed script to change curriculum content.
"""

MODULES = [
    {
        "number": 1,
        "slug": "think-from-first-principles",
        "title": "Think From First Principles",
        "faculty": "Elon Musk · Jeff Bezos",
        "lede": (
            "Billion-dollar outcomes start with a reasoning upgrade, not a business "
            "idea. Two tools first: reasoning from physics-level truths instead of "
            "analogy, and making irreversible life decisions with a long lens."
        ),
        "week_start": 1,
        "week_end": 2,
        "videos": [
            {"title": "The First Principles Method Explained", "url": "https://www.youtube.com/watch?v=NV3sBlRgzTI", "presenter": "Elon Musk"},
            {"title": "Elon Musk Explains First-Principles Thinking", "url": "https://www.youtube.com/watch?v=6LQKk02pgmY", "presenter": "interview clip"},
            {"title": "The Bezos Regret Minimization Framework", "url": "https://sahilbloom.substack.com/p/the-bezos-regret-minimization-framework", "presenter": "reading"},
        ],
        "core_lessons": [
            {"title": "Boil it to physics.", "body": 'Reason down to fundamental truths ("what is a battery actually made of, and what do those commodities cost?") and rebuild up — instead of reasoning by analogy ("batteries have always been expensive").'},
            {"title": "Analogy is a cost-copying machine.", "body": "Most industries price by tradition. First-principles thinkers find the 10x gap between what something costs and what it must cost."},
            {"title": "Minimize regret at 80.", "body": 'Bezos left a top Wall Street job for an internet bookstore by asking one question: "At 80, will I regret not trying this?" Use it for every irreversible decision.'},
        ],
        "naija_context": [
            "Nigeria's biggest fortunes came from exactly this move. Dangote looked at cement — imported for decades \"because Nigeria can't manufacture\" — broke it into limestone, energy, and logistics, and built backward integration into the largest cement producer in Africa, then repeated it with the refinery. Paystack looked at \"online payments in Nigeria are just hard\" and rebuilt the stack from the API up; Stripe bought them for over $200M.",
            "Your week-1 live call maps the tradition-markups around you: diesel-priced logistics, import-priced software services, \"that's how banks do it\" processes. Nigeria's infrastructure gaps are first-principles opportunities wearing frustration costumes.",
        ],
        "assignment": {
            "prompt": "Pick one expensive thing in a Nigerian market you know personally. Break its price into raw components. Write one page: where is the tradition-markup, and what would a first-principles rebuild cost?",
            "due_note": "Due Friday, week 2 · reviewed in writing by your mentor",
            "due_week": 2,
        },
    },
    {
        "number": 2,
        "slug": "the-laws-of-wealth",
        "title": "The Laws of Wealth",
        "faculty": "Naval Ravikant",
        "lede": (
            "The single densest free text on getting rich is Naval's \"How to Get "
            "Rich (without getting lucky)\" — and it lives on YouTube. This module "
            "is the philosophical spine of the whole course."
        ),
        "week_start": 3,
        "week_end": 4,
        "videos": [
            {"title": "How To Get Rich — Principles of Wealth Creation", "url": "https://www.youtube.com/watch?v=5oNcoj4G0xc", "presenter": "Naval Ravikant"},
            {"title": "How To Get Rich Without Luck", "url": "https://www.youtube.com/watch?v=6Mya4C3Yr7I", "presenter": "Naval Ravikant"},
            {"title": "The Almanack of Naval Ravikant (summary)", "url": "https://www.youtube.com/watch?v=r8K3ya8dwt8", "presenter": "Eric Jorgenson"},
        ],
        "core_lessons": [
            {"title": "Seek wealth, not money.", "body": "Wealth is assets that earn while you sleep. A salary — even a huge one — is renting out your time, and rented time never compounds."},
            {"title": "Specific knowledge.", "body": "Get world-class at something that feels like play to you and work to others. It can't be taught in school, so it can't be outsourced or automated away."},
            {"title": "Leverage is the multiplier.", "body": "Four kinds: labor (oldest), capital (needs permission), and the two permissionless ones — code and media. A product or a video works for you while you sleep, at zero marginal cost."},
            {"title": "Productize yourself.", "body": "The formula in two words: find your specific knowledge, apply leverage, and take accountability under your own name."},
            {"title": "Play long-term games with long-term people.", "body": "All returns in life — wealth, relationships, knowledge — come from compound interest, and compounding needs decades of iterated trust."},
        ],
        "naija_context": [
            "Code and media leverage are the great equalizers for Nigerians precisely because they're permissionless: no visa, no capital, no gatekeeper. A developer in Surulere and one in San Francisco push to the same GitHub and publish to the same YouTube. The strategic move this module drills: earn in dollars, spend in naira. Remote contracts, SaaS sold globally, and exported services convert Nigeria's cost of living from a handicap into an arbitrage.",
            "The week-3 live call is a leverage audit: where each cohort member currently sits on labor/capital/code/media, and the fastest path to a permissionless lever given NEPA, data costs, and time zones.",
        ],
        "assignment": {
            "prompt": "Write your personal wealth equation: (1) your specific knowledge — what do you do that feels like play but looks like work? (2) which of the four levers you currently use, (3) which permissionless lever you're leaving idle, and (4) your dollar-earning channel — current or planned.",
            "due_note": "Due Friday, week 4 · presented to your accountability partner on Sunday",
            "due_week": 4,
        },
    },
    {
        "number": 3,
        "slug": "your-first-10k",
        "title": "Your First $10K — Skills Before Scale",
        "faculty": "Alex Hormozi",
        "lede": (
            "Nobody skips to a billion. Hormozi (built and sold Gym Launch, now "
            "runs Acquisition.com at ~$250M+/yr) teaches the unglamorous ladder: "
            "sell something small, to real people, embarrassingly soon."
        ),
        "week_start": 5,
        "week_end": 6,
        "videos": [
            {"title": "Turn $0 to $10K With This Step-by-Step Formula", "url": "https://www.youtube.com/watch?v=Kl-I7sUcAOY", "presenter": "Alex Hormozi"},
            {"title": "It's So Easy to Get Rich", "url": "https://www.youtube.com/watch?v=QiGpqb43y6E", "presenter": "Alex Hormozi"},
        ],
        "core_lessons": [
            {"title": "Sell before you build.", "body": "Your first product is a promise to a specific person with a painful problem. Collect money, then deliver manually. Revenue is the only real validation."},
            {"title": "Do things that don't scale.", "body": "The first ten customers come from direct outreach, warm intros, and over-delivering absurdly — never from ads or \"launching.\""},
            {"title": "Stack income-producing skills.", "body": "Sales, copywriting, and building product are the trio. Each skill you add multiplies (not adds to) your earning power."},
            {"title": "Volume beats perfection.", "body": "The gap between you and the outcome is usually 100x more attempts, not a better plan."},
        ],
        "naija_context": [
            "$10K hits different here — it's over ₦15M, a year of a good Lagos tech salary. The module's Nigerian playbook covers the three client pools in order of accessibility: diaspora clients (Nigerians abroad who need trusted execution at home — churches, schools, family businesses), direct foreign clients (remote contracts, productized services, niche B2B outreach), and local businesses with dollar problems (import/export, hospitality, anyone serving foreigners).",
            "Rails workshop on the week-5 call: receiving dollars via domiciliary accounts, Grey/Geegpay, Payoneer; charging locally via Paystack and Flutterwave; invoicing and pricing in USD without scaring off clients.",
        ],
        "assignment": {
            "prompt": "Make one paid offer to a real human within 14 days — a service, an audit, a small tool, priced ≥ $100 (or ₦150K+ locally). The grade is binary: money moved or it didn't. If it didn't, write down the exact sentence where the \"no\" happened and revise the offer, not the dream.",
            "due_note": "Due Friday, week 6 · outreach scripts torn down live on the call",
            "due_week": 6,
        },
    },
    {
        "number": 4,
        "slug": "build-something-people-want",
        "title": "Build Something People Want",
        "faculty": "Sam Altman · Y Combinator",
        "lede": (
            "Nearly every self-made billionaire under 60 owns equity in a company "
            "they compounded. Y Combinator's free Startup School is the closest "
            "thing to a formal degree in doing that, and its keystone lecture is "
            "19 minutes long."
        ),
        "week_start": 7,
        "week_end": 9,
        "videos": [
            {"title": "How to Succeed with a Startup", "url": "https://www.youtube.com/watch?v=0lJKucu6HJc", "presenter": "Sam Altman"},
            {"title": "YC Startup Library (work through the essentials track)", "url": "https://www.ycombinator.com/library/89-how-to-succeed-with-a-startup", "presenter": "Y Combinator"},
        ],
        "core_lessons": [
            {"title": "The only lesson that matters:", "body": "build a product so good people spontaneously tell their friends. Word-of-mouth growth is the signature of every giant company; everything else is commentary."},
            {"title": "100 people who love you beat 100,000 who like you.", "body": "Depth of love, not breadth of use, predicts the billion-dollar curve — love converts to retention and evangelism."},
            {"title": "Be an evangelical founder.", "body": "Someone on the team (usually you) must be able to sell the vision — to recruits, customers, press — with infectious conviction."},
            {"title": "Hard startups are easier than easy ones.", "body": "Ambitious missions attract talent that mild ideas can't."},
        ],
        "naija_context": [
            "Every Nigerian unicorn was built on an infrastructure gap: Paystack and Flutterwave on broken payments, Moniepoint and OPay on cash-heavy commerce and agent banking, PiggyVest on the savings culture banks ignored, Andela on stranded talent. The pattern: what Americans call \"solved problems\" are open billion-dollar categories here — and solutions proven in Nigeria export across Africa's 1.4 billion people.",
            "Weeks 7–9 include one case-study call dissecting a Nigerian unicorn's early wedge, and one call workshopping each member's product against the \"would they be very disappointed?\" test. Faith-tech, edu-tech, and community tools — the spaces you already build in — are chronically underserved and distribution-rich.",
        ],
        "assignment": {
            "prompt": "Take your most-used existing project and interview five real users this month. One question matters: \"Would you be very disappointed if this disappeared?\" Count the yeses, and write down verbatim why. That's your product thesis document.",
            "due_note": "Due Friday, week 9 · thesis doc reviewed 1-on-1 with your mentor",
            "due_week": 9,
        },
    },
    {
        "number": 5,
        "slug": "scaling-offers-talent-100m",
        "title": "Scaling: Offers, Talent, $100M",
        "faculty": "Alex Hormozi",
        "lede": (
            "The jump from a working business to a big one is a different sport: "
            "pricing, unit economics, and hiring people better than you. Hormozi "
            "has published his entire playbook for free."
        ),
        "week_start": 10,
        "week_end": 11,
        "videos": [
            {"title": "Hormozi's Playbook for Building Billion-Dollar Businesses", "url": "https://www.youtube.com/watch?v=68k355Fnse8", "presenter": "Alex Hormozi"},
            {"title": "How to Turn $1,000 into $100 Million", "url": "https://www.youtube.com/watch?v=x3e73Qn6NOo", "presenter": "Diary of a CEO"},
        ],
        "core_lessons": [
            {"title": "The Grand Slam Offer.", "body": "Charge on value, not cost: an offer so good people feel stupid saying no — outcome guaranteed, risk reversed, priced against the value of the result."},
            {"title": "Know your LTV : CAC.", "body": "If a customer is worth 3x+ what they cost to acquire, you have a money machine and your job becomes feeding it. If you don't know the ratio, you don't have a business yet."},
            {"title": "Buy back your time with A-players.", "body": "Every hour you spend on a $10/hr task is stolen from a $10,000/hr decision. Scaling is a hiring problem wearing a marketing costume."},
            {"title": "One channel, one avatar, one product — until $1M+.", "body": "Focus is the discipline of saying no to good opportunities so a great one can compound."},
        ],
        "naija_context": [
            "Scaling in Nigeria has its own physics. Distribution runs through WhatsApp, not email — the highest-converting sales channel in the country. Trust is the scarce asset, which is why agent networks (Moniepoint's 300K+ agents) beat pure apps: a human face collects the cash. Price against purchasing-power tiers — a naira tier for local volume, a dollar tier for diaspora and export — and let the dollar tier subsidize the naira one.",
            "The week-10 call builds your two-tier pricing table; week 11 covers hiring your first Nigerian A-player: what to pay in a talent market where the best people have remote-dollar alternatives.",
        ],
        "assignment": {
            "prompt": "Rewrite your Module 3 offer as a Grand Slam Offer: name the dream outcome, list every perceived risk, and reverse each one (guarantee, done-for-you, payment on results). Then compute your actual LTV and CAC — even rough numbers — for both your naira and dollar tiers.",
            "due_note": "Due Friday, week 11 · pricing table stress-tested live",
            "due_week": 11,
        },
    },
    {
        "number": 6,
        "slug": "media-leverage-attention-economy",
        "title": "Media Leverage — The Attention Economy",
        "faculty": "MrBeast (Jimmy Donaldson)",
        "lede": (
            "MrBeast turned a camera and obsessive iteration into a billion-dollar "
            "empire — the purest live demonstration of Naval's \"media leverage.\" "
            "You don't need to become a YouTuber; you need to understand that "
            "distribution is now permissionless."
        ),
        "week_start": 12,
        "week_end": 13,
        "videos": [
            {"title": "MrBeast on Strategic Thinking", "url": "https://www.youtube.com/watch?v=hoCBSAD19vw", "presenter": "clip"},
            {"title": "How MrBeast Built a Billion-Dollar Business Empire", "url": "https://www.fundmates.com/blog/how-mrbeast-turned-youtube-fame-into-a-billion-dollar-business-empire", "presenter": "case study"},
            {"title": "The 100-Videos Rule", "url": "https://medium.com/@jordankruk/mrbeasts-rule-for-youtube-growth-make-100-videos-and-improve-every-time-0448bee9a9f4", "presenter": "reading"},
        ],
        "core_lessons": [
            {"title": "Make 100, improve each one.", "body": "MrBeast's advice to every beginner: your first 100 videos will be bad — make them anyway, studying one metric per iteration. Mastery is a volume game with feedback."},
            {"title": "Study the platform like a science.", "body": "He dissected titles, thumbnails, pacing, and retention graphs for years before fame. Whatever your channel — YouTube, a newsletter, open-source — learn its physics."},
            {"title": "Attention is an asset class.", "body": "Audiences convert into product launches (Feastables did $250M+/yr in sales). Build the audience before you need it, in the niche where your specific knowledge lives."},
            {"title": "Reinvest everything.", "body": "He famously poured every dollar back into bigger videos for a decade. Media compounds only if you feed it."},
        ],
        "naija_context": [
            "Nigeria already exports attention at scale — Afrobeats and Nollywood proved the world pays for Nigerian stories, and creators like Fisayo Fosudo, Korty EB, and Tayo Aina built global audiences from Lagos with mid-range gear. Your unfair advantages: English fluency, a 200M-person home market, a diaspora hungry for home content, and Western-market curiosity about African tech. YouTube pays the same CPM arbitrage as remote work: global-audience revenue, Lagos production costs.",
            "Week 12's call picks each member's medium and niche; week 13 is a teardown of unit #1 — title, hook, retention — against the platform's actual physics.",
        ],
        "assignment": {
            "prompt": "Start your 100-unit run: pick one medium (YouTube videos, build-in-public posts, technical articles) tied to your specific knowledge. Publish unit #1 this week and define the single metric you'll try to improve on unit #2.",
            "due_note": "Due Friday, week 13 · unit #1 reviewed on the live call",
            "due_week": 13,
        },
    },
    {
        "number": 7,
        "slug": "compounding-and-capital",
        "title": "Compounding & Capital",
        "faculty": "Warren Buffett · Charlie Munger",
        "lede": (
            "Operating income makes you rich; compounding makes you wealthy. "
            "Buffett became a billionaire mostly after age 55 — the curve is that "
            "back-loaded. Sixty years of Berkshire meetings are free on YouTube."
        ),
        "week_start": 14,
        "week_end": 15,
        "videos": [
            {"title": "How To Rapidly Compound Your Money", "url": "https://www.youtube.com/watch?v=FJw8Q-OuR9o", "presenter": "Warren Buffett"},
            {"title": "Buffett & Munger on Berkshire's Compounding", "url": "https://www.youtube.com/watch?v=kCpkyZlbYkE", "presenter": "shareholder meeting"},
            {"title": "Mental Models of Buffett & Munger", "url": "https://www.youtube.com/watch?v=bWaHNa89qME", "presenter": "The Investor's Podcast"},
        ],
        "core_lessons": [
            {"title": "Rule No. 1: never lose money.", "body": "Rule No. 2: never forget Rule No. 1. Avoiding ruin — debt spirals, blow-up risks, fraud — matters more than picking winners, because compounding only works on capital that survives."},
            {"title": "Wonderful business, fair price.", "body": "Munger's great upgrade to Buffett: a great business held for decades beats a cheap mediocre one traded cleverly."},
            {"title": "Circle of competence.", "body": "Know exactly what you understand — and its edges. A working developer can evaluate software businesses better than 99% of investors; that's your circle."},
            {"title": "The market transfers money from the impatient to the patient.", "body": "Time in a compounding asset beats timing it. The math is boring for 20 years and then absurd."},
        ],
        "naija_context": [
            "\"Never lose money\" is a different sport when your currency loses value on its own. Naira held in cash is a melting asset — the naira lost most of its dollar value across the 2020s — so step one of Nigerian compounding is currency defense: hold long-term savings in dollar assets (US index funds via regulated apps like Bamboo, Risevest, or Trove), keep naira for operating costs, and treat FGN treasury bills as the local yield floor.",
            "Step two is ruin-avoidance, Nigerian edition: MMM took ₦18B from three million Nigerians in 2016, and its descendants — forex \"account managers,\" guaranteed-return schemes, coins your cousin is \"sure about\" — are running right now. The week-14 call is a scam-anatomy session: if the return is guaranteed and above T-bill rates, it's a ponzi. No exceptions in this cohort.",
        ],
        "assignment": {
            "prompt": "Write your Investment Policy Statement, one page: what % of income you invest monthly, the naira/dollar split and where each lives, what you will never touch (leverage, guaranteed-return schemes, coins you can't explain), and under what conditions you'd sell. Sign and date it.",
            "due_note": "Due Friday, week 15 · exchanged with your accountability partner — they hold you to it",
            "due_week": 15,
        },
    },
    {
        "number": 8,
        "slug": "capstone-ten-year-plan",
        "title": "Capstone: The Ten-Year Plan",
        "faculty": "you — presented at demo day",
        "lede": (
            "Every teacher in this course compounded one advantage for 10+ years: "
            "Buffett capital, Naval judgment, MrBeast attention, Hormozi offers, "
            "Musk engineering, Dangote infrastructure. The capstone is choosing "
            "yours and writing the decade."
        ),
        "week_start": 16,
        "week_end": 16,
        "videos": [],
        "core_lessons": [
            {"title": "Your equation (Module 2):", "body": "specific knowledge + chosen lever + dollar-earning channel, in one sentence."},
            {"title": "Your vehicle (Modules 3–5):", "body": 'the business, stated as "I help [who] achieve [outcome] via [product]," with its current LTV:CAC, two-tier pricing, and this quarter\'s revenue target.'},
            {"title": "Your distribution (Module 6):", "body": "the 100-unit media run — where you are, cadence, metric."},
            {"title": "Your compounding engine (Module 7):", "body": "the signed investment policy with its naira/dollar split, running automatically."},
            {"title": "Your filter (Module 1):", "body": "the regret-minimization question, applied to the plan itself: at 80, is this the decade you'd choose?"},
        ],
        "naija_context": [
            "Demo day is live: each member presents the one-pager and their real numbers — offers made, money moved, users interviewed, units published — to the cohort. The cohort itself is the final asset: Naval's long-term people. Lagos runs on networks; this one is yours, and the alumni circle keeps the quarterly reviews going after week 16.",
        ],
        "assignment": {
            "prompt": "Present at demo day, then put a recurring quarterly review on your calendar. Progress in this game isn't measured in views watched — it's measured in offers made, users who'd be disappointed, units published, and months invested. Re-take the relevant module whenever a number stalls.",
            "due_note": "Demo day: Wednesday, week 16 · 7pm WAT",
            "due_week": 16,
        },
    },
]

PROGRAM_RULES = [
    "Watch actively. One video per sitting, notes open, at 1x speed the first time. Passive binge-watching business YouTube is entertainment wearing a suit.",
    "Every week produces an artifact. A doc, an offer, a shipped thing. Mentor feedback only attaches to artifacts — there's nothing to review about intentions.",
    "Miss two Fridays, get a call. Accountability is the product. Your partner and mentor are contractually nosy.",
    "Apply the guru filter forever. Before taking money advice from any channel — including this program — ask: did this person build wealth from the thing they teach, or from teaching it? Everyone on this syllabus passes; most of money-YouTube does not.",
]

TERMS_OF_ENROLLMENT = (
    "There are roughly 3,000 billionaires among 8 billion people. This program does not "
    "promise you will become one, and no income level is guaranteed or implied — anyone who "
    "promises that is selling you something. What it does promise: the mental models of "
    "verified builders of billion-dollar outcomes, a weekly structure that forces you to apply "
    "them, a mentor who reviews your actual work, and the Nigerian-market context the American "
    "videos leave out."
)
