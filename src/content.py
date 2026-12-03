# -*- coding: utf-8 -*-
"""Content for Pinterest Earning Method (repositioned 30 Nov 2026: Pinterest growth).
Every guide is structured data: sections = list of (heading, [blocks]).
Block types: ("p", text) ("ul", [items]) ("ol", [items]) ("h3", text)
             ("callout", title, text) ("table", headers, rows)
             ("img", src, alt, caption)
             ("video", youtube_id, title, caption) — click-to-load YouTube embed
             ("html", raw_html) — trusted author-written HTML only (calculator)
Editorial rule: no invented income figures, commissions, statistics or success
stories. Every number on this site comes from our own account records and is
labelled with its scope and date range. Program specifics that change over
time are phrased with 'check the current terms'.
"""

SITE = {
    "name": "Pinterest Earning Method",
    "short": "PEM",
    "tagline": "Grow on Pinterest with real data, not hype.",
    "base_url": "https://pinterest-earning-method.netlify.app",
    "contact_email": "thedigitalofficeservice@gmail.com",
    "description": ("Pinterest Earning Method is a free educational website about growing on Pinterest: "
                    "impressions, pin clicks, outbound clicks, Pinterest SEO, niche research with "
                    "Pinterest Trends, and honest analytics — every number from our own beginner account, "
                    "shown with screenshots. No income hype, no guaranteed earnings."),
}

CATEGORIES = [
{
    "slug": "pinterest-growth",
    "name": "Pinterest Growth",
    "tagline": "How a new Pinterest account actually grows: impressions, views and steady pinning.",
    "description": "How to grow on Pinterest from zero: impressions, views, the algorithm, pin strategy and the beginner mistakes that stall new accounts — with our real numbers.",
    "meta_title": "Pinterest Growth: Impressions, Views & Strategy",
    "icon": "pin",
    "points": ["Why new accounts start at near-zero impressions", "What the Pinterest algorithm actually rewards",
               "A pinning routine you can sustain for 90 days"],
    "sections": [
        ("Pinterest growth — quick answer", [
            ("p", "Growing on Pinterest means growing three numbers in order: impressions (how often Pinterest shows your pins), pin clicks (how often people open them), and outbound clicks (how often people leave Pinterest for your website). Our own beginner account went from 142 impressions to 2,183 impressions in the last 30 days measured on 25 November 2026 — with pin clicks rising from 2 to 74 and the first 9 outbound clicks arriving in the same window. That is what early growth actually looks like: slow, then compounding. Start with the [growth roadmap](/guides/how-to-grow-on-pinterest/), then fix [impressions](/guides/pinterest-impressions/) before anything else."),
        ]),
        ("What growth is made of", [
            ("p", "Pinterest is a visual search engine, not a social feed. People type what they want to make, plan or buy, and Pinterest matches pins to those searches using keywords in titles, descriptions, board names and image text. A new account starts with no history, so Pinterest tests your pins on small audiences first. Consistent fresh pins with clear keywords give the system more chances to learn what your account is about — that learning period is why impressions are low at the start and why they rise when you keep publishing."),
            ("p", "The guides in this section follow the order the numbers move: first [impressions](/guides/pinterest-impressions/), then why individual [pins get no views](/guides/why-pins-get-no-views/), then [how the algorithm ranks pins](/guides/pinterest-algorithm/), then a sustainable [pin strategy](/guides/pinterest-pin-strategy/), and the [mistakes](/guides/pinterest-mistakes-to-avoid/) that quietly stall beginners — including ours."),
        ]),
        ("Our numbers, honestly labelled", [
            ("table", ["Metric (claimed-site pins, last 30 days)", "12 Nov 2026 (15 pins)", "25 Nov 2026 (36 pins)"],
                [
                    ["Impressions", "142", "2,183"],
                    ["Pin clicks", "2", "74"],
                    ["Outbound clicks (website visits)", "0", "9"],
                    ["Pin-click rate", "1.41%", "3.39%"],
                    ["Outbound rate", "0.00%", "0.41%"],
                ]),
            ("p", "These are one beginner account's early numbers, published so you can calibrate expectations — not platform benchmarks. The full, dated record lives on [Our Pinterest Results](/guides/our-pinterest-results/), updated monthly with screenshots."),
        ]),
    ],
    "faqs": [
        ("How long does it take to grow on Pinterest?", "Weeks to months, not days. Our account needed most of its first month before impressions moved from triple digits into the thousands, and outbound clicks arrived later still. Judge progress monthly, on impressions first and outbound clicks second."),
        ("Do I need followers to grow on Pinterest?", "No. Pinterest is search-driven: a pin can rank for its keywords with zero followers. Our account reached 10k monthly views with 1 follower. Followers help distribution; they are not a requirement to be found."),
        ("How many pins should a beginner publish?", "Consistency beats volume. We publish 3 fresh video pins a day at fixed times. A sustainable rhythm you keep for 90 days outperforms a burst you abandon in two weeks. See the [pin strategy guide](/guides/pinterest-pin-strategy/)."),
        ("Why are my impressions stuck at zero?", "New accounts are tested on small audiences, and pins without clear keywords give Pinterest nothing to match. The [impressions guide](/guides/pinterest-impressions/) walks through the causes in order."),
    ],
    "keep_learning": ["how-to-grow-on-pinterest", "pinterest-impressions", "pinterest-algorithm"],
},
{
    "slug": "pinterest-analytics",
    "name": "Pinterest Analytics & Real Data",
    "tagline": "Read Pinterest Analytics properly — and see our account's real numbers, screenshots included.",
    "description": "Pinterest Analytics explained with real screenshots: impressions vs pin clicks vs outbound clicks vs saves, and which of our 36 pins earned clicks.",
    "meta_title": "Pinterest Analytics Explained (Real Screenshots)",
    "icon": "chart",
    "points": ["The four metrics that matter, in plain language", "What Pinterest does NOT show you",
               "Our full per-pin data, published monthly"],
    "sections": [
        ("Pinterest Analytics — quick answer", [
            ("p", "Pinterest Analytics reports four numbers that matter: impressions (your pin was shown), pin clicks (someone opened your pin), outbound clicks (someone clicked through to your website), and saves (someone saved your pin to a board). Each step is a smaller subset of the one before, so the honest way to read them is as a funnel. On our account's pins pointing to this website, the last 30 days measured on 25 November 2026 ran 2,183 impressions → 74 pin clicks → 9 outbound clicks, with 0 saves. The [analytics guide](/guides/pinterest-analytics-explained/) defines each metric; [which pins get clicks](/guides/which-pins-get-clicks/) shows the pin-by-pin reality behind those totals."),
        ]),
        ("Why we publish our own data", [
            ("p", "Most Pinterest advice is written from memory or copied from other blogs. We run one real beginner account (@wexontech) and publish what it actually does — including the pins that earned nothing. That makes the numbers small, but it also makes them checkable. Every figure on this site is labelled with its scope (whole account vs pins to this website) and its date range, because mixing scopes is how growth stories get inflated."),
            ("p", "Start with [Pinterest Analytics explained](/guides/pinterest-analytics-explained/), then read [our 36 pins, pin by pin](/guides/which-pins-get-clicks/) and the [video vs image comparison](/guides/video-pins-vs-image-pins/). The living record is [Our Pinterest Results](/guides/our-pinterest-results/), updated monthly."),
        ]),
        ("What Pinterest does not show you", [
            ("ul", [
                "Video pins get only five metrics: video views, average play time, total play time, played to 95%, and 10-second plays. There is no percentage-watched graph and no drop-off curve.",
                "Audience demographics stay hidden until your account passes a minimum audience size — our own Audience Insights still shows 'Not enough data to display'.",
                "Displayed totals and per-pin sums can differ, because Pinterest groups pins with the same image and link. We publish displayed totals as the headline and say so.",
            ]),
        ]),
    ],
    "faqs": [
        ("What is the difference between pin clicks and outbound clicks?", "A pin click opens your pin inside Pinterest. An outbound click leaves Pinterest for your website. Outbound clicks are the traffic metric; pin clicks measure interest. The [analytics guide](/guides/pinterest-analytics-explained/) covers the full funnel."),
        ("Why do my impressions not turn into website visits?", "Because each funnel step loses most people: on our data, 3.39% of impressions became pin clicks and 0.41% became website visits. That is normal early-account behaviour, not a penalty."),
        ("Does Pinterest show how long people watch my video pins?", "Partly. You get average play time, 10-second plays and played-to-95% counts — but no retention graph. The [video vs image guide](/guides/video-pins-vs-image-pins/) shows what those numbers look like on real pins."),
        ("How often should I check Pinterest Analytics?", "Monthly for decisions, weekly at most for curiosity. Daily checking on a new account mostly measures noise."),
    ],
    "keep_learning": ["pinterest-analytics-explained", "which-pins-get-clicks", "our-pinterest-results"],
},
{
    "slug": "pinterest-seo",
    "name": "Pinterest SEO & Keywords",
    "tagline": "The keyword system that decides whether Pinterest shows your pins at all.",
    "description": "Pinterest SEO and keyword research for beginners: keywords in titles, descriptions and boards, free keyword methods, and the exact system behind our own pins.",
    "meta_title": "Pinterest SEO & Keyword Research Guides",
    "icon": "search",
    "points": ["Keyword-first titles, descriptions and board names", "Free keyword research with Pinterest's own tools",
               "Fresh pins: what Pinterest counts as new"],
    "sections": [
        ("Pinterest SEO — quick answer", [
            ("p", "Pinterest SEO is the practice of putting the exact words people search for into your pin titles, descriptions, board names and image text, so Pinterest can match your pins to searches. It is the skill underneath every other result on this site: impressions, clicks and traffic all start with being found. Our [Pinterest SEO guide](/guides/pinterest-seo-guide/) teaches the full system, and the [keyword research guide](/guides/pinterest-keyword-research/) shows the free methods we use to find those words."),
        ]),
        ("Why keywords come before everything else", [
            ("p", "Pinterest ranks pins mainly on relevance to a search, the quality and freshness of the pin, and how people engage with it. Of those, relevance is the one a beginner fully controls on day one. A beautiful pin with no searchable words is invisible; a plain pin titled with the exact phrase people type has a chance. That is why our routine writes the keyword first, then the hook — and why this section sits at the centre of the site."),
            ("p", "Work through the [SEO guide](/guides/pinterest-seo-guide/) first, then build your own keyword list with the [keyword research guide](/guides/pinterest-keyword-research/). Apply both inside a steady [pin strategy](/guides/pinterest-pin-strategy/) and check the results monthly in [Analytics](/guides/pinterest-analytics-explained/). Keep the [Pinterest SEO checklist](/guides/pinterest-seo-checklist/) open while you publish — it turns this system into a two-minute audit."),
        ]),
        ("Where keywords go", [
            ("table", ["Place", "What to write", "Why it matters"],
                [
                    ["Pin title", "The search phrase first, then the benefit", "The strongest relevance signal Pinterest reads"],
                    ["Pin description", "Natural sentences containing related phrases", "Supports matching for longer, specific searches"],
                    ["Board name", "The topic people search, not a cute name", "Boards are ranking assets, not folders"],
                    ["Image text", "Short, readable words on the pin image", "Pinterest reads image text; people read it too"],
                    ["Alt text", "A plain description of the image with the topic", "Accessibility and an extra relevance signal"],
                ]),
        ]),
    ],
    "faqs": [
        ("Is Pinterest SEO the same as Google SEO?", "No. Pinterest SEO is about matching pins to searches inside Pinterest; Google SEO is about ranking web pages. The keyword habit transfers, but the ranking systems are different. This site teaches Pinterest SEO."),
        ("How many keywords should one pin target?", "One main phrase per pin, supported by related phrases in the description. Stuffing a title with unrelated keywords hurts relevance instead of helping it."),
        ("Do hashtags matter on Pinterest?", "Far less than keywords in the title and description. A few relevant hashtags are fine; they are not a substitute for searchable titles."),
        ("What is a fresh pin?", "A pin Pinterest has not seen before: a new image, or the same link presented with a genuinely new design and title. Fresh pins are what Pinterest's distribution favours; near-identical repeats are not."),
    ],
    "keep_learning": ["pinterest-seo-guide", "pinterest-keyword-research", "pinterest-pin-strategy"],
},
{
    "slug": "pinterest-strategy",
    "name": "Pinterest Strategy & Setup",
    "tagline": "Choose a niche with data, set the account up correctly, and turn growth into traffic.",
    "description": "Pinterest strategy for beginners: pick a niche with Pinterest Trends, set up a business account, claim your site, and turn growth into real traffic.",
    "meta_title": "Pinterest Strategy: Niches, Setup & Traffic",
    "icon": "book",
    "points": ["Niche selection with Pinterest Trends data", "Business account + claimed website, step by step",
               "From pins to website visits: the traffic chain"],
    "sections": [
        ("Pinterest strategy — quick answer", [
            ("p", "Strategy on Pinterest is three decisions made in order: pick a niche people actually search for (using [Pinterest Trends](/guides/pinterest-trends-niche-research/), not guesses), set up a free [business account with a claimed website](/guides/pinterest-business-account-setup/) so you can measure anything at all, then run the [traffic chain](/guides/start-a-blog-pinterest-traffic/) — discovery, pin click, outbound click, website visit — and improve the weakest step. We changed our own niche this way: gym products showed almost no presence in Trends, gadgets showed clear demand, so we moved. The full story is in the [Trends guide](/guides/pinterest-trends-niche-research/)."),
        ]),
        ("Decisions before content", [
            ("p", "Most beginners reverse the order: they pin for weeks, then wonder why nothing moves. The niche decides whether searches exist; the setup decides whether you can see results; only then does content volume matter. The [best niches guide](/guides/best-niches-for-pinterest/) shows what the data supports, and the honest [growth-to-earning page](/guides/how-to-make-money-on-pinterest/) explains where money can eventually come from — after traffic exists, never before."),
        ]),
        ("The order that works", [
            ("ol", [
                "Research the niche in [Pinterest Trends](/guides/pinterest-trends-niche-research/) — demand first, content second.",
                "Set up the [business account and claim your website](/guides/pinterest-business-account-setup/).",
                "Learn [Pinterest SEO](/guides/pinterest-seo-guide/) and build a keyword list.",
                "Publish fresh pins on a steady rhythm — see [pin strategy](/guides/pinterest-pin-strategy/).",
                "Read [Analytics](/guides/pinterest-analytics-explained/) monthly and double down on what earns outbound clicks.",
            ]),
        ]),
    ],
    "faqs": [
        ("How do I choose a Pinterest niche?", "Start from demand: search your candidate topics in Pinterest Trends and in Pinterest's own search bar. If people are not searching for it there, no amount of pinning fixes that. Our gym-to-gadgets switch is documented in the [Trends guide](/guides/pinterest-trends-niche-research/)."),
        ("Do I need a business account?", "Yes — it is free and it unlocks Analytics, Rich Pins and website claiming. Without it you cannot measure growth at all. The [setup guide](/guides/pinterest-business-account-setup/) walks through it."),
        ("Can Pinterest send traffic to a brand-new website?", "Yes, slowly. Pinterest search does not require your website to rank on Google. Our first outbound clicks arrived within the first month of steady pinning. The [traffic guide](/guides/start-a-blog-pinterest-traffic/) explains the chain."),
        ("When does Pinterest growth turn into income?", "Only after traffic exists, and only through routes like affiliate links, ads on your own site, products or services. Pinterest itself does not pay per view. The [honest earning page](/guides/how-to-make-money-on-pinterest/) lays this out without hype."),
    ],
    "keep_learning": ["pinterest-trends-niche-research", "pinterest-business-account-setup", "start-a-blog-pinterest-traffic"],
},
]


CATEGORIES.append({
    "slug": "pinterest-earning",
    "name": "Earning With Pinterest (Honest)",
    "tagline": "The real earning routes — taught as processes, with no income claims and no hype.",
    "description": "How earning with Pinterest actually works: affiliate programs, AdSense, digital products and traffic routes — real processes, official rules, no hype.",
    "meta_title": "Earning With Pinterest: Honest Process Guides",
    "icon": "briefcase",
    "points": ["Affiliate programs that allow Pinterest traffic, and their rules", "The AdSense application process — including our own rejection",
               "What must exist before any of this pays: traffic"],
    "sections": [
        ("Earning with Pinterest — the honest version", [
            ("p", "Pinterest does not pay you for views. There is no general per-view payment for ordinary accounts, and the Creator Rewards program that once paid for Idea Pins ended on 30 November 2022. Money on Pinterest comes from sending people who are already planning something to a page that earns: an affiliate product, a blog with ads, your own product, or a service. Every route in this section needs traffic first — which is why this site teaches [growth](/pinterest-growth/) before earning. Start with [how to make money on Pinterest](/guides/how-to-make-money-on-pinterest/) for the full honest picture."),
        ]),
        ("What these guides are — and are not", [
            ("p", "These are process guides: how to open the account, what the official rules say, how disclosure works, what to check before you pin a link. They contain no income figures, no commission promises and no screenshots of earnings, because we have none to show — our own account is still at the traffic-building stage, and we say so. Where we have first-hand experience, we use it: we applied for AdSense ourselves and were rejected for 'Low-value content' on 30 November 2026, and the [AdSense guide](/guides/google-adsense-pinterest-blog/) documents that process honestly."),
            ("p", "The process guides: [affiliate marketing on Pinterest](/guides/pinterest-affiliate-marketing-guide/), [Amazon Associates](/guides/amazon-associates-pinterest/), [AliExpress Portals](/guides/aliexpress-affiliate-pinterest/), [Google AdSense for a Pinterest blog](/guides/google-adsense-pinterest-blog/), [selling digital products](/guides/sell-digital-products-pinterest/), and [Pinterest for YouTube creators](/guides/pinterest-for-youtube-creators/) — the last one backed by our own cross-posting data."),
        ]),
        ("The order that matters", [
            ("ol", [
                "Grow first: impressions and outbound clicks are the prerequisite for every route here. See the [growth roadmap](/guides/how-to-grow-on-pinterest/).",
                "Pick ONE route that matches what you already have: a blog, a product, a channel, or nothing yet.",
                "Learn that route's official rules before pinning a single link — terms change, and the program's own page is the authority.",
                "Disclose every affiliate relationship on every pin. It is required by Pinterest policy and by regulators such as the FTC.",
                "Judge the route on outbound clicks and your program dashboard — never on impressions alone.",
            ]),
        ]),
    ],
    "faqs": [
        ("Does Pinterest pay for views?", "No. Pinterest has no general per-view payment for ordinary accounts. You earn by sending Pinterest users to pages that earn — affiliate products, ads on your own site, your products or your services."),
        ("Which earning route is fastest to start?", "Affiliate marketing needs no product of your own, but 'fastest to start' is not 'fast to earn': every route needs traffic first, and traffic takes months of steady pinning."),
        ("Do I need a blog to earn with Pinterest?", "Not for every route — affiliate links can be pinned directly where program terms allow — but a website you control makes disclosure, context and measurement far easier. Our own model is pins → guides on this site."),
        ("Why are there no income figures on this site?", "Because we have none to publish honestly. Our account is at the growth stage; when there is real data, it will appear on [Our Pinterest Results](/guides/our-pinterest-results/) with screenshots, like everything else here."),
    ],
    "keep_learning": ["how-to-make-money-on-pinterest", "pinterest-affiliate-marketing-guide", "google-adsense-pinterest-blog"],
})

def G(slug, category, title, meta_title, description, excerpt, read_mins, sections, faqs=None, key_takeaways=None, sources=None):
    return {
        "slug": slug, "category": category, "title": title, "meta_title": meta_title,
        "description": description, "excerpt": excerpt, "read_mins": read_mins,
        "sections": sections, "faqs": faqs or [], "key_takeaways": key_takeaways or [],
        "sources": sources or [],
    }

GUIDES = []

GUIDES.append(G(
    "how-to-grow-on-pinterest",
    "pinterest-growth",
    "How to Grow on Pinterest: The Beginner's Roadmap (With Our Real Numbers)",
    "How to Grow on Pinterest: Beginner's Roadmap",
    "How to grow a Pinterest account from zero: the roadmap we followed, our real 30-day numbers, and the order that matters — impressions first, clicks second.",
    "Growing on Pinterest means growing three numbers in order: impressions, pin clicks, outbound clicks. Here is the roadmap we actually followed, with our real 30-day numbers — small, honest, and checkable.",
    10,
    [
        ("Quick answer: what growth on Pinterest actually is", [
            ("p", "Growth on Pinterest is not followers. It is a funnel of three numbers: impressions (Pinterest showed your pin), pin clicks (someone opened your pin), and outbound clicks (someone left Pinterest for your website). A new account starts near zero on all three because Pinterest has no history to judge you by, so it tests your pins on small audiences. Growth is what happens when steady, keyworded, fresh pins give the system enough evidence to show you to more people. On our beginner account, the pins pointing to this website went from 142 impressions (12 November 2026) to 2,183 impressions in the last 30 days measured on 25 November 2026 — pin clicks 2 → 74, outbound clicks 0 → 9. Small numbers. Real ones. This guide explains the order they moved in, and how to copy the process."),
            ("img", "/assets/img/pinterest-analytics-overview.png", "Pinterest Analytics overview for the @wexontech account, last 30 days: 10.64k impressions, 363 engagements, 24 outbound clicks, 1 save, 415 total audience.", "Our account's Analytics overview, 30 October – 29 November 2026 (whole account, all boards). Impressions 10,637; engagements 363; outbound clicks 24; saves 1; total audience 415. The graph is the shape of early growth: flat, then climbing."),
        ]),
        ("The three numbers, in the order they move", [
            ("img", "/assets/img/growth-chart.svg", "Bar chart of our impressions for pins to this website: 142 in the 30 days to 12 November 2026 (15 pins) rising to 2,183 in the 30 days to 25 November 2026 (36 pins).", "Our impressions growth, pins to this website only (Pinterest Analytics displayed totals). More fresh pins meant more searches matched — growth came from accumulation, not one viral pin."),
            ("p", "Impressions move first. Pinterest cannot send you clicks until it decides to show your pins, and it decides that from relevance (your keywords), freshness (new pins), and early engagement. Pin clicks move second: of every 100 impressions, only a few people open the pin — on our data, 3.39% by 25 November. Outbound clicks move last and slowest: 0.41% of impressions became website visits. Beginners who judge week two by outbound clicks conclude 'Pinterest doesn't work'; beginners who judge by impressions see the system warming up. Read the full definitions in [Pinterest Analytics explained](/guides/pinterest-analytics-explained/)."),
            ("table", ["Metric (pins to this website, last 30 days)", "12 Nov 2026 (15 pins)", "25 Nov 2026 (36 pins)"],
                [
                    ["Impressions (Pinterest displayed total)", "142*", "2,183"],
                    ["Pin clicks", "2", "74"],
                    ["Outbound clicks", "0", "9"],
                    ["Engagements", "—", "83"],
                    ["Saves", "0", "0"],
                    ["Pin-click rate", "1.41%", "3.39%"],
                    ["Outbound rate", "0.00%", "0.41%"],
                ]),
            ("p", "*The 12 November figure is the sum of per-pin rows; Pinterest's displayed totals and per-pin sums differ because Pinterest groups pins with the same image and link. We publish displayed totals as the headline and say so — the full dated record is on [Our Pinterest Results](/guides/our-pinterest-results/)."),
        ]),
        ("The roadmap, step by step", [
            ("ol", [
                "Set up a free [business account and claim your website](/guides/pinterest-business-account-setup/). Without Analytics you are guessing.",
                "Pick a niche from demand, not from what you like: check it in [Pinterest Trends](/guides/pinterest-trends-niche-research/) first. We dropped gym products for gadgets this way.",
                "Learn [Pinterest SEO](/guides/pinterest-seo-guide/) and build a keyword list with the [free keyword methods](/guides/pinterest-keyword-research/).",
                "Publish fresh pins on a rhythm you can keep for 90 days. We publish 3 video pins a day at fixed times; the rhythm matters more than the number. See [pin strategy](/guides/pinterest-pin-strategy/).",
                "Link every pin to the exact page it promises — never your homepage. Our early homepage links are a large part of why outbound clicks lagged impressions.",
                "Read Analytics monthly. Find the pins earning pin clicks, make more like them, and fix the [mistakes](/guides/pinterest-mistakes-to-avoid/) the data exposes.",
            ]),
        ]),
        ("What actually changed our numbers", [
            ("p", "Three things coincided with the rise from 142 to 2,183 impressions. First, volume with variety: the pin count went from 15 to 36, each with its own keyword-first title, giving Pinterest more distinct searches to match us against. Second, time: pins rank slowly, and several pins that had zero clicks on 12 November had earned their first outbound click by 25 November with no edits at all — the system simply needed weeks to place them. Third, consistency: a fixed daily rhythm meant new evidence arrived every day. What did NOT change the numbers: follower count (still 1), and saves (still 0 on those pins — our content was clickable before it was save-worthy, a weakness the [algorithm guide](/guides/pinterest-algorithm/) explains)."),
        ]),
        ("What growth does not look like", [
            ("ul", [
                "It is not linear. Our daily impressions graph is flat, then spiky, then climbing — individual pins sit near zero for weeks and then get picked up.",
                "It is not followers. We reached 10k monthly views with 1 follower because Pinterest search does not need an audience to rank a pin.",
                "It is not income. Nine outbound clicks is proof the chain works, not a business. Earning routes come after traffic — see the honest [earning overview](/guides/how-to-make-money-on-pinterest/).",
                "It is not guaranteed. These are one beginner account's early numbers in one niche. Your niche, keywords and consistency will move your curve differently.",
            ]),
        ]),
        ("How to grow on Pinterest as a beginner: the first 30 days", [
            ("p", "If you are starting from zero, your first month has one job: set the account up correctly and give Pinterest enough fresh, keyworded pins to learn what you are about. Here is the exact sequence we followed, in order — each step links to the guide that covers it in full."),
            ("ol", [
                "Create a free [business account](/guides/pinterest-business-account-setup/) (or convert your personal one). This unlocks Analytics; without it you cannot see impressions, pin clicks or outbound clicks.",
                "[Claim your website](/guides/claim-website-pinterest-rich-pins/) so Pinterest attributes your pins to your domain and you can measure website visits properly.",
                "Set up 3–5 focused [boards](/guides/pinterest-board-strategy/), named with the words people actually search — one clear topic each. Save every new pin to its most relevant board first.",
                "Build a keyword list before you publish: use the [free keyword methods](/guides/pinterest-keyword-research/) (Pinterest search suggestions and Trends), then run each pin through the [SEO checklist](/guides/pinterest-seo-checklist/). Titles come first — one search phrase per pin, per the [SEO guide](/guides/pinterest-seo-guide/).",
                "Publish fresh pins on a rhythm you can keep. We publish 3 fresh video pins a day at fixed times; one good fresh pin a day beats a burst you abandon. The [pin strategy guide](/guides/pinterest-pin-strategy/) covers frequency and batching.",
                "Link every pin to the exact page it promises — never your homepage. Our early homepage links earned impressions with zero website visits.",
                "At day 30, review Analytics in order: impressions first, pin clicks second, outbound clicks last. The [impressions guide](/guides/pinterest-impressions/) explains what low early numbers mean and when to worry.",
            ]),
            ("p", "What did that first month look like for us? Our account started near zero. By 12 November 2026, 15 pins pointing to this website had earned 142 impressions and zero outbound clicks. By 25 November, 36 pins had earned 2,183 impressions, 74 pin clicks and the first 9 outbound clicks. Across the whole account (all boards), 30 October – 29 November 2026 produced 10,637 impressions. Those numbers moved together with pin count, keyword-first titles and time — we cannot credit any single step, and your niche and consistency will produce a different curve. The honest beginner expectation: impressions in the hundreds in month one, outbound clicks possibly zero, and no follower count required at any point — we reached 10k monthly views with 1 follower."),
        ]),
        ("Your first 90 days", [
            ("p", "Days 1–7: business account, claimed website, niche checked in Trends, keyword list started. Days 8–30: publish fresh pins daily or near-daily; expect impressions in the hundreds, outbound clicks possibly zero — that was our first month too. Days 31–60: first pins start ranking; pin clicks appear; make second and third designs for the topics earning clicks. Days 61–90: outbound clicks should exist if your links point at exact pages; review monthly, double down on the top topics, and only then consider a second format or an earning route. The [Start Here page](/start-here/) lays this out as a checklist."),
        ]),
    ],
    faqs=[
        ("How long does it take to grow on Pinterest?", "Our account took most of a month to move from triple-digit impressions to thousands, and outbound clicks arrived later. Treat 90 days of steady pinning as the first fair test, and judge monthly."),
        ("How many pins a day should a beginner publish?", "As many fresh pins as you can sustain without quality collapse. We publish 3 a day. One good fresh pin daily for 90 days beats 30 pins in a weekend followed by silence."),
        ("Why do my impressions rise but my website visits don't?", "Because the funnel narrows at every step: on our data only 0.41% of impressions became visits. Check that pins link to the exact page promised, and that the pin title matches what the page delivers. See [which pins get clicks](/guides/which-pins-get-clicks/)."),
        ("Do saves matter for growth?", "Yes — saves are one of the engagement signals Pinterest names, and our zero-save start is a real weakness we are fixing with more save-worthy content. But saves are not the only signal; clicks and outbound clicks count too."),
        ("Do I need followers to grow on Pinterest as a beginner?", "No. Pinterest is search-driven: a pin can rank for its keywords with zero followers. Our account reached 10k monthly views with 1 follower. Followers help distribution; they are not a requirement to be found."),
    ],
    key_takeaways=[
        "Growth = impressions → pin clicks → outbound clicks, in that order. Judge each stage by its own number.",
        "Our real 30-day move: 142 → 2,183 impressions, 2 → 74 pin clicks, 0 → 9 outbound clicks (pins to this website).",
        "Keywords, fresh pins and a sustainable daily rhythm are the levers a beginner actually controls.",
        "Link every pin to the exact page it promises — never the homepage.",
        "Followers are not required: 10k monthly views with 1 follower.",
    ],
    sources=[
        ("Pinterest Help Center — Analytics", "https://help.pinterest.com/en/business/article/pinterest-analytics"),
        ("Pinterest Business", "https://business.pinterest.com/"),
        ("Pinterest Trends", "https://trends.pinterest.com/"),
        ("Pinterest Help Center — Pin performance and distribution", "https://help.pinterest.com/en/business/article/pin-performance-and-distribution"),
        ("Pinterest Help Center — Create a Pin from an image or video", "https://help.pinterest.com/en/article/create-a-pin-from-an-image-or-video"),
        ("Pinterest Community Guidelines", "https://policy.pinterest.com/en/community-guidelines-2025"),
    ],
))

GUIDES.append(G(
    "pinterest-impressions",
    "pinterest-growth",
    "Pinterest Impressions: Why Yours Are Low and How to Raise Them",
    "Pinterest Impressions: Why Low & How to Raise Them",
    "Why your Pinterest impressions are low — or dropping — and how to raise them: new-account testing, keywords, fresh pins and seasonality, checked against our real account data.",
    "Low impressions on a new Pinterest account are normal — Pinterest is testing you. Here is why impressions start near zero, what raises them, and what our own graph actually did.",
    8,
    [
        ("Quick answer: low impressions are the starting state", [
            ("p", "An impression is one showing of your pin in someone's feed or search results. On a new account, impressions start low because Pinterest has no evidence about your pins yet, so it shows them to small test audiences and watches what happens. Our account's pins to this website recorded 142 impressions in the period to 12 November 2026, then 2,183 in the last 30 days measured on 25 November. Nothing was 'unlocked' — steady fresh pins with clear keywords gave the system more to match and more evidence to trust. If your impressions are low, work through the causes below in order before assuming anything is broken."),
        ]),
        ("Cause 1: your account is new and being tested", [
            ("p", "Pinterest distributes a new pin to a small audience first. If those people engage — click, save, watch — distribution widens; if not, it stalls. A brand-new account has no track record, so the tests are smaller and slower. This is also why pins often sit near zero for weeks and then move: ranking is earned over time, not granted at publish. Our per-pin data shows exactly this pattern — pins with 5 impressions in week one, and pins that earned their first outbound click weeks later with no edits."),
        ]),
        ("Cause 2: Pinterest cannot tell what your pin is about", [
            ("p", "Matching is keyword-driven. If your title, description, board name and image text do not contain the words people search for, Pinterest has nothing to match your pin against. This is the most common fixable cause of low impressions, and it is fully in your control: keyword-first titles, natural descriptions with related phrases, boards named for searches rather than cute labels. The [Pinterest SEO guide](/guides/pinterest-seo-guide/) is the complete system; the [keyword research guide](/guides/pinterest-keyword-research/) shows how to find the words for free."),
        ]),
        ("Cause 3: too few fresh pins", [
            ("p", "Each fresh pin is a new chance to match a search. An account with 5 pins has 5 lottery tickets; an account publishing fresh pins daily accumulates hundreds. Our impressions rose as the pin count went from 15 to 36 — more distinct titles meant more searches we could appear in. Fresh means genuinely new to Pinterest: a new image, or the same link with a new design and title. Re-pinning identical content does not count and can look like spam. See [pin strategy](/guides/pinterest-pin-strategy/) for a sustainable rhythm."),
        ]),
        ("Cause 4: seasonality and search demand", [
            ("p", "Some topics are searched in waves — holidays, back-to-school, New Year planning, wedding season. A pin published after its season's searches peak will underperform no matter how good it is. [Pinterest Trends](/guides/pinterest-trends-niche-research/) shows the shape of demand by month, so you can publish 6–10 weeks ahead of a peak instead of chasing it. If your niche itself has little search demand on Pinterest, impressions will stay low regardless — that is a niche problem, not a pin problem, and it is exactly what Trends is for."),
        ]),
        ("Cause 5: weak early engagement signals", [
            ("p", "When a test audience ignores a pin — no clicks, no saves, instant scroll-past — distribution stops. Weak signals usually trace back to a mismatch: the image promises one thing, the title says another, or the topic is too broad to interest the specific people shown it. On our account, saves were 0 across the first 36 pins to this website: our content earned clicks before it earned saves, which likely capped distribution. The [algorithm guide](/guides/pinterest-algorithm/) explains the four signals Pinterest names and how to strengthen each."),
        ]),
        ("How to raise impressions, in order", [
            ("ol", [
                "Fix relevance first: one clear search phrase per pin, in the title first. ([SEO guide](/guides/pinterest-seo-guide/))",
                "Publish fresh pins on a steady rhythm for at least 30 days before judging. ([Pin strategy](/guides/pinterest-pin-strategy/))",
                "Name boards for searches, and put each pin on its most relevant board first.",
                "Check demand in [Pinterest Trends](/guides/pinterest-trends-niche-research/) and publish ahead of seasonal peaks.",
                "Make pins worth opening: vertical 2:3 images, readable text, a title that matches the page it links to.",
                "Review monthly in [Analytics](/guides/pinterest-analytics-explained/): keep the topics earning impressions, retire the ones that never move.",
            ]),
        ]),
        ("What our graph actually did", [
            ("img", "/assets/img/pinterest-analytics-overview.png", "Pinterest Analytics overview graph showing impressions climbing from near zero in late October to daily peaks above 700 by mid-November 2026.", "Our whole-account impressions graph, 30 October – 29 November 2026: near-zero at the start, daily peaks above 700 by mid-November. Early growth is spiky, not smooth."),
            ("p", "Two scopes, kept separate: the graph above is the whole account (10,637 impressions in 30 days). The pins pointing to this website alone recorded 2,183 impressions in the 30 days to 25 November, up from 142. Either way, the shape is the lesson: flat, then spiky, then climbing — driven by fresh pins accumulating, not by any single viral pin. Our top single pin by impressions in that window had 366; growth came from the long tail, not a hit."),
        ]),
        ("Why are my Pinterest impressions dropping?", [
            ("p", "This is a different problem from low impressions on a new account. Dropping means Pinterest was distributing your pins and then showed them less. If your pins have never been distributed at all, start with [why pins get no views](/guides/why-pins-get-no-views/) instead. For accounts that had impressions and lost them, the causes are usually ordinary — and our own graph shows most of them."),
            ("p", "Our whole-account daily impressions peaked at 714 on 10 November 2026 and again at about 700 on 25 November, then fell to about 320 a day across 26–28 November before recovering to about 480 on 30 November. The fall and the recovery both happened while our normal daily pinning continued. What the numbers actually showed was a peak followed by quieter days — plus a comparison effect: Pinterest Analytics compares the period you select against the period before it, so the days after a peak read as a decline (our 26 November–1 December window showed impressions down 34% against 21–25 November, while the week-on-week view was up 5%). Before you change anything, check whether you are looking at a real drop or at arithmetic. The [analytics guide](/guides/pinterest-analytics-explained/) shows how to read the comparison properly."),
            ("ul", [
                "Freshness decay: new pins get the first tests. As a pin ages, its early distribution fades and newer pins take over — so an account that stops publishing fresh pins watches impressions slide even if nothing else changed. Keep the rhythm in [pin strategy](/guides/pinterest-pin-strategy/).",
                "Seasonal demand passing its peak: if your topic's searches peak in specific months, impressions fall after the peak no matter how good the pins are. Check the shape in [Pinterest Trends](/guides/pinterest-trends-niche-research/) before blaming the account.",
                "Keyword drift: titles that slowly stop matching what people search — or many pins sharing one title — earn fewer matches over time. One distinct, search-first title per pin, per the [SEO guide](/guides/pinterest-seo-guide/).",
                "Test audiences not engaging: a pin shown to a small test audience that scrolls past gets shown less. That is the system working, not a penalty — the fix is a clearer promise and a more save-worthy format, not deletion.",
                "Small-number volatility: on a beginner account, a few hundred impressions a day means one quiet day looks like a collapse in percentage terms. Judge the 30-day trend, not the day.",
            ]),
            ("p", "What to do, in order: confirm the drop on a 30-day view (not a 7-day comparison against a peak); check Trends for a seasonal shape; keep publishing fresh pins on schedule; and audit the funnel — if impressions hold but clicks don't, that is a different problem, covered in [which pins get clicks](/guides/which-pins-get-clicks/). We can't promise any of this restores a peak on a schedule. On our account the recovery arrived on its own within days, which is exactly why panic edits are a mistake: they destroy the evidence you need to learn what actually moved."),
        ]),
    ],
    faqs=[
        ("What is a good number of impressions for a new Pinterest account?", "There is no official benchmark. Our beginner account went from 142 to 2,183 impressions (pins to this website) across its first month. Judge your own trend month over month rather than chasing someone else's number."),
        ("Why did my impressions suddenly drop?", "First check the comparison: Analytics measures your selected period against the one before it, so days after a peak always read as a decline — our late-November 2026 window showed impressions down 34% against the peak days while the week-on-week trend was still rising. Real causes beyond that: freshness fading on older pins, a seasonal topic passing its peak, fewer fresh pins, or a test audience that didn't engage. Check the 30-day trend and your topic's shape in Pinterest Trends before changing anything. On our account, daily impressions fell from about 700 to about 320 for three days in late November 2026 and recovered to about 480 within days, while our normal daily pinning continued."),
        ("My Pinterest impressions dropped — is my account in trouble?", "Usually not. Drops after a peak are normal on small accounts: freshness fades, seasons turn, and period comparisons exaggerate both. Check your email and account notices for any actual policy message from Pinterest; if there is none, treat the drop as distribution, not punishment. Keep publishing fresh pins, judge on 30 days, and don't delete pins in a panic — several of ours earned their first clicks weeks after publishing, untouched."),
        ("Do impressions matter if they don't become clicks?", "Yes — impressions are the top of the funnel and the first proof Pinterest is distributing you. But they are not traffic. Track pin clicks and outbound clicks alongside them."),
        ("How long before impressions pick up?", "On our account, the climb was visible within the first month of daily fresh pins, with individual pins often taking weeks to be placed. Give a new account 30–90 days of steady publishing."),
    ],
    key_takeaways=[
        "Low impressions on a new account are the normal starting state — Pinterest tests before it distributes.",
        "The biggest fixable cause is relevance: keyword-first titles, descriptions and board names.",
        "Fresh pins accumulate chances to match searches; our rise tracked pin count 15 → 36.",
        "Check seasonal demand in Pinterest Trends and publish ahead of peaks.",
        "Impressions dropping after a peak are usually freshness, seasonality or a comparison effect — check the 30-day trend before changing anything.",
        "Judge impressions monthly, as a trend — daily numbers on a new account are mostly noise.",
    ],
    sources=[
        ("Pinterest Help Center — Analytics", "https://help.pinterest.com/en/business/article/pinterest-analytics"),
        ("Pinterest Trends", "https://trends.pinterest.com/"),
        ("Pinterest Business", "https://business.pinterest.com/"),
        ("Pinterest Help Center — Pin performance and distribution", "https://help.pinterest.com/en/business/article/pin-performance-and-distribution"),
        ("Pinterest Help Center — Prevent rate limit blocks", "https://help.pinterest.com/en/article/rate-limit-blocks"),
    ],
))

GUIDES.append(G(
    "pinterest-trends-niche-research",
    "pinterest-strategy",
    "Pinterest Trends: How We Picked Our Niche (Gym to Gadgets)",
    "Pinterest Trends: How We Picked Our Niche",
    "How to use Pinterest Trends to pick a niche: our real story of dropping gym products for gadgets after the data showed where the searches actually are.",
    "We started with gym products. Pinterest Trends showed almost no demand there — and clear demand for gadgets. Here is how to read Trends, and the niche decision it changed for us.",
    8,
    [
        ("Quick answer: check demand before you create anything", [
            ("p", "Pinterest Trends is Pinterest's free tool that shows how search interest for a topic moves over time. Before you build content around a niche, search it there. When we did this with our first idea — gym products — the topic had essentially no presence: flat, tiny interest. Gadgets and home finds, by contrast, showed strong, steady demand. So we changed niche before investing months in the wrong one. That single check is the highest-value hour a beginner can spend, and this guide shows how to do it."),
        ]),
        ("Our story: gym first, data second, gadgets third", [
            ("p", "Our account did not start with a strategy. The first direction was gym products — a niche chosen because it sounded commercial, not because anyone had checked Pinterest demand for it. When we finally opened Pinterest Trends and searched gym-related terms, the interest was negligible: Pinterest users were simply not searching for that on this platform. Gadgets, kitchen tools and home finds told the opposite story — consistent search interest, the kind of visual, problem-solving products people plan purchases around. We moved the account's product work to gadgets. The lesson is not 'gadgets good, gym bad' — it is that the platform's own data should veto your first guess before you spend months on it."),
            ("p", "One related observation, labelled as observation: Pinterest's audience skews female in most published platform demographics, and categories like beauty, nails, home and crafts are visibly strong in Trends. Our own account's Audience Insights still shows 'Not enough data to display', so we cannot verify our audience split yet — we treat the female-majority point as a market observation to check in your own Analytics once Pinterest unlocks it, not as a fact about our account."),
        ]),
        ("How to read Pinterest Trends", [
            ("ol", [
                "Go to [Pinterest Trends](https://trends.pinterest.com/) and set the region to your target audience (we target US/UK/CA searches).",
                "Search your candidate topic. Look at the shape over 12–24 months: steady, growing, seasonal, or flat-near-zero?",
                "Compare two or three candidate topics side by side. Relative shape matters more than absolute numbers — Trends shows indexed interest, not raw search counts.",
                "Check the related terms and rising searches for the topic: they reveal the exact phrases people use, which become your pin titles.",
                "Note seasonal peaks. If interest spikes in specific months, plan to publish 6–10 weeks before the peak.",
                "Cross-check in Pinterest's own search bar: type the topic and read the autocomplete suggestions — those are real searches, and they feed straight into [keyword research](/guides/pinterest-keyword-research/).",
            ]),
        ]),
        ("What 'good demand' looks like", [
            ("img", "/assets/img/demand-shapes.svg", "Schematic diagram of three Pinterest Trends demand shapes: growing, flat/steady, and seasonal — with the advice to publish 45–90 days before seasonal peaks.", "The three shapes to look for in Pinterest Trends (schematic). Check your own topic's real curve before deciding anything."),
            ("table", ["Pattern in Trends", "What it means", "What to do"],
                [
                    ["Steady interest all year", "Evergreen demand", "Safe core niche; publish consistently"],
                    ["Clear seasonal spikes", "Planned, predictable demand", "Publish 6–10 weeks ahead of each peak"],
                    ["Rising over 12–24 months", "Growing topic", "Good timing to enter early"],
                    ["Flat and near-zero", "Pinterest users don't search this here", "Choose a different niche — this was gym for us"],
                    ["Spiky and unpredictable", "News/trend-driven", "Hard to build a pin library on; avoid as a core niche"],
                ]),
        ]),
        ("From niche to pins: what we did next", [
            ("p", "Choosing gadgets from Trends data shaped everything after: boards named for gadget and home searches, pins built around problem-solving products, and titles written from the phrases Trends and autocomplete surfaced. The same method applies to content niches: this website's own topics were checked the same way before guides were written. Once the niche is chosen, the [best niches guide](/guides/best-niches-for-pinterest/) puts our choice in context, and [Pinterest SEO](/guides/pinterest-seo-guide/) turns the demand you found into pin titles."),
        ]),
        ("Pinterest Predicts 2027: the annual forecast (official list lands 8 December 2026)", [
            ("p", "Once a year Pinterest publishes Predicts — its own forecast of the trends it expects to grow, built from the searches happening on Pinterest itself. The 2027 edition is scheduled for release on 8 December 2026. We are writing this section before that date on purpose: the method below is ready now, and the actual 2027 list will be added here once Pinterest publishes it. We do not guess trends — a forecast copied from a blog that also hasn't seen the list helps nobody."),
            ("p", "How to use Predicts when it lands: (1) read the official list on Pinterest's own Predicts page; (2) shortlist only the trends that fit your niche and that you can genuinely create for; (3) cross-check each one in Pinterest Trends to see whether searches are already moving; (4) publish 45–90 days ahead of the moment people act on the trend, because Pinterest planning happens weeks before the event. A trend you cannot pin about honestly for a month is not your trend, however exciting the headline."),
            ("callout", "Status of this section", "Prepared 3 December 2026. The official Pinterest Predicts 2027 list releases on 8 December 2026; this section will be updated with the real list — and what it means for beginners — after that date. Until then, treat any '2027 trends' list you see elsewhere as speculation."),
        ]),
        ("Limits of the tool — honestly", [
            ("ul", [
                "Trends shows relative interest, not exact search volumes. Use it to compare and to time, not to forecast traffic numbers.",
                "Region matters: set it to your audience's region or you will optimise for the wrong searches.",
                "Demand is necessary, not sufficient. A high-demand niche with brutal competition still needs a specific angle — a sub-topic, a format, a promise — to stand out.",
                "Re-check yearly. Niches rise and fade; the tool that vetoed gym for us can veto your current niche later.",
            ]),
        ]),
    ],
    faqs=[
        ("When does Pinterest Predicts 2027 come out?", "Pinterest's Predicts 2027 report is scheduled for release on 8 December 2026. This guide's Predicts section will be updated with the official list after that date — we don't publish guessed trends. Until then, use Pinterest Trends itself to check whether a topic's searches are already moving."),
        ("Is Pinterest Trends free?", "Yes — it is Pinterest's own free tool at trends.pinterest.com. You may need to be signed in with a business account for full features."),
        ("How do I know if a niche is too small?", "If the interest line sits flat near zero across 12–24 months and Pinterest's search autocomplete offers almost no related phrases, demand is too thin. That was our gym result."),
        ("Should I pick a niche I love or one with demand?", "Demand first, then find the angle inside it you can sustain. A niche you love with no Pinterest searches will not grow; a demand-backed niche you can tolerate for 90 days of pinning will."),
        ("Does Trends work outside the US?", "Trends covers several regions; set the region to where your audience is. We operate from Pakistan but target US/UK/CA searches, so we read the US data."),
    ],
    key_takeaways=[
        "Check demand in Pinterest Trends before creating anything — it vetoed our first niche (gym) and pointed us to gadgets.",
        "Read shape, not absolute numbers: steady, seasonal, rising, or flat-near-zero.",
        "Related terms and autocomplete phrases become your pin titles.",
        "Publish 6–10 weeks ahead of seasonal peaks.",
        "Label audience assumptions as observations until your own Analytics confirms them.",
    ],
    sources=[
        ("Pinterest Trends", "https://trends.pinterest.com/"),
        ("Pinterest Business", "https://business.pinterest.com/"),
        ("Pinterest Help Center", "https://help.pinterest.com/"),
        ("Pinterest Predicts (official annual trend report)", "https://business.pinterest.com/pinterest-predicts/"),
    ],
))

GUIDES.append(G(
    "our-pinterest-results",
    "pinterest-analytics",
    "Our Pinterest Results: Real Screenshots, Updated Monthly",
    "Our Pinterest Results: Real Screenshots, Monthly",
    "Our Pinterest results with real screenshots: impressions, pin clicks, outbound clicks and video views from one beginner account, updated every month.",
    "This page is our proof page: one beginner Pinterest account's real numbers, with screenshots, updated monthly. Small numbers, honestly labelled — so you can calibrate what early growth looks like.",
    7,
    [
        ("What this page is", [
            ("p", "This page publishes the actual results of the Pinterest account behind this website (@wexontech): impressions, pin clicks, outbound clicks, saves and video views, with screenshots from Pinterest Analytics. It exists because most Pinterest advice never shows its numbers. Ours are small — this is a beginner account in its first months — and that is the point: you can see what the early stage really looks like instead of comparing yourself to someone else's highlight reel. New months are appended; old numbers are never overwritten."),
        ]),
        ("November 2026 — whole account (30 Oct – 29 Nov 2026)", [
            ("img", "/assets/img/pinterest-analytics-overview.png", "Pinterest Analytics overview for @wexontech, last 30 days: 10.64k impressions, 363 engagements, 24 outbound clicks, 1 save, 415 total audience, 19 engaged audience.", "Analytics overview, 30 October – 29 November 2026. Impressions 10,637; engagements 363; outbound clicks 24; saves 1; total audience 415; engaged audience 19."),
            ("table", ["Metric (whole account, 30 days)", "Value"],
                [
                    ["Impressions", "10,637"],
                    ["Engagements", "363"],
                    ["Pin clicks", "338"],
                    ["Outbound clicks", "24"],
                    ["Saves", "1"],
                    ["Total audience", "415"],
                    ["Engaged audience", "19"],
                    ["Profile monthly views", "10k"],
                    ["Followers", "1"],
                ]),
            ("p", "Scope note: 'whole account' means every board and pin on @wexontech, including product pins. The pins pointing to this website are a subset, reported separately below. Mixing the two scopes is how growth stories get inflated, so we never do it."),
        ]),
        ("November 2026 — video pins (whole account)", [
            ("img", "/assets/img/video-pins-overview.png", "Pinterest Analytics filtered to Video Pins: 8.98k impressions, 286 engagements, 935 video views, 1.8k minutes total play time, 13 outbound clicks.", "Video Pins view, same 30 days: impressions 8,980; engagements 286; video views 935; total play time 1,800 minutes; outbound clicks 13."),
            ("p", "Video pins carried most of the account's distribution this month: 8,980 of 10,637 impressions and 13 of 24 outbound clicks. What those video numbers mean — and what Pinterest does not show — is covered in [video pins vs image pins](/guides/video-pins-vs-image-pins/)."),
        ]),
        ("25 November 2026 — pins to this website (claimed-site scope)", [
            ("img", "/assets/img/funnel-our-numbers.svg", "Funnel diagram of our numbers for pins to this website, 30 days to 25 November 2026: 2,183 impressions, 74 pin clicks (3.39%), 9 outbound clicks (0.41%), 0 saves.", "The funnel behind the totals above: 36 pins, 30 days to 25 November 2026. Each step is a small fraction of the one before — that is normal early-account behaviour."),
            ("table", ["Metric (36 pins to this website, last 30 days)", "12 Nov 2026 (15 pins)", "25 Nov 2026 (36 pins)"],
                [
                    ["Impressions (displayed total)", "142*", "2,183"],
                    ["Pin clicks", "2", "74"],
                    ["Outbound clicks", "0", "9"],
                    ["Engagements", "—", "83"],
                    ["Saves", "0", "0"],
                    ["Total audience", "—", "108"],
                    ["Engaged audience", "—", "6"],
                    ["Pin-click rate", "1.41%", "3.39%"],
                    ["Outbound rate", "0.00%", "0.41%"],
                ]),
            ("p", "*12 November is a per-pin sum; displayed totals and per-pin sums differ because Pinterest groups same image+link pins (25 November per-pin sum: 2,492 impressions, 70 pin clicks, 7 outbound). Headline figures use Pinterest's displayed totals. The pin-by-pin breakdown is in [which pins get clicks](/guides/which-pins-get-clicks/)."),
        ]),
        ("What we learned this month", [
            ("ul", [
                "Impressions respond to fresh-pin volume and keyword clarity before anything else moves.",
                "Outbound clicks lag by weeks and need exact-page links; homepage links wasted early clicks.",
                "Saves are our weakest signal (0–1) — content was clickable before it was save-worthy. Fixing that is a current priority.",
                "Video pins earned distribution faster than our static pins this month, on a small sample — not a verdict. See the [honest comparison](/guides/video-pins-vs-image-pins/).",
                "Off-Pinterest links feed discovery too: Google crawled this site's [SEO guide](/guides/pinterest-seo-guide/) on 27 November 2026 via a YouTube Short link.",
            ]),
        ]),
        ("How to read this page", [
            ("p", "Treat these as one beginner account's early data in specific niches (gadgets/home products and Pinterest education), not as benchmarks. Your niche's demand, your keyword quality and your consistency will produce a different curve. The [growth roadmap](/guides/how-to-grow-on-pinterest/) explains the process behind the numbers; [Analytics explained](/guides/pinterest-analytics-explained/) defines every metric used here."),
        ]),
    ],
    faqs=[
        ("Are these numbers real?", "Yes — they are read from our own Pinterest Analytics, with screenshots on this page. Scopes and date ranges are labelled on every table."),
        ("Why are the numbers so small?", "Because the account is new. Publishing small real numbers is more useful than publishing large invented ones — and it shows the actual shape of early growth."),
        ("How often is this page updated?", "Monthly, with new screenshots appended. Previous months stay as they were recorded."),
        ("Can I copy your exact routine?", "The routine (3 fresh video pins a day, keyword-first titles, exact-page links) is documented in the [roadmap](/guides/how-to-grow-on-pinterest/) and [pin strategy](/guides/pinterest-pin-strategy/) guides. Your results will differ by niche and consistency."),
    ],
    key_takeaways=[
        "Whole account, 30 days to 29 Nov 2026: 10,637 impressions, 338 pin clicks, 24 outbound clicks, 935 video views.",
        "Pins to this website, 30 days to 25 Nov 2026: 142 → 2,183 impressions, 0 → 9 outbound clicks.",
        "Scopes are labelled and never mixed; screenshots back every headline number.",
        "Updated monthly, appended — never overwritten.",
    ],
    sources=[
        ("Pinterest Help Center — Analytics", "https://help.pinterest.com/en/business/article/pinterest-analytics"),
        ("Our Pinterest profile", "https://www.pinterest.com/wexontech/"),
        ("Pinterest Help Center — Review Audience Insights", "https://help.pinterest.com/en/business/article/audience-insights"),
    ],
))


GUIDES.append(G(
    "pinterest-analytics-explained",
    "pinterest-analytics",
    "Pinterest Analytics Explained: Impressions vs Pin Clicks vs Outbound Clicks vs Saves",
    "Pinterest Analytics Explained: Every Metric",
    "Pinterest Analytics explained in plain language: impressions, pin clicks, outbound clicks, saves and video metrics — with our real screenshots and rates.",
    "Pinterest Analytics has four numbers that matter and a funnel that connects them. Here is what each metric means, what Pinterest hides, and what our real rates look like.",
    9,
    [
        ("Quick answer: four metrics, one funnel", [
            ("img", "/assets/img/funnel-our-numbers.svg", "Funnel diagram: 2,183 impressions became 74 pin clicks (3.39%) and 9 outbound clicks (0.41%) on our account's pins to this website, 30 days to 25 November 2026.", "Our real funnel, 30 days to 25 November 2026 (36 pins to this website). Read every metric as a step in this funnel, never on its own."),
            ("p", "Pinterest Analytics reports a funnel. Impressions: your pin was shown. Pin clicks: someone opened your pin. Outbound clicks: someone clicked through to your website. Saves: someone saved your pin to their board. Each step is a smaller subset of the one before, and each answers a different question — Am I being shown? Am I interesting? Am I sending traffic? Am I worth keeping? On our pins to this website (last 30 days, 25 November 2026) the funnel ran 2,183 impressions → 74 pin clicks → 9 outbound clicks, with 0 saves. Read your own funnel the same way and the weak step tells you what to fix."),
            ("img", "/assets/img/pinterest-analytics-overview.png", "Pinterest Analytics overview showing impressions, engagements, outbound clicks, saves, total audience and engaged audience for the last 30 days.", "The Analytics overview cards: impressions, engagements, outbound clicks, saves, total audience, engaged audience. Pin clicks appear in the performance graph's metric selector and in Top Pins sorting."),
        ]),
        ("Impressions: 'Pinterest showed my pin'", [
            ("p", "An impression is one showing of your pin — in search results, in the home feed, or on a board. It is the top of the funnel and the first proof of distribution. Impressions respond to relevance (keywords), freshness (new pins) and early engagement. Low impressions on a new account are normal; the [impressions guide](/guides/pinterest-impressions/) covers causes and fixes. Never judge a pin by impressions alone: our most-impressed pin (366 impressions) earned zero outbound clicks."),
        ]),
        ("Pin clicks: 'someone opened my pin'", [
            ("p", "A pin click (also called a closeup) means someone tapped your pin to see it bigger — your image and title earned attention. The pin-click rate (pin clicks ÷ impressions) measures how compelling your pins look in the feed. Ours rose from 1.41% to 3.39% across our first month as titles became keyword-first and images clearer. If impressions are healthy but pin clicks are near zero, the problem is the pin's face: image, title, or a mismatch between the two."),
        ]),
        ("Outbound clicks: 'someone visited my website'", [
            ("p", "An outbound click is the traffic metric: the person left Pinterest for your page. It is the rarest step — 0.41% of our impressions — and the one that pays for everything else. Outbound clicks need three things: a pin that earns the open, a promise the landing page keeps, and a link to the exact page promised (never your homepage). If pin clicks are healthy but outbound clicks are zero, check the destination first. Our full pin-by-pin outbound data is in [which pins get clicks](/guides/which-pins-get-clicks/)."),
        ]),
        ("Saves: 'someone kept my pin for later'", [
            ("p", "A save means a user stored your pin on their board — the strongest 'this is useful' signal Pinterest names, and one of the engagement factors behind distribution. Saves favour content people plan around: checklists, how-tos, recipes, ideas to try later. Our early pins earned clicks but almost no saves (0 across 36 pins to this website; 1 account-wide), which likely capped our distribution. If your saves are zero, your content may be interesting in the moment but not worth keeping — a fixable content problem, covered in the [algorithm guide](/guides/pinterest-algorithm/)."),
        ]),
        ("Engagements, total audience, engaged audience", [
            ("ul", [
                "Engagements: the combined count of interactions (pin clicks, saves, outbound clicks and similar actions) — a summary number, useful for trend-watching, too blunt for decisions.",
                "Total audience: the number of people who saw your pins in the period. Ours: 415 (whole account, 30 days to 29 November 2026).",
                "Engaged audience: the number who interacted. Ours: 19. The gap between the two is normal — most viewers never interact with anything.",
            ]),
        ]),
        ("Video metrics: the five Pinterest gives you", [
            ("p", "For video pins, Pinterest reports exactly five metrics: video views, average play time, total play time, played to 95%, and 10-second plays. There is no percentage-watched curve and no drop-off graph — anyone showing you one for Pinterest is showing you another platform. On our whole account's video pins (30 days to 29 November 2026): 8,980 impressions, 935 video views, 1,800 minutes total play time, 13 outbound clicks. Per-pin average play times on our 30-second video ads ranged from 0:02 to 0:27 in the 25 November audit, and 10-second plays typically ran at 50–80% of views — about half of viewers leave inside 10 seconds, which is why the first seconds of a video pin carry the whole result. See [video pins vs image pins](/guides/video-pins-vs-image-pins/)."),
        ]),
        ("What Pinterest does not show you", [
            ("img", "/assets/img/audience-insights.png", "Pinterest Audience Insights showing 'Not enough data to display' for interests, age, gender, location and device.", "Our Audience Insights today: every breakdown says 'Not enough data to display'. Pinterest unlocks demographics only after a minimum audience — until then, any claim about 'my audience' is a guess."),
            ("ul", [
                "Audience demographics (age, gender, location, device) until your audience passes a minimum size.",
                "Video retention curves — only the five summary metrics above.",
                "Exact search volumes. Trends shows relative interest, not counts.",
                "A single clean total: displayed totals and per-pin sums can differ because Pinterest groups pins with the same image and link. We publish displayed totals and note the difference.",
            ]),
        ]),
        ("Free calculator: your engagement rate and outbound click rate", [
            ("p", "Two rates turn raw Analytics numbers into something comparable month to month. Engagement rate = (saves + pin clicks + comments) ÷ impressions — how often people who saw your pins did anything at all. Outbound click rate = outbound clicks ÷ impressions — how often an impression became a website visit, the number this whole site is built around. Enter your own figures below; everything runs in your browser and nothing is sent anywhere. There is deliberately no earnings estimate — Pinterest pays $0 per view, and a calculator that invents income would be lying to you."),
            ("html", """<div class="calc" id="pinCalc">
<h3>Pinterest rate calculator</h3>
<div class="row">
<div><label for="cImp">Impressions</label><input id="cImp" type="number" min="0" inputmode="numeric" value="2183"></div>
<div><label for="cPinClicks">Pin clicks</label><input id="cPinClicks" type="number" min="0" inputmode="numeric" value="74"></div>
<div><label for="cSaves">Saves</label><input id="cSaves" type="number" min="0" inputmode="numeric" value="0"></div>
<div><label for="cComments">Comments</label><input id="cComments" type="number" min="0" inputmode="numeric" value="0"></div>
<div><label for="cOut">Outbound clicks</label><input id="cOut" type="number" min="0" inputmode="numeric" value="9"></div>
</div>
<div class="out">
<div class="res"><div class="lab">Engagement rate</div><div class="val" id="cEngRate">—</div><div class="sub" id="cEngSub"></div></div>
<div class="res"><div class="lab">Outbound click rate</div><div class="val" id="cOutRate">—</div><div class="sub" id="cOutSub"></div></div>
</div>
<p class="note">Pre-filled with our real numbers: pins to this website, 30 days to 25 November 2026 (2,183 impressions, 74 pin clicks, 0 saves, 9 outbound clicks). Replace them with yours. Rates from tiny impression counts swing wildly — judge them monthly, on 30-day totals.</p>
</div>"""),
            ("p", "Worked example, from our own account: in the 30 days to 25 November 2026, the 36 pins pointing to this website recorded 2,183 impressions, 74 pin clicks, 0 saves and 9 outbound clicks. Engagement rate = (0 + 74 + 0) ÷ 2,183 = 3.39%. Outbound click rate = 9 ÷ 2,183 = 0.41%. For comparison, our whole account in the 30 days to 29 November 2026 recorded 363 engagements on 10,637 impressions — 3.41% by Pinterest's own engagements figure. Those are beginner numbers, published so you can calibrate, not benchmarks to chase. Pinterest's displayed 'engagements' can include actions beyond the three inputs here, which is why the calculator labels its formula plainly instead of pretending to be Pinterest's."),
            ("p", "How to use the rates: if impressions grow but engagement rate falls, your new pins are reaching people who don't care — tighten keywords and promises. If engagement holds but outbound rate falls, people open pins and don't click through — the page behind the pin isn't keeping the promise. Track both monthly alongside the raw counts, per the routine below."),
        ]),
        ("How to read your analytics monthly", [
            ("ol", [
                "Start at the funnel: impressions → pin clicks → outbound clicks. Find the step with the worst rate; that is your bottleneck.",
                "Sort Top Pins by outbound clicks, not impressions. Make more of what sends traffic.",
                "Compare this month to last month on the same scope (whole account vs one board vs one destination). Never mix scopes.",
                "Check saves separately: zero saves with healthy clicks means 'interesting but not keepable' content.",
                "Write down one change for next month. Analytics you don't act on is just weather reporting.",
            ]),
        ]),
        ("Watch: our video on this", [
            ("p", "We publish one short video per guide on our YouTube channel. This is the one for this guide."),
            ("video", "heSy0x5Rp7w", "Judge Pinterest on Clicks, Not Impressions", "Our video on reading the funnel: impressions flatter, outbound clicks pay the bills. It was published for our analytics coverage and links this guide's topic."),
        ]),
    ],
    faqs=[
        ("What is a good outbound click rate on Pinterest?", "There is no official benchmark. Ours was 0.41% of impressions in our first month (pins to this website). Compare your rate to your own previous month, and to the step before it in the funnel."),
        ("Why don't my per-pin numbers add up to the total?", "Pinterest groups pins with the same image and link in some views, and data is estimated in real time. Use displayed totals as headlines and per-pin rows for detail — and say which you are using."),
        ("How often does Pinterest Analytics update?", "Most metrics update in near real time; audience metrics lag by about a day. Daily swings on a small account are mostly noise — decide monthly."),
        ("Can I see which searches found my pins?", "Not directly in Analytics. Use Pinterest Trends and search autocomplete to understand demand, and your pin titles to match it — see [keyword research](/guides/pinterest-keyword-research/)."),
    ],
    key_takeaways=[
        "Four metrics, one funnel: impressions → pin clicks → outbound clicks, with saves as the 'worth keeping' signal.",
        "Our real rates (25 Nov 2026): pin-click rate 3.39%, outbound rate 0.41%, saves 0.",
        "Video pins get only five metrics — no retention graph exists.",
        "Audience demographics stay hidden until your audience is big enough; ours still shows 'Not enough data'.",
        "Sort by outbound clicks to find what actually sends traffic.",
    ],
    sources=[
        ("Pinterest Help Center — Analytics", "https://help.pinterest.com/en/business/article/pinterest-analytics"),
        ("Pinterest Business", "https://business.pinterest.com/"),
        ("Pinterest Trends", "https://trends.pinterest.com/"),
        ("Pinterest Help Center — Pin performance and distribution", "https://help.pinterest.com/en/business/article/pin-performance-and-distribution"),
        ("Pinterest Help Center — Review Audience Insights", "https://help.pinterest.com/en/business/article/audience-insights"),
    ],
))

GUIDES.append(G(
    "which-pins-get-clicks",
    "pinterest-analytics",
    "Which Pins Get Clicks: What Our 36 Pins Actually Did",
    "Which Pins Get Clicks: Our 36-Pin Data",
    "Which pins get clicks on Pinterest? Our 36 pins' real data: impressions but no clicks explained, the top pin that sent zero visits, and 7 pins that sent one each.",
    "We tracked all 36 pins pointing to this website. The most-impressed pin sent zero visitors; seven pins sent one each. Here is the full honest breakdown — and the lessons in it.",
    8,
    [
        ("Quick answer: impressions and clicks are different pins", [
            ("p", "Across the 36 pins pointing to this website (last 30 days, measured 25 November 2026), the pin with the most impressions — 'Want to understand how Pinterest affiliate marketing works?' with 366 impressions and 8 pin clicks — earned zero outbound clicks. Meanwhile seven different pins earned exactly one outbound click each, and no pin earned more than one. Twenty-nine of 36 pins earned no outbound clicks at all. That is the single most useful lesson in our data: the pins Pinterest shows most are not automatically the pins that send traffic, and early outbound clicks arrive one at a time, spread across many pins."),
        ]),
        ("The totals", [
            ("img", "/assets/img/funnel-our-numbers.svg", "Funnel diagram of the 36 pins to this website: 2,183 impressions, 74 pin clicks, 9 outbound clicks, 0 saves (30 days to 25 November 2026).", "The totals as a funnel: most impressions never became clicks, and most clicks never left Pinterest. The pin-by-pin story below explains why."),
            ("table", ["Metric (36 pins to this website, 30 days)", "Displayed total", "Per-pin sum"],
                [
                    ["Impressions", "2,183", "2,492"],
                    ["Pin clicks", "74", "70"],
                    ["Outbound clicks", "9", "7"],
                    ["Engagements", "83", "77"],
                    ["Saves", "0", "0"],
                ]),
            ("p", "Displayed totals and per-pin sums differ because Pinterest groups pins with the same image and link, and the data is estimated in real time. We publish both and label them — the per-pin rows below are the detail behind the headline."),
        ]),
        ("The seven pins that sent a visitor", [
            ("p", "Per-pin rows show seven pins with exactly one outbound click each: four of the twelve duplicate-title 'How to Earn Money with Pinterest — 6 Legitimate Methods' pins (140, 69, 65 and 53 impressions), the 'Are You a Student? Want to Earn Online? Start Here' presenter video pin (92 impressions), video ad #10 on Pinterest for YouTube Creators (46 impressions), and video ad #14 on Google AdSense (34 impressions). Notice what is not on this list: the 366-impression pin. And notice the spread: small-impression pins sent visitors while big-impression pins did not. At this scale, one click is one person — the pattern to learn from is the spread itself, not any single pin's 'success'."),
        ]),
        ("The duplicate-title lesson", [
            ("p", "Early on, we published twelve pins with the same title. On 12 November 2026 they had zero clicks of any kind. By 25 November, four of them had earned one outbound click each — with no edits made in between. Two honest lessons. First, time matters: pins get placed slowly, and 'zero clicks' in week one is not a final verdict. Second, duplicate titles waste matching potential: twelve identical titles compete for the same search instead of covering twelve different ones. We planned title fixes and never applied them, so no edit can be credited for those clicks — only time and the fresh pins published around them. Current practice: one distinct keyword-first title per pin, per the [SEO guide](/guides/pinterest-seo-guide/)."),
        ]),
        ("The student pin: our best video by views", [
            ("p", "Among our video pins, the student-focused presenter video — 'Are You a Student? Want to Earn Online? Start Here' — ranked first by views in the 25 November audit: 15 video views, 10 ten-second plays, and 1 outbound click. A specific audience in the title ('students') outperformed generic earning titles on the same account. Small sample, one pin — but it is why our routine now includes student-focused angles regularly, and why 'who is this for?' belongs in every title decision."),
        ]),
        ("What the zeros teach", [
            ("ul", [
                "29 of 36 pins earned impressions but zero outbound clicks. Early on, most pins are distribution experiments, not traffic sources.",
                "Saves were 0 across all 36. Content that gets opened but never kept is missing the 'save for later' value — checklists, steps and reference material save better than announcements.",
                "No pin earned more than 1 outbound click. At beginner scale, traffic is a long tail of single clicks, not a viral pin. Plan for the tail: many distinct pins, each matched to a specific search.",
                "Impressions without clicks usually mean the title/image promise and the landing page disagree — or the pin answers the question fully enough that nobody needs the click. Both are fixable: align the promise, and leave the full answer on the page.",
            ]),
        ]),
        ("Why are my Pinterest pins getting impressions but no clicks?", [
            ("p", "Split this problem in two, because the fixes are different. Impressions without pin clicks means people saw your pin and scrolled past: the image, the on-image text or the title didn't earn the open. Pin clicks without outbound clicks means people opened your pin and still didn't visit: the promise that earned the open wasn't kept by the destination. Our 36 pins to this website (last 30 days, measured 25 November 2026) ran 2,183 impressions → 74 pin clicks → 9 outbound clicks — 3.39% opened, 0.41% visited. Both leaks were present at once, which is normal at beginner scale."),
            ("p", "The clearest case is still our most-impressed pin: 366 impressions and 8 pin clicks, zero outbound clicks. Pinterest distributed it; people opened it; nobody left for the website. Set against the seven pins that each sent exactly one visitor — most with far fewer impressions — the lesson is that distribution and intent are different things. A pin can be shown to many people who were never going to click through, especially when the topic is broad or the title promises more than the page delivers."),
            ("ul", [
                "Title and promise mismatch: the title says one thing, the image shows another, the page delivers a third. Align all three — the [SEO guide](/guides/pinterest-seo-guide/) covers keyword-first titles that still describe the page honestly.",
                "Weak first frame: on video pins the first seconds decide the open; on image pins, text that is unreadable at feed size reads as decoration. If it can't be understood in a glance, it won't be opened.",
                "The pin answers everything: if the pin itself gives the full answer, there is nothing left to click for. Teach the point, keep the steps on the page.",
                "Destination mismatch: pins linked to a homepage (our early mistake) or to a page whose title doesn't match the pin's promise earn opens without visits. Link to the exact page promised, every time.",
                "Wrong test audience: broad topics get shown to broad audiences, most of whom were never interested. Specific titles — our student-focused pin was our #1 video by views — match narrower, higher-intent searches.",
            ]),
            ("p", "Diagnose before you fix: sort Top Pins by outbound clicks, then by impressions (the workflow is in the next section). High impressions with zero outbound clicks points at promise or destination; low impressions overall points back to distribution — start with [Pinterest impressions](/guides/pinterest-impressions/). And keep the metric definitions straight: impressions, pin clicks and outbound clicks measure different decisions, as [Pinterest Analytics explained](/guides/pinterest-analytics-explained/) sets out. None of this guarantees clicks — at our scale, 29 of 36 pins earned impressions and no visits at all. What it does is tell you which step to fix instead of changing everything at once."),
        ]),
        ("How to write Pinterest pin titles that earn clicks", [
            ("p", "A pin title has two jobs: match a search, then earn the open. Pinterest's Pin specs cap titles at 100 characters, and its ad specs note that depending on the device, the first 40 characters may be all that shows in people's feeds — so the search phrase and the promise belong at the front, not buried after a hook. Our formula is the one the [SEO guide](/guides/pinterest-seo-guide/) teaches for matching, pointed at clicks: [words people search] + [specific promise or audience]. 'Pinterest SEO: 5 Title Fixes That Get Pins Found' works as a shape because the phrase comes first and the benefit is concrete. Vague titles ('My Pinterest Journey', 'Tips You Need') match nothing and promise nothing — at beginner scale, with no follower base to carry them, they earn neither."),
            ("p", "Our own data shows both failure modes. Twelve pins published with one identical title — 'How to Earn Money with Pinterest — 6 Legitimate Methods' — had zero clicks of any kind on 12 November 2026: identical titles compete for the same search instead of covering twelve different ones (four later earned one outbound click each with no edits, which credits time, not the title). At the other end, our most-impressed pin's question title earned 366 impressions and 8 pin clicks but zero outbound clicks: it earned opens the destination didn't convert. The title that did both jobs was the specific one — 'Are You a Student? Want to Earn Online? Start Here' named its audience and ranked #1 among our video pins by views, with an outbound click to show for it. One pin each is not proof of a formula; it is evidence that specificity — a named audience, a named outcome — is what our click-earners share and our zeros lack."),
            ("ul", [
                "Title vs on-image text vs description — three different jobs. The title is what shows in feeds and search results: phrase first, promise second. On-image text is read at feed size in a glance: shorter than the title, never a copy of it. The description does not appear in the home or search feed at all — Pinterest uses it to judge relevance — so write it for matching (the phrase family, who it's for), not as a second headline.",
                "Numbers and formats only when they're true. '6 methods' earns its place only if the page lists six. A number the page doesn't deliver buys the open and loses the outbound click — the exact pattern above.",
                "One distinct title per pin, always. If two pins could swap titles unnoticed, one of them is matched to the wrong search.",
                "Promise only what the page delivers, in the page's own words where possible. The click chain — title → pin → page — breaks at whichever link disagrees.",
                "Frequency is not a title fix. Publishing more pins with weak titles multiplies the problem; the sustainable rhythm is in [pin strategy](/guides/pinterest-pin-strategy/), and it assumes each pin's title was written to be found and opened.",
            ]),
            ("p", "None of this guarantees clicks — 29 of our 36 pins earned impressions and no visits, titles included. What a keyword-first, specific, honest title does is remove the most common reason a shown pin is never opened, and the most common reason an opened pin is never visited. That is the part you control."),
        ]),
        ("How to use your own per-pin data", [
            ("ol", [
                "Sort Top Pins by outbound clicks monthly. Note the titles and topics of the pins that sent visitors.",
                "Sort by impressions. Find high-impression, zero-outbound pins — those are your promise/landing mismatches.",
                "Check saves. Zero saves across the board means your content format needs to change, not just your titles.",
                "Make the next month's pins more like the click-earners: same audience specificity, distinct keyword titles.",
                "Keep a simple log. Ours is public on [Our Pinterest Results](/guides/our-pinterest-results/), updated monthly.",
            ]),
        ]),
        ("Watch: our video on this", [
            ("p", "We publish one short video per guide on our YouTube channel. This is the one for this guide."),
            ("video", "6_SBV_62wAc", "366 Impressions, Zero Visitors?", "Our video version of this guide's data: the most-impressed pin sent zero visitors, and seven pins sent one each. Same 36-pin record, in 30 seconds."),
        ]),
    ],
    faqs=[
        ("Why does my top pin by impressions get no website visits?", "Impressions measure distribution, not intent. A pin can be shown widely to people who were never going to click through — or its title may promise something the landing page doesn't deliver. Our 366-impression pin earned 8 pin clicks and zero outbound clicks: people opened it, then didn't visit. That pattern points at the promise or the destination (including homepage links), not at distribution. If your pin gets impressions but no pin clicks at all, the problem is earlier — image, on-image text or title."),
        ("Do impressions without clicks hurt my account?", "There is no evidence they do — they are distribution experiments, and most early pins end there: 29 of our first 36 pins earned impressions with zero outbound clicks, and the account kept growing. What impressions without clicks do is diagnostic: they show which step of the funnel to fix. Don't delete the pins; fix the promise, the destination and the next titles instead."),
        ("How many outbound clicks should one pin get?", "At beginner scale, one is a real result — none of our 36 pins exceeded one in their first month. Traffic compounds across many pins over months, not from a single pin."),
        ("Should I delete pins with zero clicks?", "Generally no. Pins get placed slowly; several of ours earned their first click weeks after publishing with no edits. Deleting removes the chance. Fix future pins instead."),
        ("Do duplicate titles hurt?", "They waste matching potential: identical titles compete for one search instead of covering distinct ones. Give every pin its own keyword-first title."),
        ("How long should a Pinterest pin title be?", "Pinterest's Pin specs cap titles at 100 characters, but Pinterest does not publish an ideal length — anyone quoting one is guessing. Our practice: put the search phrase and the specific promise at the front (Pinterest's ad specs note the first 40 characters may be all that shows in feeds, depending on the device), keep it honest to the page, and give every pin its own title. Length matters less than order: phrase first, promise second."),
    ],
    key_takeaways=[
        "Top pin by impressions (366) → 0 outbound clicks. Impressions ≠ traffic.",
        "7 pins earned 1 outbound click each; none earned more. Early traffic is a long tail of single clicks.",
        "29 of 36 pins: impressions but zero outbound clicks. Most early pins are experiments.",
        "Duplicate titles wasted matching potential — and still earned clicks with time alone.",
        "Impressions without pin clicks = image/title problem; pin clicks without outbound clicks = promise/destination problem. Diagnose the step before fixing.",
        "The student-specific pin was our #1 video by views: name the audience in the title.",
    ],
    sources=[
        ("Pinterest Help Center — Analytics", "https://help.pinterest.com/en/business/article/pinterest-analytics"),
        ("Pinterest Help Center — Review Pin specs (title 100 characters max; description up to 800, not shown in feeds)", "https://help.pinterest.com/en/article/review-pin-specs"),
        ("Our Pinterest profile", "https://www.pinterest.com/wexontech/"),
        ("Pinterest Help Center — Pin performance and distribution", "https://help.pinterest.com/en/business/article/pin-performance-and-distribution"),
    ],
))

GUIDES.append(G(
    "video-pins-vs-image-pins",
    "pinterest-analytics",
    "Video Pins vs Image Pins: Our Numbers (Small Sample, Honest Answer)",
    "Video Pins vs Image Pins: Our Real Numbers",
    "Video pins vs image pins on Pinterest: our real numbers — outbound rates, average play times 0:02 to 0:27, and why our sample can't declare a winner.",
    "We ran both formats on one beginner account. Video pins earned distribution faster; outbound rates were nearly identical. Here are the numbers — and why we won't declare a winner from them.",
    8,
    [
        ("Quick answer: too close to call on our data", [
            ("p", "On our account, video pins earned impressions faster than image pins, but the outbound-click rates were nearly identical — and the samples are far too small to declare a winner. In the 25 November 2026 audit of pins to this website, video ads #1–#19 recorded roughly 829 impressions and 2 outbound clicks (0.24%), while static and older pins recorded roughly 1,663 impressions and 5 outbound clicks (0.30%). One click either way would flip that comparison. The honest answer is: choose the format you can produce consistently and well, measure your own rates monthly, and distrust anyone who declares a universal winner from data this size — including us."),
        ]),
        ("What our video pins actually did", [
            ("img", "/assets/img/video-pins-overview.png", "Pinterest Analytics Video Pins view: 8.98k impressions, 935 video views, 1.8k minutes total play time, 13 outbound clicks in 30 days.", "Whole-account video pins, 30 days to 29 November 2026: 8,980 impressions, 935 video views, 1,800 minutes of play time, 13 outbound clicks."),
            ("p", "Two scopes again. Whole account (30 days to 29 November 2026): video pins took 8,980 of 10,637 impressions and 13 of 24 outbound clicks — video carried distribution this month. Pins to this website (30 days to 25 November): 24 video pins recorded 1.24k impressions, 143 video views, 538 minutes of total play time, 3 outbound clicks and 0 saves. Video gets shown; whether it sends more traffic per impression than images is what our sample cannot yet answer."),
        ]),
        ("The retention reality: most viewers leave early", [
            ("p", "Pinterest gives video pins five metrics — video views, average play time, total play time, played to 95%, and 10-second plays — and no retention graph. In our 25 November audit of 30-second video ads, average play times ranged from 0:02 and 0:05 at the worst to 0:24, 0:26 and 0:27 at the best. Ten-second plays typically ran at 50–80% of views: roughly half of viewers leave inside 10 seconds. Played-to-95% was mostly 0–2 per video (one video reached 5). The practical lesson is brutal and simple: the first seconds decide everything. A video pin whose point arrives at second 20 is a video pin almost nobody finishes. Our routine now puts the hook in the first 3 seconds and real value inside 10 — and the best-retention pins are the ones that do."),
        ]),
        ("Where image pins still win", [
            ("ul", [
                "Saves: reference-style image pins (checklists, steps, comparisons) are built to be saved. Our saves were near zero across both formats — a content problem, not a format verdict — but save-worthy content is naturally static.",
                "Production cost: a good image pin takes minutes; a good video pin takes scripting, voiceover and editing. At equal rates, the cheaper format wins on volume.",
                "Clarity: a static pin's whole message is visible at a glance in search results. A video must earn the first 3 seconds before it says anything.",
            ]),
        ]),
        ("Where video pins win", [
            ("ul", [
                "Distribution speed: on our account this month, video pins accumulated impressions faster than our static pins.",
                "Demonstration: anything that moves, transforms or needs showing beats describing. Product demos and screen walkthroughs are video's home ground.",
                "Watch time as a signal: a pin people watch for 27 of 30 seconds sends a stronger engagement signal than a glance.",
            ]),
        ]),
        ("How to decide for your account", [
            ("ol", [
                "Pick the format you can produce well, every day, for 90 days. Consistency is the variable that actually moved our numbers.",
                "If you choose video: hook in 3 seconds, value by 10, one idea per pin, captions on screen (most viewing is muted).",
                "If you choose images: vertical 2:3, readable text, one clear promise, save-worthy content.",
                "Measure outbound rate per format monthly on your own account. After a few hundred impressions per format, your data beats anyone's opinion — including this guide's.",
                "Consider running both: video for distribution, images for saves. That is where our own routine is heading.",
            ]),
        ]),
        ("Watch: our video on this", [
            ("p", "We publish one short video per guide on our YouTube channel. This is the one for this guide."),
            ("video", "rt90Cbt_Tuw", "Video or Image Pins? Our Data Says", "Our video summary of this comparison: video earned distribution faster on our account, outbound rates were nearly identical, and the samples are too small to declare a winner."),
        ]),
    ],
    faqs=[
        ("Are video pins better than image pins on Pinterest?", "On our small sample: video earned impressions faster, outbound rates were nearly identical (0.24% vs 0.30%), and one click would flip the comparison. Too small to declare a winner — measure your own account."),
        ("How long should a Pinterest video pin be?", "Our routine uses 30 seconds. Whatever the length, average play time is the metric to watch: our best pins averaged 0:24–0:27 on 30-second videos; our worst, 0:02."),
        ("Why do people stop watching my video pins?", "Usually the hook: half our viewers left inside 10 seconds. Put the point in the first 3 seconds and real value by 10, with on-screen text for muted viewing."),
        ("Do video pins get saves?", "They can, but ours barely did (0–1). Save-worthy content — checklists, steps, references — tends to be static. Format follows content purpose."),
    ],
    key_takeaways=[
        "Our outbound rates: video 0.24% vs static 0.30% — one click flips it. No winner declared.",
        "Video carried distribution: 8,980 of 10,637 whole-account impressions in 30 days.",
        "Average play times ranged 0:02–0:27 on 30-second ads; ~half of viewers leave inside 10 seconds.",
        "Hook in 3 seconds, value by 10 — retention is decided almost immediately.",
        "Choose the format you can sustain for 90 days; measure your own rates monthly.",
    ],
    sources=[
        ("Pinterest Help Center — Analytics", "https://help.pinterest.com/en/business/article/pinterest-analytics"),
        ("Pinterest Business", "https://business.pinterest.com/"),
        ("Pinterest Help Center — Review Pin specs", "https://help.pinterest.com/en/article/review-pin-specs"),
        ("Pinterest Help Center — Pin performance and distribution", "https://help.pinterest.com/en/business/article/pin-performance-and-distribution"),
    ],
))

GUIDES.append(G(
    "pinterest-pin-strategy",
    "pinterest-growth",
    "Pin Strategy: How Many Pins, How Often, and Why Fresh Beats Repeated",
    "Pinterest Pin Strategy: How Many Pins & How Often",
    "Pinterest pin strategy for beginners: how many pins per day, why fresh pins beat repeats, batching, and the exact 3-a-day routine behind our account's growth.",
    "How many pins a day? The honest answer: as many fresh pins as you can sustain. Here is the routine behind our numbers, why fresh beats repeated, and how to batch a week of pins.",
    8,
    [
        ("Quick answer: consistency beats volume", [
            ("p", "There is no magic number of pins per day. What moved our account — from 142 to 2,183 impressions in a month on pins to this website — was a fixed daily rhythm of fresh pins sustained without gaps: 3 new video pins a day at 07:00, 15:00 and 20:00 Pakistan time, every day. A beginner publishing one good fresh pin daily for 90 days will outgrow someone who publishes 50 pins in a weekend and stops. Strategy is choosing a rhythm you can keep, making every pin fresh and keyworded, and reviewing monthly."),
        ]),
        ("Fresh pins: the rule underneath everything", [
            ("p", "Pinterest's distribution favours fresh pins — pins it has not seen before. Fresh means a new image, or the same destination presented with a genuinely new design and title. It does not mean re-pinning the identical image to more boards, and it does not mean near-identical copies with one word changed. Each fresh pin is a new chance to match a search; repeats compete with your own earlier pin for the same match. Our duplicate-title experiment proved the cost: twelve pins with one identical title earned zero clicks in their first weeks, while distinct titles around them grew. One destination can absolutely have many pins — they just each need their own design and their own keyword angle."),
        ]),
        ("How many pins per day? A decision framework", [
            ("table", ["Your situation", "Sustainable rhythm", "Why"],
                [
                    ["Complete beginner, limited time", "1 fresh pin/day", "Builds the habit and the evidence base without burnout"],
                    ["Beginner with a content library (blog, shop)", "2–3 fresh pins/day", "More distinct searches covered; our current rhythm"],
                    ["Established account with proven topics", "3–5 fresh pins/day", "Scale what the data already validated"],
                    ["Anyone tempted by 20+/day", "Don't", "Quality and distinctness collapse; spam patterns risk the account"],
                ]),
            ("p", "The right number is the largest one you can hold for 90 days with every pin still distinct and keyworded. If quality drops, the number is wrong, whatever it is."),
        ]),
        ("How many pins should you post per day? What Pinterest actually says", [
            ("p", "Pinterest does not publish an official ideal number of pins per day. Its business help page on pin performance and distribution says to create pins frequently and consistently to grow your following and reach, and to aim to create original content weekly — that is a floor about originality, not a daily quota. The only hard numbers Pinterest publishes are tool ceilings (its bulk creation tool accepts up to 200 pins at a time, and RSS auto-publish creates up to 200 pins per day); those are capacity limits for large catalogues, not recommendations for a beginner account. Any blog quoting an official daily target — 15, 25, 50 — is quoting old webinar folklore or another tool's advice, not current Pinterest guidance."),
            ("p", "More pins only help when each one is genuinely fresh. The same help page warns against repeatedly saving the same pins or uploading content that already exists on Pinterest: you may get flagged as spam and temporarily blocked from creating pins. That is the real risk of high volume — not a magic threshold, but repetition. Twenty near-identical pins compete with each other for the same searches and look like the behaviour Pinterest's spam rules describe. Our own practice is 3 fresh pins a day at fixed times, held since 19 November 2026; across the following month, impressions on pins pointing to this website rose from 142 to 2,183. We state that as context, not proof: titles, topics and pin count all changed together, so frequency alone cannot claim the credit. The honest rule is the one in the table above — pick the largest daily number you can keep fresh, keyworded and on-schedule for 90 days, and use scheduling (next section) to hold it without living on the platform."),
        ]),
        ("Seasonal content calendar: publish 45–90 days early", [
            ("p", "Pinterest is a planning platform: people search for Halloween ideas in September, Christmas gifts in October, and New Year organisation in December. A seasonal pin published in the event's own week is usually too late — the searches already peaked. The working rule is to publish seasonal pins 45–90 days before the moment people act. The table below is general planning guidance (not Pinterest data): pair each month with the searches building toward it, then confirm the shape for your own topics in [Pinterest Trends](/guides/pinterest-trends-niche-research/) before you commit a batch."),
            ("table", ["Publish in", "Searches building toward", "Pin angles that fit"],
                [
                    ["January", "New Year goals, organisation, fitness starts", "Routines, planners, small-space organisation"],
                    ["February", "Valentine's Day, early spring cleaning", "Gift ideas, cards, spring refresh on a budget"],
                    ["March", "Easter, spring home and garden", "Easter decor, garden planning, spring cleaning checklists"],
                    ["April", "Mother's Day (May), spring projects", "Gift guides, handmade ideas, outdoor projects"],
                    ["May", "Summer, weddings, Father's Day (June)", "Summer routines, wedding planning, gift ideas"],
                    ["June", "Summer travel, back-to-school planning begins", "Travel checklists, school-supply planning"],
                    ["July", "Back-to-school peak, late summer", "School routines, dorm ideas, study setups"],
                    ["August", "Autumn decor, Halloween planning starts", "Fall home ideas, Halloween costumes and decor"],
                    ["September", "Halloween peak, Thanksgiving planning", "Halloween party ideas, autumn recipes and decor"],
                    ["October", "Christmas planning and gift searches", "Gift guides, Christmas decor, advent ideas"],
                    ["November", "Christmas peak, New Year planning begins", "Christmas recipes, last-minute gifts, planners"],
                    ["December", "New Year, January organisation searches", "Goal planners, decluttering, fresh-start routines"],
                ]),
            ("p", "Two cautions. First, this calendar is a starting grid, not a promise: your niche may peak in different weeks, and Pinterest Trends shows your topic's real curve — trust the curve over the grid. Second, seasonal pins still need the same fundamentals as any pin: one clear search phrase, a fresh image, and a link to a page that keeps the promise. Seasonality multiplies good pins; it does not rescue vague ones."),
        ]),
        ("Batching: how we produce 3 a day without living on Pinterest", [
            ("img", "/assets/img/pinning-week.svg", "Diagram of our pinning week: batch-create a week of fresh pins in one sitting, publish 3 a day at fixed times, first-save each pin to its most relevant board, glance weekly, review monthly.", "Our actual rhythm since 19 November 2026: batch production, three fixed daily slots, monthly decisions. Consistency beats volume."),
            ("ol", [
                "Pick the week's topics from your keyword list — one search phrase per pin, no repeats.",
                "Write titles keyword-first, then the hook. The title is decided before any design work.",
                "Produce in batches: same template family, different content. We rotate visual styles so the account doesn't look like one repeated template.",
                "Schedule at fixed times. Pinterest's own scheduler and established tools both work; fixed times make your data comparable week to week.",
                "Link each pin to the exact page it promises. Batch the link check too — a wrong destination wastes the whole pin.",
            ]),
        ]),
        ("Boards: fewer, sharper", [
            ("p", "Boards are ranking assets, not folders. Name each board for a search people actually make, keep the count focused (a handful of sharp boards beats thirty vague ones), and save each new pin to its single most relevant board first. Board names carry keywords just like titles do — 'Gadget' worked for our product board because it matches searches; a cute name would not have. Review boards quarterly: merge near-duplicates, rename anything that doesn't read like a search. The full board setup — how many boards, naming, sections, covers and the quarterly tidy — is in the [board strategy guide](/guides/pinterest-board-strategy/); this page covers the pin rhythm that fills them."),
        ]),
        ("The 90-day review rhythm", [
            ("ul", [
                "Weekly (5 minutes): confirm pins went out on schedule; note any pin with unusual early clicks.",
                "Monthly (30 minutes): read the funnel in [Analytics](/guides/pinterest-analytics-explained/); sort by outbound clicks; list next month's topics from what earned clicks.",
                "Day 90: full review against [Our Pinterest Results](/guides/our-pinterest-results/)-style baselines. Keep the rhythm, change the topics, or change the format — one variable at a time.",
            ]),
        ]),
    ],
    faqs=[
        ("How many pins per day is best for a new account?", "The most you can sustain with every pin fresh and keyworded. We run 3 a day; 1 a day held for 90 days beats bursts. There is no official number."),
        ("Is posting more pins per day better?", "Only if every extra pin is genuinely fresh — a new design with its own keyword angle. Pinterest's own help warns that repeatedly uploading content that already exists can get you flagged as spam and temporarily blocked from creating pins. More distinct pins cover more searches; more near-identical pins compete with themselves. Sustainability beats volume."),
        ("Can I pin the same link multiple times?", "Yes — with a new design and a new keyword angle each time. Identical repeats compete with themselves and can look like spam."),
        ("What time of day should I pin?", "Pick fixed times and keep them, so your data stays comparable. We use 07:00, 15:00 and 20:00 local time. Consistency matters more than the specific hour."),
        ("Should I delete old pins that never got clicks?", "Generally no — pins get placed slowly and some of ours earned first clicks weeks later untouched. Fix future pins; leave the library intact."),
    ],
    key_takeaways=[
        "Consistency beats volume: a fixed daily rhythm for 90 days is the strategy.",
        "Fresh pins only: new design + distinct keyword title per pin, even for the same link.",
        "Our rhythm: 3 fresh video pins a day at fixed times — impressions 142 → 2,183 in a month.",
        "Boards named for searches, each pin to its most relevant board first.",
        "Review monthly on outbound clicks; change one variable at a time.",
    ],
    sources=[
        ("Pinterest Business", "https://business.pinterest.com/"),
        ("Pinterest Help Center", "https://help.pinterest.com/"),
        ("Pinterest Help Center — Pin performance and distribution", "https://help.pinterest.com/en/business/article/pin-performance-and-distribution"),
        ("Pinterest Trends", "https://trends.pinterest.com/"),
        ("Pinterest Help Center — Create a Pin from an image or video", "https://help.pinterest.com/en/article/create-a-pin-from-an-image-or-video"),
        ("Pinterest Help Center — Review Pin specs", "https://help.pinterest.com/en/article/review-pin-specs"),
        ("Pinterest Community Guidelines", "https://policy.pinterest.com/en/community-guidelines-2025"),
    ],
))


GUIDES.append(G(
    "pinterest-seo-guide",
    "pinterest-seo",
    "Pinterest SEO Guide: Keywords, Titles, Boards and Fresh Pins",
    "Pinterest SEO Guide: Keywords, Titles & Boards",
    "Pinterest SEO explained: keyword-first titles, descriptions, boards, fresh pins and alt text — the complete system behind our growth, with real data.",
    "Pinterest SEO is how pins get found: the right words in titles, descriptions, boards and image text. This is the complete system — the same one behind our account's move from 142 to 2,183 impressions.",
    11,
    [
        ("Quick answer: Pinterest SEO in one paragraph", [
            ("p", "Pinterest SEO means putting the exact words people search for into your pin titles, descriptions, board names, image text and alt text, so Pinterest can match your pins to searches — then publishing fresh pins consistently so the system has more chances to rank you. It is the highest-leverage skill on the platform: our account's impressions on pins to this website rose from 142 to 2,183 in a month once every pin carried its own keyword-first title. This guide is the full system, in the order to apply it."),
        ]),
        ("How Pinterest search works", [
            ("p", "Pinterest is a visual search engine. A user types a phrase — 'small kitchen gadgets', 'pinterest seo', 'student side hustle ideas' — and Pinterest returns pins whose text and image signals match that phrase, ranked by relevance, pin quality and freshness, and engagement history. Unlike a social feed, a pin does not need followers to rank; it needs to match. That is why a brand-new account with 1 follower (ours) can reach 10k monthly views: search does the distribution, not the audience."),
        ]),
        ("Step 1: one keyword phrase per pin", [
            ("img", "/assets/img/seo-surfaces.svg", "Diagram of the seven places Pinterest keywords go: pin title, pin description, board name, board description, image text, alt text, profile name and bio, plus the first save to the most relevant board.", "The seven keyword surfaces. Pinterest matches pins to searches using all of them — the title carries the most weight, but the others are free relevance you control."),
            ("p", "Every pin targets one main search phrase — the words a real person would type. Find phrases with the free methods in the [keyword research guide](/guides/pinterest-keyword-research/): Pinterest search autocomplete, Pinterest Trends related terms, and the guided-search chips Pinterest shows under results. Specific beats broad: 'pinterest seo for beginners' is matchable; 'pinterest tips' is a crowd. Write the phrase down before you design anything — the title comes first, the image second."),
        ]),
        ("Step 2: keyword-first titles", [
            ("p", "Put the search phrase at the start of the title, then add the benefit or hook: 'Pinterest SEO: 5 Title Fixes That Get Pins Found'. The first characters carry the most weight in matching and in the feed, where titles truncate. Keep titles honest — a title that promises what the pin and page don't deliver earns opens without outbound clicks, the exact pattern our 366-impression, zero-visit pin showed. One distinct title per pin, always: our twelve duplicate titles earned zero clicks for weeks (see [which pins get clicks](/guides/which-pins-get-clicks/))."),
        ]),
        ("Step 3: descriptions that support, not stuff", [
            ("p", "Write 2–3 natural sentences that include the main phrase and close relatives — the words a searcher might use instead. Descriptions support matching for longer, specific searches; they are not a keyword dump. End with a clear reason to click through and the honest line about what the page contains. If the pin carries an affiliate link, the disclosure belongs here too — see the [affiliate guide](/guides/pinterest-affiliate-marketing-guide/) for the rules."),
        ]),
        ("Step 4: boards named for searches", [
            ("p", "Board names are ranking assets. Name each board the way people search — 'Pinterest SEO Tips', 'Small Kitchen Gadgets' — not with cute or personal labels. Write board descriptions with the same keyword discipline, and save each new pin to its single most relevant board first; that first save is a strong topical signal. Keep boards focused: a handful of sharp boards beats dozens of overlapping ones. How many boards to start with, sections versus separate boards, and what to do with old boards is covered in the [board strategy guide](/guides/pinterest-board-strategy/)."),
        ]),
        ("Step 5: image text and alt text", [
            ("p", "Pinterest reads the text on your pin image, and so do people scrolling muted feeds. Put the key phrase or a short readable version of it on the image itself — large enough to read at thumbnail size. Then write alt text: a plain, accurate description of the image including the topic. Alt text is an accessibility feature first and a relevance signal second; write it for a person who cannot see the image, and the keyword takes care of itself."),
        ]),
        ("Step 6: fresh pins, consistently", [
            ("p", "Ranking favours fresh pins — new images, or the same destination with a genuinely new design and title. A steady rhythm of fresh pins gives Pinterest new evidence daily and covers more distinct searches. Our routine is 3 fresh video pins a day at fixed times; the [pin strategy guide](/guides/pinterest-pin-strategy/) explains how to choose and batch your own rhythm. Fresh does not mean frantic: near-identical repeats compete with your own pins and can read as spam."),
        ]),
        ("Step 7: link to the exact page", [
            ("p", "Every pin links to the specific page it promises — the guide, product or post — never your homepage. Exact-page links convert pin clicks into outbound clicks; homepage links waste them. This was one of our own early mistakes: pins linked to the homepage earned impressions while the outbound clicks stayed at zero. Match the page's title to the pin's promise, and the click has somewhere honest to land."),
        ]),
        ("Step 8: measure and iterate monthly", [
            ("p", "Once a month, open [Analytics](/guides/pinterest-analytics-explained/), sort Top Pins by outbound clicks, and list the titles and topics that sent visitors. Next month's pins should be more like those — distinct titles, same proven demand. Check impressions for distribution health, pin-click rate for image/title quality, and saves for keep-worthiness. Change one variable at a time so you know what worked. Our public log of exactly this process is [Our Pinterest Results](/guides/our-pinterest-results/). One prerequisite for domain-level numbers: your website must be claimed, so Pinterest attributes pins from your domain to you — see [how to claim your website on Pinterest](/guides/claim-website-pinterest-rich-pins/)."),
        ]),
        ("Pinterest SEO checklist", [
            ("table", ["Element", "Rule", "Common mistake"],
                [
                    ["Pin title", "Search phrase first, then benefit", "Clever titles with no searchable words"],
                    ["Description", "Natural sentences, related phrases", "Keyword stuffing or empty descriptions"],
                    ["Board name", "Reads like a search", "Cute/personal board names"],
                    ["Image text", "Readable at thumbnail size", "Tiny text or no text at all"],
                    ["Alt text", "Accurate description incl. topic", "Left blank"],
                    ["Freshness", "New design + new title per pin", "Re-pinning identical images"],
                    ["Destination", "Exact page promised", "Homepage links"],
                    ["Rhythm", "Fixed daily/weekly schedule", "Bursts, then silence"],
                ]),
            ("p", "This table is the summary. The full tick-box version — setup, keywords, pin, board, publish and review checks you run before every publish and on review days — lives on the [Pinterest SEO checklist](/guides/pinterest-seo-checklist/) page. This guide teaches the system and why each rule matters; the checklist is the audit routine that makes sure you actually applied it."),
        ]),
        ("Watch: our video on this", [
            ("p", "We publish one short video per guide on our YouTube channel. This is the one for this guide — and our best-performing video so far."),
            ("video", "sNXKQqr-gR4", "Pinterest Profile for Students: 2 Places Beginners Must Fix in 2026 (No Website Needed)", "Our most-watched video (about 875 views by 1 December 2026): your profile is a search result too — the two places beginners must fix first. It links back to this guide."),
        ]),
    ],
    faqs=[
        ("Is Pinterest SEO different from Google SEO?", "Yes. Pinterest SEO matches pins to searches inside Pinterest; Google SEO ranks web pages. The keyword discipline transfers, but titles, boards and fresh pins are Pinterest-specific levers."),
        ("How many keywords should a pin title have?", "One main phrase, placed first. Related phrases belong in the description. Stuffing titles with unrelated keywords weakens relevance."),
        ("Do hashtags help Pinterest SEO?", "Marginally at best. A few relevant hashtags are harmless, but titles and descriptions carry the matching. Never let hashtags substitute for a keyword-first title."),
        ("How long does Pinterest SEO take to work?", "Pins rank slowly — weeks, sometimes longer. Our impressions climbed across the first month of daily keyworded pins. Judge at 30–90 days, monthly."),
        ("Can I rank on Pinterest with no followers?", "Yes. Search-driven distribution does not require an audience. Our account reached 10k monthly views with 1 follower."),
    ],
    key_takeaways=[
        "One search phrase per pin, keyword-first in the title — this is the core of Pinterest SEO.",
        "Boards are ranking assets: name them for searches, save each pin to its most relevant board first.",
        "Fresh pins on a fixed rhythm; distinct title for every pin, even to the same page.",
        "Link to the exact page promised — homepage links waste clicks.",
        "Measure monthly by outbound clicks; iterate one variable at a time.",
    ],
    sources=[
        ("Pinterest Business", "https://business.pinterest.com/"),
        ("Pinterest Help Center", "https://help.pinterest.com/"),
        ("Pinterest Trends", "https://trends.pinterest.com/"),
        ("Pinterest Help Center — Pin performance and distribution", "https://help.pinterest.com/en/business/article/pin-performance-and-distribution"),
        ("Pinterest Help Center — Review Pin specs", "https://help.pinterest.com/en/article/review-pin-specs"),
        ("Pinterest Help Center — Create a Pin from an image or video", "https://help.pinterest.com/en/article/create-a-pin-from-an-image-or-video"),
        ("Google Search Central — SEO Starter Guide", "https://developers.google.com/search/docs/fundamentals/seo-starter-guide"),
    ],
))

GUIDES.append(G(
    "pinterest-keyword-research",
    "pinterest-seo",
    "Pinterest Keyword Research: Free Methods That Work",
    "Pinterest Keyword Research: Free Methods",
    "Pinterest keyword research with free tools: autocomplete, guided search, Trends and your own analytics — how to build a keyword list that ranks.",
    "You don't need paid tools to find Pinterest keywords. Pinterest's own search bar, Trends and your analytics will build a list that ranks — here is the exact free workflow we use.",
    8,
    [
        ("Quick answer: let Pinterest tell you the words", [
            ("img", "/assets/img/keyword-workflow.svg", "Flow diagram of free keyword research: Pinterest search autocomplete, guided-search chips, Pinterest Trends, one phrase per pin, monthly Analytics review.", "Our free keyword workflow. Every step uses Pinterest's own tools — no paid keyword tool required at beginner scale."),
            ("p", "The best Pinterest keywords are the phrases Pinterest itself suggests. Type a topic into Pinterest search and the autocomplete dropdown shows real searches people make; the guided-search chips under the results show related phrases; [Pinterest Trends](/guides/pinterest-trends-niche-research/) shows which topics have demand and when. Combine those three free sources into a simple spreadsheet — one phrase per pin — and you have a keyword list grounded in actual behaviour instead of guesses. This guide is the workflow, step by step."),
        ]),
        ("Method 1: search autocomplete (the gold mine)", [
            ("ol", [
                "Open Pinterest search and type your topic's first word or two — for example 'pinterest seo'.",
                "Read the autocomplete suggestions: each one is a real search phrase. Note the ones matching your content.",
                "Add a letter ('pinterest seo a…', 'pinterest seo b…') to surface more suggestions per letter.",
                "Click a suggestion and read the guided-search chips at the top of the results — related phrases Pinterest associates with the topic.",
                "Record exact phrasing. 'How to grow on Pinterest' and 'grow Pinterest account' are different searches; your titles should use the words as typed.",
            ]),
        ]),
        ("Method 2: Pinterest Trends for demand and timing", [
            ("p", "Autocomplete tells you what people type; Trends tells you whether the topic has demand and when it peaks. Search your candidate phrases in [Pinterest Trends](https://trends.pinterest.com/) with your audience's region selected. Prefer steady or rising shapes; note seasonal peaks and publish 6–10 weeks ahead of them. A phrase with great autocomplete suggestions but a flat-near-zero Trends line is a phrase few people search — that combination vetoed our first niche (gym products) before we wasted months on it."),
        ]),
        ("Method 3: your own analytics", [
            ("p", "Once pins are live, your Top Pins sorted by pin clicks and outbound clicks show which of your phrases actually matched demand. In our data, a student-specific title outperformed generic earning titles, and specific guide topics earned the outbound clicks. Feed those winners back into the list: expand the phrases that earned clicks into neighbouring phrases (same topic, different angle), and retire phrases that never earned impressions after a fair test. Your analytics are the only keyword tool that knows your account."),
        ]),
        ("Method 4: competitor pins (read, don't copy)", [
            ("p", "Search your phrase and read the top pins' titles. They reveal the phrasing Pinterest currently rewards for that search — word order, specificity, promise style. Use them to calibrate your own titles, never to copy designs or text. If every top pin for a phrase is a checklist, the search intent is 'give me steps'; match the intent with your own original version."),
        ]),
        ("Building the list: a simple spreadsheet", [
            ("table", ["Column", "What goes in it", "Example"],
                [
                    ["Phrase", "Exact search wording", "pinterest impressions low"],
                    ["Source", "Autocomplete / Trends / analytics", "Autocomplete"],
                    ["Demand shape", "Steady / seasonal / rising / flat", "Steady"],
                    ["Pin title", "Phrase first, then benefit", "Pinterest Impressions Low? 6 Causes & Fixes"],
                    ["Destination", "Exact page the pin links to", "/guides/pinterest-impressions/"],
                    ["Result", "Impressions / clicks after 30 days", "—"],
                ]),
            ("p", "One row per pin. The Result column is what turns a keyword list into a learning system: after a month, your own data tells you which phrases to expand. Ours is public in spirit on [Our Pinterest Results](/guides/our-pinterest-results/)."),
        ]),
        ("From phrase to pin title", [
            ("p", "Put the phrase first, then the benefit: 'Pinterest Keyword Research: Free Methods That Work'. Keep the phrase intact — reordering words to sound clever breaks the match. If the phrase is a question ('why are my pins getting no views'), keep the question form; people search in questions constantly. Then apply the rest of the [SEO system](/guides/pinterest-seo-guide/): description with related phrases, board named for the search, readable image text, exact-page link."),
        ]),
    ],
    faqs=[
        ("Do I need paid tools for Pinterest keyword research?", "No. Pinterest autocomplete, guided search, Trends and your own analytics cover the workflow. Paid tools add convenience and estimates; the phrases themselves come from Pinterest."),
        ("How many keywords do I need to start?", "Enough for your first month of pins: 20–30 distinct phrases in one niche is plenty. Quality of match beats list size."),
        ("Should I target broad or specific phrases?", "Specific. 'Pinterest impressions low' is matchable by a new account; 'Pinterest tips' is a crowd. Specific phrases also convert better because intent is clearer."),
        ("How often should I refresh my keyword list?", "Monthly, from your analytics: expand phrases that earned clicks, retire flat ones, and re-check seasonal timing in Trends."),
    ],
    key_takeaways=[
        "Autocomplete + guided search + Trends + your analytics = a complete free keyword workflow.",
        "Record exact phrasing; one phrase per pin, phrase first in the title.",
        "Specific phrases beat broad ones for new accounts.",
        "The Result column turns your list into a learning system — review monthly.",
        "Trends vetoes dead topics before you invest in them.",
    ],
    sources=[
        ("Pinterest Trends", "https://trends.pinterest.com/"),
        ("Pinterest Help Center", "https://help.pinterest.com/"),
        ("Pinterest Business", "https://business.pinterest.com/"),
        ("Pinterest Help Center — Pin performance and distribution", "https://help.pinterest.com/en/business/article/pin-performance-and-distribution"),
    ],
))

GUIDES.append(G(
    "pinterest-mistakes-to-avoid",
    "pinterest-growth",
    "12 Pinterest Mistakes Beginners Make (Including Ours)",
    "12 Pinterest Mistakes + Shadowban: What Kills Reach",
    "12 Pinterest mistakes beginners make — plus Pinterest shadowban: can Pinterest shadowban you, how to check, and how to recover reach with real data.",
    "We made most of these ourselves: twelve pins with one title, homepage links, content nobody saved. Here are the 12 mistakes, what each cost us, and the fix for each.",
    10,
    [
        ("Quick answer: the mistakes are boring, and that's good news", [
            ("p", "Beginner Pinterest mistakes are rarely dramatic. They are quiet, structural things: titles nobody searches for, links to the wrong page, identical pins competing with each other, content that earns opens but never saves. We know because our account made them — twelve pins with one duplicate title earned zero clicks for weeks; homepage links wasted early traffic; 36 pins produced 0 saves. Every mistake below is paired with the fix, and where we have data, the data is shown. Work through them in order; the first three cost beginners the most."),
        ]),
        ("Mistake 1: titles nobody searches for", [
            ("p", "A clever title with no searchable words is invisible. Pinterest matches pins to searches using the words in your title first. Fix: one search phrase per pin, placed first, found through [keyword research](/guides/pinterest-keyword-research/) — not invented at the keyboard."),
        ]),
        ("Mistake 2: duplicate titles on many pins", [
            ("img", "/assets/img/duplicate-titles.svg", "Diagram of our duplicate-title mistake: 12 pins sharing one identical title earned 105 impressions combined and 0 clicks in our 12 November 2026 audit.", "Our own mistake, from our 12 November 2026 audit: 12 pins, one title, 105 impressions, zero clicks. Pinterest had one phrase to match, twelve times."),
            ("p", "Our twelve identical 'How to Earn Money with Pinterest' titles competed for one search instead of covering twelve. They earned zero clicks in their first weeks (four eventually earned one outbound click each — time, not editing, did that). Fix: every pin gets its own distinct keyword-first title, even when several pins point to the same page."),
        ]),
        ("Mistake 3: linking pins to your homepage", [
            ("p", "A pin promises something specific; a homepage delivers everything in general. The mismatch kills outbound clicks — the rarest, most valuable step in the funnel. Our early homepage-linked pins earned impressions while outbound clicks sat at zero. Fix: link every pin to the exact page it promises, and make that page's title match the promise."),
        ]),
        ("Mistake 4: content nobody saves", [
            ("p", "Saves are Pinterest's 'worth keeping' signal, and our first 36 pins to this website earned 0. Announcements and opinions get opened; checklists, steps and references get saved. Fix: build save-worthy formats into your mix — numbered steps, comparisons, templates, 'start here' roadmaps — and watch the saves column monthly."),
        ]),
        ("Mistake 5: one repeated visual style", [
            ("p", "When every pin looks identical, the account reads as one repeated template and viewers stop seeing individual pins. We diagnosed our own flat early results partly this way and now rotate visual styles across pins. Fix: keep a recognisable family resemblance, but vary layout, colour emphasis and format (image, video, checklist) across the week."),
        ]),
        ("Mistake 6: judging results daily", [
            ("p", "Pins rank slowly. Daily analytics on a new account is mostly noise, and reacting to it — deleting pins, changing everything — destroys the evidence you need. Several of our pins earned their first click weeks after publishing, untouched. Fix: weekly schedule checks, monthly decisions. See [how to read analytics](/guides/pinterest-analytics-explained/)."),
        ]),
        ("Mistake 7: choosing a niche without checking demand", [
            ("p", "Our first niche (gym products) had almost no Pinterest search demand — [Pinterest Trends](/guides/pinterest-trends-niche-research/) showed it in minutes, after we'd already started. Fix: check demand in Trends and autocomplete before creating anything. Demand first, content second."),
        ]),
        ("Mistake 8: bursty pinning, then silence", [
            ("p", "Fifty pins in a weekend followed by three quiet weeks teaches Pinterest nothing consistent and exhausts you. Fix: a fixed rhythm you can hold for 90 days — ours is 3 fresh pins a day; yours can be 1. The [pin strategy guide](/guides/pinterest-pin-strategy/) covers batching."),
        ]),
        ("Mistake 9: ignoring board names", [
            ("p", "Boards named like personal folders ('My stuff', 'Ideas') carry no searchable words. Boards are ranking assets: name them for searches, write keyworded descriptions, and save each pin to its most relevant board first."),
        ]),
        ("Mistake 10: pinning affiliate links without checking program rules", [
            ("p", "Each affiliate program sets its own rules about Pinterest traffic and disclosure. Pinning first and checking later risks rejected commissions or a closed account. Fix: read the program's own terms before the first pin, and disclose on every pin. The [affiliate guide](/guides/pinterest-affiliate-marketing-guide/) has the checklist."),
        ]),
        ("Mistake 11: expecting income before traffic", [
            ("p", "Every earning route needs outbound clicks first. Our first month produced 9 — proof the chain works, not an income. Beginners who monetise before traffic exists optimise for an audience of zero. Fix: build impressions → clicks → visits first (the [growth roadmap](/guides/how-to-grow-on-pinterest/)), then add ONE earning route."),
        ]),
        ("Mistake 12: copying competitors' income claims", [
            ("p", "The Pinterest niche is full of earnings screenshots and 'I made $X' titles. Copying that style without the results is both dishonest and unnecessary — honest process content ranks too, and it survives scrutiny. Fix: publish what you can prove. Our [results page](/guides/our-pinterest-results/) shows the standard we hold ourselves to."),
        ]),
        ("The pattern underneath all twelve", [
            ("p", "Every mistake above is a mismatch: between title and search, pin and page, content and save-intent, niche and demand, effort and timeline. Pinterest rewards alignment — the right words, the right page, the right format, sustained. Fix alignment first; volume second."),
        ]),
        ("Pinterest shadowban: can Pinterest shadowban you?", [
            ("p", "Beginners often ask whether Pinterest has 'shadowbanned' them when impressions stay low. Honest answer: Pinterest does not publish a shadowban checker or confirm shadowbans as a named penalty, and there is no official tool that tells you your account is shadowbanned. What does exist is ordinary low distribution: a new account, weak keyword matching and unproven content all earn small numbers at first. Our own account is the example — 10,637 impressions across 30 October to 29 November 2026 with zero policy warnings and no evidence of any hidden penalty; the low numbers traced back to the twelve mistakes above, not to a ban."),
            ("p", "Self-check before assuming a shadowban: (1) search for your pin's exact title while logged out — if the pin appears, it is indexed and distributable; (2) read the trend, not the day — a slow start that grows is a cold start, while a sudden cliff after a policy email is different; (3) check your email and account notices for any actual policy message from Pinterest; (4) audit the funnel — impressions without clicks usually means image or title, not suppression. If all four checks are clean, the fix is the same boring work: keyword-first titles, exact-page links, save-worthy formats, steady rhythm. See [how to read analytics](/guides/pinterest-analytics-explained/) for the numbers to watch. A real suspension is a different thing entirely — you meet it at the login screen, with a notice or error, and your pins and boards are gone; if that is what you are looking at, the [suspension guide](/guides/pinterest-account-suspended/) covers diagnosis and the official appeal routes, while this page covers prevention."),
        ]),
        ("Watch: our video on this", [
            ("p", "We publish one short video per guide on our YouTube channel. This is the one for this guide."),
            ("video", "2O1NxuX4UD0", "Pinterest Shadowban? 60-Second Self-Check", "Our video on the shadowban question covered at the end of this guide: a 60-second self-check before you panic. Most 'shadowbans' are testing, keywords or time."),
        ]),
    ],
    faqs=[
        ("What is the biggest beginner mistake on Pinterest?", "Titles with no searchable words. Without keyword matching, nothing else gets a chance to work. Fix titles first, then links, then rhythm."),
        ("I made these mistakes already. Is my account damaged?", "Almost certainly not permanently. Our duplicate-title pins eventually earned clicks untouched. Fix future pins; leave the library intact and let time work."),
        ("Should I delete underperforming pins?", "Generally no. Pins get placed slowly, and deleting removes their chance. Exceptions: pins that violate policy or link to dead pages — fix or remove those."),
        ("How do I know which mistake is hurting me most?", "Read the funnel: low impressions → relevance/freshness; impressions without pin clicks → image/title; pin clicks without outbound → destination mismatch; clicks without saves → content format."),
        ("Can Pinterest shadowban you?", "Pinterest does not confirm shadowbans or offer a checker. Low impressions on a new account are almost always a cold start plus fixable mistakes — keywordless titles, wrong links, unsaveable content. Our account earned 10,637 impressions in its first month with no policy warnings at all."),
        ("How do I check if I'm shadowbanned on Pinterest?", "Search your pin's exact title while logged out (appearing means it is indexed), watch the monthly trend instead of daily noise, and check email/account notices for a real policy message. If those are clean, fix titles, links and rhythm — that is where reach is actually lost."),
    ],
    key_takeaways=[
        "Keywordless titles, duplicate titles and homepage links cost beginners the most — we have the data.",
        "0 saves across 36 pins: content must be worth keeping, not just worth opening.",
        "Check niche demand in Trends before creating anything.",
        "Judge monthly, not daily; pins earn clicks weeks later, untouched.",
        "Every mistake is a mismatch — fix alignment first, volume second.",
    ],
    sources=[
        ("Pinterest Help Center", "https://help.pinterest.com/"),
        ("Pinterest Business", "https://business.pinterest.com/"),
        ("Pinterest Trends", "https://trends.pinterest.com/"),
        ("Pinterest Community Guidelines", "https://policy.pinterest.com/en/community-guidelines-2025"),
        ("Pinterest Help Center — Prevent rate limit blocks", "https://help.pinterest.com/en/article/rate-limit-blocks"),
        ("Pinterest Help Center — Account deactivation", "https://help.pinterest.com/en/article/account-suspension"),
        ("Pinterest Help Center — Pin performance and distribution", "https://help.pinterest.com/en/business/article/pin-performance-and-distribution"),
    ],
))

GUIDES.append(G(
    "pinterest-business-account-setup",
    "pinterest-strategy",
    "Pinterest Business Account Setup: Claim Your Website + Rich Pins",
    "Pinterest Business Account Setup Guide",
    "Pinterest business account setup step by step: create or convert, claim your website, Rich Pins and Analytics — the exact setup we use ourselves.",
    "A free business account is the foundation of everything on Pinterest: Analytics, Rich Pins and a claimed website. Here is the exact setup we run on our own account.",
    9,
    [
        ("Quick answer: free, 15 minutes, non-negotiable", [
            ("img", "/assets/img/setup-steps.svg", "Flow diagram of business account setup: create the free business account, claim your website, complete the profile, create 3–5 search-named boards, publish the first fresh pin.", "The setup order that matters. Claiming your website early is what makes Analytics — and therefore every later decision — possible."),
            ("p", "A Pinterest business account is free and unlocks the tools growth depends on: Analytics (so you can measure anything), website claiming (so your pins carry your domain's authority and your content is attributed to you), and Rich Pins (extra information pulled automatically from your pages). We set ours up before publishing anything serious and claimed this website on 11 November 2026. Every guide on this site assumes this setup is done — if you skip it, you are pinning blind."),
            ("img", "/assets/img/pinterest-business.png", "Pinterest Business homepage, the starting point for creating a free business account.", "Pinterest Business (business.pinterest.com) — where business accounts, Analytics and claiming live."),
        ]),
        ("Step 1: create or convert to a business account", [
            ("ol", [
                "Go to [Pinterest Business](https://business.pinterest.com/) and choose to create a business account — or, if you already have a personal account with pins you want to keep, convert it instead (conversion keeps your pins, boards and followers).",
                "Use an email you control long-term; this account will hold your Analytics history and claimed domain.",
                "Choose your business type honestly (creator, blogger, shop, service). It affects which features Pinterest surfaces, not your ranking.",
                "Complete the profile: a clear name (your brand, searchable), a profile photo, and a bio that says who you help and with what — keyworded, like a pin title.",
            ]),
        ]),
        ("Step 2: claim your website", [
            ("p", "Claiming connects your domain to your account: pins from your site are attributed to you, your profile photo appears on them, and you unlock website analytics (which pins send you traffic). Pinterest's own instructions are the authority — follow [Claim your website](https://help.pinterest.com/en/business/article/claim-your-website) in the Help Center. The usual routes are adding a meta tag to your site's homepage, uploading an HTML file, or a DNS TXT record; on most site builders the meta tag is simplest. We claimed this site with the meta-tag route. After claiming, verify in Settings that the domain shows as claimed, then check Analytics → your claimed domain to confirm data is flowing. The full claim walkthrough — all four methods compared, the exact menu path, and what to do when Verify fails — is in [how to claim your website on Pinterest](/guides/claim-website-pinterest-rich-pins/)."),
        ]),
        ("Step 3: Rich Pins — mostly automatic now", [
            ("p", "Rich Pins pull extra information from your pages (article titles, product details, recipe data) using the structured data already on your site. Pinterest now applies Rich Pin treatment automatically when it detects valid metadata on your pages — there is no separate application to submit. What you control is the quality of your pages' metadata: clear titles, descriptions and structured data. If a pin from your site is not showing rich information, check the page's metadata first, not Pinterest's settings."),
        ]),
        ("Step 4: set up boards for searches", [
            ("p", "Create a small set of boards named for the searches you target — 'Pinterest SEO Tips', not 'My Favourites'. Write a keyworded description for each board. Save each new pin to its most relevant board first. Boards are ranking assets; treat their names with the same discipline as pin titles (see the [SEO guide](/guides/pinterest-seo-guide/))."),
        ]),
        ("Step 5: find Analytics and take your baseline", [
            ("p", "Analytics lives in the business hub (analytics.pinterest.com). On day one, record your baseline: impressions, pin clicks, outbound clicks, saves — even if they are all zero. That baseline is what makes future growth visible and honest. Our own baseline was 142 impressions and 0 outbound clicks; a month later it was 2,183 and 9. Without the baseline, that story is unprovable. The [analytics guide](/guides/pinterest-analytics-explained/) explains every metric; [Our Pinterest Results](/guides/our-pinterest-results/) shows the monthly record we keep."),
        ]),
        ("Step 6: connect your other profiles", [
            ("p", "Add your website link and social profiles to your Pinterest profile so visitors can find you elsewhere, and link back to Pinterest from your website's footer. These are small trust and discovery signals — and they make your brand recognisable across platforms, which matters when the same person meets you twice."),
        ]),
        ("Common setup mistakes", [
            ("ul", [
                "Staying on a personal account 'for now' — you lose Analytics history you can never recover.",
                "Skipping the website claim, then wondering why website analytics are empty.",
                "Cute board names with no searchable words.",
                "A bio that says nothing searchable. Treat it like a pin title: who, what, for whom.",
                "Publishing for weeks before taking a baseline — then having no honest before/after.",
                "Letting the account email go stale — enforcement notices and appeal links arrive by email, so keep it current and monitored; if your account is ever suspended, the [suspension guide](/guides/pinterest-account-suspended/) covers diagnosis and the official appeal routes.",
            ]),
        ]),
        ("Watch: our video on this", [
            ("p", "We publish one short video per guide on our YouTube channel. This is the one for this guide."),
            ("video", "CrX9UUzm4Z0", "Students: Skip This, Pin Blind", "Our video on this setup: skip the business account and you pin blind — no Analytics, no claimed site. The free setup above takes about 15 minutes."),
        ]),
    ],
    faqs=[
        ("Is a Pinterest business account free?", "Yes, completely. Analytics, claiming and Rich Pins are all free features of a business account."),
        ("Will converting my personal account lose my pins?", "No — conversion keeps your pins, boards and followers. It adds business features on top."),
        ("How do I claim my website if I use a site builder?", "Most builders support the meta-tag method: Pinterest gives you a tag, you paste it into your site's head/settings area, then verify in Pinterest Settings. Pinterest's Help Center has per-platform instructions."),
        ("Do I need to apply for Rich Pins?", "No — Pinterest now applies Rich Pin treatment automatically when it detects valid structured data on your pages. Keep your pages' metadata clean and check a pin from your site to confirm."),
        ("Can I claim more than one website?", "Pinterest allows claiming websites you own; check the current limits in Settings → Claimed accounts, as features change."),
    ],
    key_takeaways=[
        "Business account first — free, and everything measurable depends on it.",
        "Claim your website (we did, 11 Nov 2026) so pins are attributed and website analytics flow.",
        "Rich Pins are automatic from your pages' metadata — keep metadata clean.",
        "Boards named for searches; bio written like a pin title.",
        "Record your day-one baseline. Future growth is only provable against it.",
    ],
    sources=[
        ("Pinterest Business", "https://business.pinterest.com/"),
        ("Pinterest Help Center — Claim your website", "https://help.pinterest.com/en/business/article/claim-your-website"),
        ("Pinterest Help Center — Analytics", "https://help.pinterest.com/en/business/article/pinterest-analytics"),
        ("Pinterest Help Center — Create rich Pins", "https://help.pinterest.com/en/business/article/rich-pins"),
        ("Pinterest Help Center — Create a Pin from an image or video", "https://help.pinterest.com/en/article/create-a-pin-from-an-image-or-video"),
    ],
))


GUIDES.append(G(
    "start-a-blog-pinterest-traffic",
    "pinterest-strategy",
    "How to Get Traffic From Pinterest to Your Website",
    "How to Get Traffic From Pinterest to Your Site",
    "How to get traffic from Pinterest to your website: the 4-step chain from discovery to visit, exact-page linking, and our real conversion rates at every step.",
    "Pinterest traffic is a chain of four steps, and most beginners lose people at the last one. Here is the chain, our real rates at each step, and how to strengthen the weakest link.",
    9,
    [
        ("Quick answer: traffic is a chain, fix the weakest link", [
            ("img", "/assets/img/traffic-chain.svg", "Flow diagram of the Pinterest traffic chain: discovery (impressions), pin click, outbound click, website visit — each step loses most people.", "The four-step traffic chain. Beginners usually lose people at the outbound click — the step where the pin's promise meets the page."),
            ("p", "Pinterest traffic happens in four steps: discovery (your pin is shown), open (someone clicks the pin), outbound (someone clicks through to your site), visit (they land and stay). Each step keeps only a fraction of the people from the step before. On our pins to this website (30 days, 25 November 2026) the chain ran 2,183 impressions → 74 pin clicks → 9 outbound clicks. Your job is not to 'get more traffic' in general — it is to find which step loses the most people and fix that one. This guide walks the chain."),
        ]),
        ("Step 1: discovery — be shown", [
            ("p", "Discovery is impressions, and impressions come from relevance: keyword-first titles, descriptions and board names matched to real searches, on fresh pins published consistently. If discovery is your weak step (impressions near zero), nothing downstream matters yet — start with [impressions](/guides/pinterest-impressions/) and the [SEO guide](/guides/pinterest-seo-guide/). A new website does not need Google rankings for this step; Pinterest search is its own discovery system."),
        ]),
        ("Step 2: the open — earn the pin click", [
            ("p", "Of our 2,183 impressions, 74 became pin clicks (3.39%). The open is earned by the pin's face: a vertical 2:3 image, readable text, and a title that promises something specific. If impressions are healthy but pin clicks are not, your pins are being shown to the right people with the wrong packaging — or shown to the wrong people entirely (a keyword mismatch). Compare your pin-click rate month to month; it is the cleanest packaging metric you have."),
        ]),
        ("Step 3: the outbound click — keep the promise", [
            ("p", "Only 9 of our 74 pin clicks became website visits (0.41% of impressions). The outbound click is where beginners lose the most, usually for one of three reasons: the pin links to a homepage instead of the promised page; the pin answers the whole question so nobody needs the click; or the landing page's title doesn't match the pin's promise, so the visitor bounces mentally before clicking. Fixes: link to the exact page, let the pin tease the full answer rather than containing it, and align page titles with pin titles. Our early homepage links were a textbook case of the first failure."),
        ]),
        ("Step 4: the visit — make it count", [
            ("p", "A visit that bounces in five seconds was still counted as traffic, but it built nothing. The landing page should deliver the promised thing immediately — the answer, the steps, the product — and offer a natural next step: a related guide, a checklist, a category page. On this site, every guide ends with related guides and a path back to [Start Here](/start-here/) for exactly this reason. Measure visits with your website analytics once installed; until then, Pinterest's outbound clicks are your traffic truth."),
        ]),
        ("Why Pinterest suits new websites", [
            ("p", "Google takes months to trust a new site; Pinterest search does not care how new your website is — it cares whether your pin matches a search. That makes Pinterest one of the few channels where a brand-new site can earn its first visitors in weeks. Our first outbound clicks arrived within the first month of steady pinning, while Google had indexed only our homepage in the same period. The two channels also feed each other: Google crawled this site's [SEO guide](/guides/pinterest-seo-guide/) on 27 November 2026 after following a link from one of our YouTube Shorts — off-site links create discovery paths everywhere."),
        ]),
        ("The traffic checklist", [
            ("table", ["Step", "Metric", "Our rate (25 Nov 2026)", "Fix if weak"],
                [
                    ["Discovery", "Impressions", "2,183 (30 days)", "Keywords, fresh pins, niche demand"],
                    ["Open", "Pin-click rate", "3.39%", "Image, title, promise clarity"],
                    ["Outbound", "Outbound rate", "0.41%", "Exact-page links, promise/landing match"],
                    ["Visit", "Time on page / next click", "Not yet measured", "Deliver fast, offer a next step"],
                ]),
        ]),
        ("What traffic makes possible", [
            ("p", "Traffic is the prerequisite for every earning route — affiliate commissions, ads on your own pages, product sales, client enquiries. None of them works at zero visits, and all of them become possible once the chain above runs steadily. The honest overview of those routes, with no income claims, is [how to make money on Pinterest](/guides/how-to-make-money-on-pinterest/). Build the chain first."),
        ]),
        ("Watch: our video on this", [
            ("p", "We publish one short video per guide on our YouTube channel. This is the one for this guide."),
            ("video", "6xKa99ZjTEI", "Your Blog Is the Asset", "Our video on the traffic chain: pins are rented attention, your blog is the asset you own. The four steps above are the written version."),
        ]),
    ],
    faqs=[
        ("How long before Pinterest sends real traffic?", "Our first outbound clicks arrived within the first month of daily fresh pins; meaningful volume takes a season. Judge the chain monthly, step by step."),
        ("Why do my pins get clicks but no website visits?", "Usually the destination: homepage links, or a landing page that doesn't match the pin's promise. Link to the exact page and align titles."),
        ("Does my website need to rank on Google first?", "No. Pinterest search is independent of Google rankings. Our site earned Pinterest visits while Google had indexed only 2 of its 28 pages."),
        ("How many pins does one page need?", "Several fresh designs over time, each with its own keyword angle — not dozens at once. Spread them across weeks so each gets its own test audience."),
    ],
    key_takeaways=[
        "Traffic = discovery → open → outbound → visit. Fix the weakest step, not 'traffic' in general.",
        "Our chain (25 Nov 2026): 2,183 → 74 → 9. Outbound rate 0.41%.",
        "Exact-page links and promise/landing alignment fix the most common leak.",
        "Pinterest works for new websites before Google does — search, not domain age, decides.",
        "Traffic first, earning routes second. Always in that order.",
    ],
    sources=[
        ("Pinterest Help Center — Analytics", "https://help.pinterest.com/en/business/article/pinterest-analytics"),
        ("Pinterest Business", "https://business.pinterest.com/"),
        ("Pinterest Trends", "https://trends.pinterest.com/"),
        ("Google Search Central — How Google Search Works", "https://developers.google.com/search/docs/fundamentals/how-search-works"),
        ("Google Search Central — SEO Starter Guide", "https://developers.google.com/search/docs/fundamentals/seo-starter-guide"),
    ],
))

GUIDES.append(G(
    "how-to-make-money-on-pinterest",
    "pinterest-earning",
    "How to Make Money on Pinterest: What Actually Pays (Honest Guide)",
    "How to Make Money on Pinterest (Honest Guide)",
    "How to make money on Pinterest, honestly: Pinterest pays $0 per view — here are the routes that can pay after traffic exists, and what each one really requires.",
    "Pinterest does not pay you for views. Money comes from sending planners to pages that earn. Here is every legitimate route, what each requires, and why traffic comes first — no income claims.",
    10,
    [
        ("First, the honest truth: Pinterest pays $0 per view", [
            ("img", "/assets/img/earning-routes.svg", "Diagram of five honest earning routes on Pinterest: affiliate marketing, your site with ads, digital products, services, and traffic to other platforms — all need traffic first because Pinterest pays $0 per view.", "The five routes this guide covers. Every one of them starts with outbound clicks — there is no route that pays for views."),
            ("p", "Quick answer: Pinterest does not pay ordinary accounts for views, pins or followers. The Creator Rewards program that once paid for Idea Pins ended on 30 November 2022, and no general per-view payment replaced it. Anyone promising guaranteed Pinterest income is not being honest with you. What Pinterest actually offers is attention with intent: people planning purchases, projects and purchases-to-be. Money follows when that intent reaches a page that earns — an affiliate product, a blog with ads, your own product, or a service. Every route below needs traffic first, which is why this site teaches [growth](/guides/how-to-grow-on-pinterest/) before earning. Our own account is still at the traffic stage — 9 outbound clicks in its first month — and we publish that openly on [Our Pinterest Results](/guides/our-pinterest-results/)."),
        ]),
        ("Route 1: affiliate marketing", [
            ("p", "Recommend products with affiliate links; earn a commission when someone buys through your link. Pinterest allows affiliate links, but each program sets its own rules — Amazon Associates, AliExpress Portals and networks like Awin all differ on Pinterest traffic, disclosure and cookie windows. Start with the [affiliate marketing guide](/guides/pinterest-affiliate-marketing-guide/), then the program-specific guides for [Amazon](/guides/amazon-associates-pinterest/) and [AliExpress](/guides/aliexpress-affiliate-pinterest/). Requirements: a niche with buyer intent, program approval, disclosure on every pin, and enough outbound clicks for commissions to exist at all."),
        ]),
        ("Route 2: a blog or website with ads", [
            ("p", "Send Pinterest traffic to your own articles and monetise the visits with display ads (Google AdSense is the common starting point) and/or affiliate links inside the articles. Requirements: a website with genuinely useful, original content — AdSense reviews for value, and we know because our own application was rejected for 'Low-value content' on 30 November 2026; the [AdSense guide](/guides/google-adsense-pinterest-blog/) documents the real process. The [traffic guide](/guides/start-a-blog-pinterest-traffic/) covers the Pinterest side of this route."),
        ]),
        ("Route 3: your own digital products", [
            ("p", "Create a product once — a planner, template, workbook, printable or course — and sell it repeatedly, using pins as the shop window. Requirements: a product people search for, a storefront (your site, Etsy, Gumroad or similar), and pins matched to buyer searches. We built a digital product ourselves (a 16-sheet Excel workbook) and document the process honestly in [selling digital products](/guides/sell-digital-products-pinterest/) — including that ours is built but not yet launched, so there are no sales figures to show."),
        ]),
        ("Route 4: services (Pinterest management and related skills)", [
            ("p", "Businesses pay for done-for-you Pinterest: keyword research, pin design, scheduling, reporting. Requirements: demonstrable skill — which is why growing your own account first is the portfolio — and the ability to find clients. This route needs the least traffic of all (one client can be worth more than a thousand clicks), but it sells your time, not passive income. Be honest with yourself about which of those you want."),
        ]),
        ("Route 5: traffic to other platforms (YouTube, shops)", [
            ("p", "Pins can send viewers to YouTube videos or buyers to a shop. We cross-post our video pins as YouTube Shorts and pin our content back — our [YouTube creators guide](/guides/pinterest-for-youtube-creators/) shares the real numbers, including the day Google followed a Short's link and indexed this site's SEO guide. Requirements: content on the destination platform worth the click, and pins matched to searches, not just announcements."),
        ]),
        ("How to choose your route", [
            ("table", ["If you have…", "Start with", "First requirement"],
                [
                    ["Nothing yet", "Affiliate marketing or a blog", "Traffic — build the [growth chain](/guides/start-a-blog-pinterest-traffic/) first"],
                    ["A blog or website", "Ads + affiliate links in articles", "Original, valuable content (AdSense reviews for it)"],
                    ["A skill (design, writing, organising)", "Services", "Your own account as the portfolio"],
                    ["A product or craft", "Your own products", "Buyer-intent keywords and a storefront"],
                    ["A YouTube channel", "Cross-traffic", "Searchable videos worth pinning"],
                ]),
            ("p", "Pick ONE route, give it a consistent 90 days, and judge it on outbound clicks and your program dashboard — not on day-one income. Add a second route only when the first runs steadily. And if you have no blog and don't want one, the [no-blog routes guide](/guides/make-money-on-pinterest-without-a-blog/) covers the destinations that work without a website — including the Amazon exception that catches beginners out."),
        ]),
        ("Starting as a student: free, phone-only, one hour a day", [
            ("p", "Most of our video audience is students, so here is the student version of this guide, plainly. You can start on Pinterest with no money and no laptop: the business account is free, the Pinterest app on a phone is enough to create and publish pins, and every tool this site recommends for beginners is free. What you cannot skip is time. Budget about an hour a day — finding one search phrase, making one fresh pin, checking nothing obsessively — and judge yourself monthly, not daily."),
            ("p", "The honest order for a student is the same as for everyone: traffic first, earning routes second. In your first month the only goal is impressions — proof Pinterest is showing your pins. Our own account recorded 142 impressions in its first measured period and 2,183 a month later; outbound clicks (actual website visits) arrived after that, and they were still in single digits. Anyone who shows you a student 'Pinterest income' screenshot without that slow first stretch is selling you the screenshot, not the method."),
            ("p", "Which routes fit a student schedule? Affiliate pins for products you genuinely know (with disclosure on every pin, and program rules checked first — see the [affiliate guide](/guides/pinterest-affiliate-marketing-guide/)), or building toward your own small site or digital product over a semester. What does not fit: buying courses, buying followers, or copying income claims into your pins. If a route needs money upfront, it is not a student route — it is a sales funnel aimed at you."),
            ("callout", "The one-hour student routine", "10 minutes: one search phrase from Pinterest autocomplete. 40 minutes: one fresh pin — keyword-first title, honest image, link to the exact page. 10 minutes: save a few relevant pins from others in your niche and reply to any comments. Once a month: read Analytics and keep what earned impressions."),
        ]),
        ("What we will not tell you", [
            ("ul", [
                "No income figures. We have none to publish, and invented ones would be exactly the hype this site exists to avoid.",
                "No 'secret' methods. The routes above are the legitimate ones; everything else is a variation or a scam.",
                "No timelines to income. Traffic takes months; income, if it comes, follows traffic at a rate nobody can promise you.",
            ]),
        ]),
        ("Watch: our video on this", [
            ("p", "We publish one short video per guide on our YouTube channel. This is the one for this guide."),
            ("video", "zTFOiBCnlZg", "Students: Pinterest Pays $0 Per View", "Our video version of this guide's opening truth: Pinterest pays $0 per view, so traffic comes first. Made for the student audience that watches most of our videos."),
        ]),
    ],
    faqs=[
        ("Can students make money on Pinterest?", "Students can start for free — a business account and a phone are enough — but Pinterest pays nothing per view, so money only becomes possible after real traffic exists, through affiliate links, your own site, products or services. Expect the first month to produce impressions, not income: our account went from 142 to 2,183 impressions in its first month, with website visits still in single digits. Treat any 'student Pinterest income' claim without that slow start as marketing, not evidence."),
        ("Does Pinterest pay you for views or pins?", "No. There is no general per-view payment for ordinary accounts; Creator Rewards ended in November 2022. You earn by sending Pinterest users to pages that earn."),
        ("How much money can you make on Pinterest?", "Nobody honest can give you a figure. It depends on niche, traffic, route and consistency. This site publishes our real traffic numbers instead of income claims."),
        ("What is the fastest way to earn on Pinterest?", "Services need the least traffic (one client), affiliate marketing needs the least setup (no product). Both still need proof of skill or traffic first. There is no fast route that skips the growth stage."),
        ("Do I need followers to earn?", "No. Pinterest is search-driven; our account reached 10k monthly views with 1 follower. Outbound clicks, not followers, are the earning prerequisite."),
        ("Is affiliate marketing allowed on Pinterest?", "Yes, with disclosure, and each program's own terms govern. Check the program's rules before pinning — see the [affiliate guide](/guides/pinterest-affiliate-marketing-guide/)."),
    ],
    key_takeaways=[
        "Pinterest pays $0 per view. Money = planners sent to pages that earn.",
        "Five legitimate routes: affiliate, ads on your site, your products, services, cross-platform traffic.",
        "Every route needs traffic first. Growth is not optional homework; it is the prerequisite.",
        "Pick one route, 90 days, judge on outbound clicks — never on promised income.",
        "Our own account is at the traffic stage, published openly. No figures invented, ever.",
    ],
    sources=[
        ("Pinterest Business", "https://business.pinterest.com/"),
        ("Pinterest Help Center", "https://help.pinterest.com/"),
        ("FTC Endorsement Guides", "https://www.ftc.gov/influencers"),
        ("Pinterest Community Guidelines", "https://policy.pinterest.com/en/community-guidelines-2025"),
        ("Pinterest Commercial and Branded Content Guidelines", "https://policy.pinterest.com/en/commercial-and-branded-content-guidelines"),
        ("Amazon Associates Operating Agreement", "https://affiliate-program.amazon.com/help/operating/agreement/"),
    ],
))

GUIDES.append(G(
    "pinterest-algorithm",
    "pinterest-growth",
    "How the Pinterest Algorithm Works: The 4 Signals Pinterest Names",
    "How the Pinterest Algorithm Works (4 Signals)",
    "How the Pinterest algorithm works: the 4 signals Pinterest itself names — engagement, relevance, uniqueness and quality — mapped to our real account data.",
    "Pinterest names four ranking factors: engagement, relevance, uniqueness and quality. Here is what each means in practice, and how our own account's data exposes the weak one.",
    8,
    [
        ("Quick answer: four named signals", [
            ("img", "/assets/img/algorithm-factors.svg", "Diagram of the four ranking factors Pinterest names: relevance, engagement, uniqueness and quality.", "Pinterest names four ranking factors. Relevance is the one a beginner fully controls on day one — start there."),
            ("p", "Pinterest describes its ranking in terms of four broad factors: engagement (how people interact with a pin), relevance (how well the pin matches a search), uniqueness (how fresh and distinct the pin is), and quality (how trustworthy and well-made the pin and its source are). There is no single 'algorithm hack' — there is a matching system that rewards pins which are clearly about something searchable, genuinely new, and proven to interest the people shown them. Our account's data maps cleanly onto the four: relevance and uniqueness we fixed first (keyword titles, fresh pins daily) and impressions followed; engagement — specifically saves — is still our weak signal, at 0–1 saves."),
        ]),
        ("Signal 1: relevance — can Pinterest tell what it's about?", [
            ("p", "Relevance is keyword matching: the words in your pin title, description, board name, image text and the page you link to, compared against what the searcher typed. It is the signal a beginner controls most completely, and the one our early pins failed — generic titles matched nothing in particular. The fix is the whole [SEO system](/guides/pinterest-seo-guide/): one search phrase per pin, first in the title, supported in the description, on a board named for the search."),
        ]),
        ("Signal 2: uniqueness — is this pin fresh?", [
            ("p", "Pinterest favours fresh pins: content it has not seen before. A new image, or the same destination with a genuinely new design and title, counts as fresh; re-pinning identical content does not. Uniqueness is why a steady rhythm of new pins outperforms a static library — each fresh pin is a new ranking candidate. It is also why our twelve duplicate-title pins underperformed: identical titles signalled sameness where the system rewards distinctness. See [pin strategy](/guides/pinterest-pin-strategy/)."),
        ]),
        ("Signal 3: engagement — do people interact?", [
            ("p", "When a test audience clicks, saves or watches a pin, distribution widens; when they scroll past, it stalls. Saves are the strongest 'worth keeping' signal, clicks show interest, and outbound clicks show the pin delivered someone to a destination. Our funnel — 3.39% pin-click rate, 0.41% outbound rate, near-zero saves — tells a precise story: our pins earn opens, some earn visits, almost none earn keeps. That pattern points at content format (announcements vs reference material), not at a penalty. If your engagement is weak, diagnose by step with the [analytics guide](/guides/pinterest-analytics-explained/)."),
        ]),
        ("Signal 4: quality — is this pin and source trustworthy?", [
            ("p", "Quality covers the pin itself (clear image, readable text, honest promise) and the source behind it (a claimed website, a complete profile, pages that deliver what pins promise). Claiming your website, keeping metadata clean, and linking to exact pages all feed this signal. So does consistency: an account that publishes steadily looks like a real publisher. Our [business account setup guide](/guides/pinterest-business-account-setup/) covers the trust basics."),
        ]),
        ("How the signals combine: the test-audience model", [
            ("p", "In practice, a new pin is shown to a small audience first. Relevance decides who that audience is; engagement decides whether distribution widens; uniqueness decides how much the system favours the pin over older copies; quality breaks ties. This explains the beginner experience exactly: pins sit near zero while being tested, then move — sometimes weeks later, untouched, as ours did. It also explains why no single trick works: you need to be matchable, fresh, interesting and trustworthy at the same time."),
        ]),
        ("What to do with this", [
            ("ol", [
                "Relevance first: keyword-first titles from real searches ([keyword research](/guides/pinterest-keyword-research/)).",
                "Uniqueness always: fresh design + distinct title per pin, on a fixed rhythm.",
                "Engagement by format: hooks in 3 seconds for video; save-worthy structure (steps, checklists) for images.",
                "Quality basics: claimed website, exact-page links, honest promises, complete profile.",
                "Measure monthly by funnel step; strengthen the weakest signal, one at a time.",
            ]),
        ]),
    ],
    faqs=[
        ("Is there a Pinterest shadowban?", "Pinterest does not publish a 'shadowban' concept. Low distribution on a new account is almost always the test-audience model plus weak relevance — both fixable. Check keywords and freshness before assuming suppression."),
        ("Does posting time affect the algorithm?", "Far less than relevance and freshness. Fixed times help your data comparability; they are not a ranking lever by themselves."),
        ("Do followers affect ranking?", "Only indirectly. Search matching does the heavy lifting — our account reached 10k monthly views with 1 follower."),
        ("How long does a pin take to rank?", "Weeks is normal. Several of our pins earned first clicks weeks after publishing with no edits. Judge pins at 30+ days."),
    ],
    key_takeaways=[
        "Four named signals: engagement, relevance, uniqueness, quality.",
        "Relevance (keywords) and uniqueness (fresh pins) are the beginner's controllable levers.",
        "Our weak signal is saves (0–1) — a content-format problem, not a penalty.",
        "New pins are tested on small audiences first; slow starts are the system working, not failing.",
        "Strengthen the weakest signal monthly; change one variable at a time.",
    ],
    sources=[
        ("Pinterest Business", "https://business.pinterest.com/"),
        ("Pinterest Help Center", "https://help.pinterest.com/"),
        ("Pinterest Trends", "https://trends.pinterest.com/"),
        ("Pinterest Help Center — Pin performance and distribution", "https://help.pinterest.com/en/business/article/pin-performance-and-distribution"),
    ],
))

GUIDES.append(G(
    "why-pins-get-no-views",
    "pinterest-growth",
    "Why Your Pins Get No Views: 9 Causes Checked on a Real Account",
    "Why Your Pins Get No Views: 9 Causes",
    "Why your Pinterest pins get no views: 9 causes checked on our real account — testing, keywords, duplicates, seasonality and more, each with its fix.",
    "Pins stuck at zero views? We checked the nine usual causes against our own account's data — including the pins of ours that sat at 5 impressions. Here is the diagnosis order.",
    8,
    [
        ("Quick answer: usually testing, keywords, or time", [
            ("p", "A pin with no views is usually one of three things: Pinterest is still testing it on a small audience, its title contains no words anyone searches for, or it simply hasn't been placed yet — pins routinely take weeks. Our account has pins that sat at 5 impressions in their first week and pins that earned their first click weeks later untouched. Work through the nine causes below in order; the first three explain most zero-view pins."),
        ]),
        ("Cause 1: the pin is new and being tested", [
            ("p", "Every pin starts with a small test audience. Zero or single-digit impressions in week one is the normal starting state, not a failure. On our account, a pin with 5 impressions in its first days later became a normal performer. Fix: none needed — publish the next fresh pin and judge at 30 days."),
        ]),
        ("Cause 2: no searchable words in the title", [
            ("p", "If your title doesn't contain a phrase people type, Pinterest cannot match your pin to any search. This was our most expensive early mistake. Fix: one search phrase per pin, first in the title, found via [keyword research](/guides/pinterest-keyword-research/) — autocomplete and Trends, not imagination."),
        ]),
        ("Cause 3: the account itself is new", [
            ("p", "A new account has no track record, so test audiences are smaller and placement is slower. Our account needed most of its first month for impressions to move from 142 to 2,183 (pins to this website). Fix: steady fresh pins daily; the evidence base is what you're building."),
        ]),
        ("Cause 4: duplicate or near-duplicate pins", [
            ("p", "Twelve of our pins shared one identical title and earned zero clicks for weeks — identical pins compete for one match instead of covering distinct searches, and sameness reads as low uniqueness. Fix: distinct design + distinct keyword title for every pin, even to the same page."),
        ]),
        ("Cause 5: wrong board (or a board named for nothing)", [
            ("p", "A pin saved first to an irrelevant or vaguely-named board sends a confused topical signal. Fix: boards named for searches, each pin to its single most relevant board first. Board names carry keywords just like titles."),
        ]),
        ("Cause 6: seasonal topic, wrong month", [
            ("p", "A holiday pin published in January waits eleven months for its searches. [Pinterest Trends](/guides/pinterest-trends-niche-research/) shows each topic's seasonal shape — publish 6–10 weeks ahead of the peak. If your pin's season hasn't arrived, low views are timing, not quality."),
        ]),
        ("Cause 7: the niche has no Pinterest demand", [
            ("p", "Some topics simply aren't searched on Pinterest. Our first niche, gym products, showed near-zero interest in Trends. No title fix rescues a demand problem. Fix: validate demand in Trends before creating; if the line is flat near zero, change niche or sub-topic."),
        ]),
        ("Cause 8: weak first impression (image/title mismatch)", [
            ("p", "If the test audience scrolls past — image unclear at thumbnail size, title promising something the image doesn't show — distribution stops. For video pins, the equivalent is a slow hook: half our viewers left inside 10 seconds. Fix: vertical 2:3, readable text, title and image saying the same thing; video hooks inside 3 seconds."),
        ]),
        ("Cause 9: link or destination problems", [
            ("p", "Pins linking to broken pages, redirects or irrelevant destinations earn distrust. A subtler version: the pin links to your homepage while promising a specific guide — clicks die at the mismatch. Fix: exact-page links, checked in batch before scheduling."),
        ]),
        ("The diagnosis order", [
            ("img", "/assets/img/diagnosis-order.svg", "Checklist diagram for pins stuck at zero views: account age, keywords, freshness, demand, the promise, and policy notices — checked in that order.", "Work through the causes in this order. Most zero-view pins are explained by the first three — not by a penalty."),
            ("ol", [
                "How old is the pin? Under 2–3 weeks: probably testing. Wait.",
                "Does the title start with a real search phrase? If not, that's the fix — for future pins.",
                "Is the topic searched on Pinterest at all (Trends)? If flat, it's a niche problem.",
                "Is it seasonal? Check the shape; publish ahead of peaks.",
                "Is it a near-duplicate of your other pins? Make the next one distinct.",
                "Board relevant and keyworded? Destination exact and live?",
                "Still zero at 30+ days with all of the above right? Retire the angle, keep the pin, move on — some pins simply don't get placed.",
            ]),
        ]),
        ("Watch: our video on this", [
            ("p", "We publish one short video per guide on our YouTube channel. This is the one for this guide."),
            ("video", "a7AQZ9B6z1U", "Your Pin Has 5 Views? Don't Delete It", "Our video on zero-view pins: several of ours sat at 5 impressions, then earned their first clicks weeks later, untouched. The diagnosis order above is the written version."),
        ]),
    ],
    faqs=[
        ("How long should I wait before worrying about a pin with no views?", "At least 2–3 weeks, and judge at 30 days. Our pins earned first clicks weeks after publishing with no edits."),
        ("Should I delete zero-view pins?", "Generally no — deletion removes their chance of late placement. Fix future pins instead. Remove only pins that break policy or link to dead pages."),
        ("Can one bad pin hurt my whole account?", "A single weak pin doesn't poison an account; patterns do (spammy duplicates, misleading links). Keep the pattern clean and individual zeros are just data."),
        ("My older pins get views but new ones don't. Why?", "Older pins have had time to be placed; new ones are in testing. That's the normal sequence, not a decline — compare pins at the same age."),
    ],
    key_takeaways=[
        "Zero views in week one is usually testing, not failure. Judge at 30 days.",
        "Keywordless titles are the most common fixable cause.",
        "Duplicates compete with themselves — distinct title and design per pin.",
        "Check demand (Trends) and seasonality before blaming the pin.",
        "Work the diagnosis in order; retire angles, not pins.",
    ],
    sources=[
        ("Pinterest Help Center", "https://help.pinterest.com/"),
        ("Pinterest Trends", "https://trends.pinterest.com/"),
        ("Pinterest Business", "https://business.pinterest.com/"),
        ("Pinterest Help Center — Pin performance and distribution", "https://help.pinterest.com/en/business/article/pin-performance-and-distribution"),
        ("Pinterest Help Center — Prevent rate limit blocks", "https://help.pinterest.com/en/article/rate-limit-blocks"),
        ("Pinterest Help Center — Account deactivation", "https://help.pinterest.com/en/article/account-suspension"),
    ],
))

GUIDES.append(G(
    "best-niches-for-pinterest",
    "pinterest-strategy",
    "Best Niches for Pinterest in 2026: What the Data Actually Shows",
    "Best Niches for Pinterest in 2026",
    "Best niches for Pinterest in 2026, checked against Pinterest Trends demand: home, food, beauty, crafts, gadgets and more — plus how to validate your own niche.",
    "The best Pinterest niche is one with proven search demand that you can sustain. Here is what Trends data supports, what we chose and why, and how to validate yours before you start.",
    8,
    [
        ("Quick answer: demand first, then fit", [
            ("p", "The best niches for Pinterest are the ones Pinterest users already search for in volume: home and decor, food and recipes, fashion, beauty, DIY and crafts, travel planning, parenting, and practical product categories like kitchen tools and gadgets. But a list is not a decision. The right niche for you is the overlap of three things: proven demand in [Pinterest Trends](/guides/pinterest-trends-niche-research/), a specific angle you can publish on for 90 days, and a destination (blog, shop, affiliate route) that fits. We chose gadgets and home products because Trends showed clear demand where our first idea (gym products) showed almost none."),
        ]),
        ("What the demand data supports", [
            ("table", ["Niche area", "Why it works on Pinterest", "Watch out for"],
                [
                    ["Home, decor & organisation", "People plan rooms and projects visually; strong save behaviour", "Crowded — needs a specific angle (small spaces, budget, renters)"],
                    ["Food & recipes", "Meal planning is a core Pinterest behaviour; highly seasonal peaks", "Competition is intense; specific cuisines/diets differentiate"],
                    ["Fashion & beauty", "Visual, trend-driven, strong product intent", "Trends move fast; evergreen basics outlast fads"],
                    ["DIY, crafts & printables", "Save-worthy by nature; patterns and templates get kept", "Production time per pin is higher"],
                    ["Travel planning", "Trips are planned weeks ahead — perfect pin lifespan", "Seasonal; publish well ahead of travel seasons"],
                    ["Parenting & kids' activities", "Searched by need, saved for later", "Trust and accuracy matter more than volume"],
                    ["Kitchen tools & gadgets", "Problem-solving products people research before buying", "Product quality varies; honest demos win"],
                    ["Personal finance & planners", "Trackers and planners are heavily searched and saved", "Accuracy and compliance — no financial advice claims"],
                ]),
            ("p", "Treat this table as a starting shortlist, not a ranking. Validate any candidate in Trends with your audience's region selected, and check autocomplete depth: a niche with many specific search phrases gives you months of pin titles; a niche with three phrases does not."),
        ]),
        ("Our choice, and the evidence behind it", [
            ("p", "We started with gym products because the category sounded commercial. Pinterest Trends showed negligible search interest for it on this platform. Gadgets and home finds showed the opposite: steady demand for practical, visual, problem-solving products. We moved. The account's product pins (garment steamers, vegetable slicers, spin scrubbers, door locks) now earn the majority of our whole-account pin clicks — the top pin-click earners in our latest 30 days are gadget pins. That is one account's evidence, labelled as such; the method (check Trends, then commit) is the transferable part."),
        ]),
        ("How to validate your niche in one sitting", [
            ("img", "/assets/img/niche-filters.svg", "Diagram of our five niche filters: real searches, buyable products, 90 days of pins, beatable competition, and honest rules.", "Our five filters. A niche that fails any one of them is a hobby, not a business — know which one you're building."),
            ("ol", [
                "List 3 candidate niches you could publish on for 90 days without hating it.",
                "Search each in [Pinterest Trends](https://trends.pinterest.com/) (audience region selected). Drop any with a flat near-zero line.",
                "Type each into Pinterest search. Count distinct autocomplete phrases — you want dozens, not three.",
                "Read the top pins for your best phrase. Is there a specific angle (audience, budget, format) the top pins don't own?",
                "Decide the destination: blog, shop, affiliate route or services. A niche without a destination is a hobby — fine, but know it.",
                "Commit for 90 days. Niche-hopping monthly resets the evidence Pinterest builds about your account.",
            ]),
        ]),
        ("Niches to be careful with", [
            ("ul", [
                "News and fast-moving trends: pins rank too slowly to catch them.",
                "Highly technical or B2B topics: the Pinterest audience for these searches is small.",
                "Anything requiring claims you can't support (health cures, income promises): policy risk and trust risk, and this site's whole stance is the opposite.",
                "A niche chosen only because someone else's screenshot looked profitable. Their data is not your demand check.",
            ]),
        ]),
        ("Best niches for affiliate marketing: judged with five filters", [
            ("p", "If your earning route is affiliate marketing, niche choice has an extra test: the niche must contain products people actually buy online, from programs whose rules you can follow. The table below is our qualitative judgement — built from the demand checks in this guide and the program rules in the [affiliate guide](/guides/pinterest-affiliate-marketing-guide/) — not copied earnings figures. We don't publish income ranges for niches we haven't earned in."),
            ("table", ["Niche family", "Affiliate fit", "Why — and what to check first"],
                [
                    ["Home organisation & small-space living", "Strong", "Product-rich (storage, furniture, tools) and heavily searched; check product prices support the effort"],
                    ["Kitchen gadgets & cooking tools", "Strong", "Visual, demonstrable products; our own gadget board runs on this logic"],
                    ["Home decor & DIY", "Strong", "Endless product angles; competition is high, so specificity matters"],
                    ["Beauty & skincare routines", "Medium–strong", "Products everywhere, but claims are regulated — no before/after promises"],
                    ["Fitness at home", "Medium", "Equipment exists, but much content is free routines; health claims need care"],
                    ["Digital tools & apps for creators", "Medium", "Programs exist, but buyers compare hard; tutorials must be genuinely useful"],
                    ["Quotes, memes, pure inspiration", "Weak", "High saves, almost nothing to buy — traffic without a route to earn"],
                ]),
            ("p", "However you shortlist, run every candidate through the same five filters before you commit 90 days to it: (1) real searches — people type it into Pinterest search, confirmed in Trends; (2) buyable products — things people purchase online, in programs open to you; (3) 90 days of pins — you can make fresh, honest pins weekly without faking expertise; (4) beatable competition — specific enough that a beginner can be found; (5) honest rules — disclosure and claims you can follow without hype. A niche that fails any filter is a hobby, not a business — which is fine, as long as you know which one you're building."),
        ]),
        ("After the niche: the first 90 days", [
            ("p", "Niche chosen, the work is the [growth roadmap](/guides/how-to-grow-on-pinterest/): business account, keyword list, fresh pins on a fixed rhythm, monthly analytics. Re-validate the niche yearly in Trends — demand moves, and the tool that vetoed gym for us can veto your current niche later. If it does, you'll know early and cheaply."),
        ]),
    ],
    faqs=[
        ("What is the most profitable niche on Pinterest?", "Nobody honest can rank niches by profit for you — it depends on your destination, products and consistency. Demand-backed niches (home, food, beauty, crafts, gadgets) give you the searches; profit depends on what those searches land on."),
        ("Can I succeed in a crowded niche?", "Yes, with a specific angle: a defined audience, budget level, format or sub-topic the broad pins don't own. Specificity is how new accounts get matched."),
        ("Should I pick a niche I love or one with demand?", "Demand first, then find the angle inside it you can sustain for 90 days. Love without searches doesn't grow; demand without sustainability doesn't last."),
        ("How do I know my niche is wrong?", "Flat near-zero Trends interest, almost no autocomplete phrases, and 30+ days of keyworded fresh pins earning near-zero impressions. Change sub-topic before abandoning the whole niche."),
    ],
    key_takeaways=[
        "Best niche = proven Trends demand × a specific angle × a destination that fits.",
        "Home, food, beauty, crafts, travel, parenting and gadgets show durable Pinterest demand.",
        "We dropped gym (no demand) for gadgets (clear demand) — the method matters more than the choice.",
        "Validate in one sitting: Trends shape + autocomplete depth + top-pin angle check.",
        "Commit 90 days; re-validate yearly.",
    ],
    sources=[
        ("Pinterest Trends", "https://trends.pinterest.com/"),
        ("Pinterest Business", "https://business.pinterest.com/"),
        ("Pinterest Help Center", "https://help.pinterest.com/"),
        ("Pinterest Predicts (official annual trend report)", "https://business.pinterest.com/pinterest-predicts/"),
    ],
))


GUIDES.append(G(
    "pinterest-affiliate-marketing-guide",
    "pinterest-earning",
    "Pinterest Affiliate Marketing: Programs, Rules and Disclosure",
    "Pinterest Affiliate Marketing Guide: Rules & Programs",
    "Pinterest affiliate marketing explained: which programs allow Pinterest traffic, disclosure rules, cookies and the checklist before you pin any link.",
    "Affiliate marketing is Pinterest's most accessible earning route — and the one with the most rules. Here are the programs, the disclosure requirements, and the checklist to run before pinning a single link.",
    10,
    [
        ("Quick answer: allowed, with rules that differ by program", [
            ("p", "Pinterest allows affiliate links, and affiliate marketing is the earning route that needs no product of your own. But 'allowed by Pinterest' is only half the question: each affiliate program sets its own rules about where its links may appear, how disclosure must look, and how long its cookie lasts. The safe workflow is: choose a program whose terms fit Pinterest traffic, disclose the affiliate relationship clearly on every pin, link to pages you control where possible, and judge results on outbound clicks and your program dashboard. This guide is the checklist; the program-specific guides cover [Amazon](/guides/amazon-associates-pinterest/) and [AliExpress](/guides/aliexpress-affiliate-pinterest/) in depth."),
        ]),
        ("How affiliate marketing on Pinterest works", [
            ("img", "/assets/img/affiliate-flow.svg", "Flow diagram of compliant affiliate marketing on Pinterest: join a program and read its terms, get your tracked link, pin with disclosure, send the click somewhere honest, review clicks monthly.", "The compliant flow. Disclosure comes before the click, every time — and each program's own terms decide where links may live."),
            ("p", "You join a program, get tracked links, and place them where Pinterest users planning a purchase will find them — on pins directly where terms allow, or (safer and usually better) on your own pages that pins link to. When someone buys through your link within the cookie window, you earn a commission set by the program. Pinterest suits this because its users search with buying intent: 'small kitchen gadgets', 'budget home office ideas', 'gift for coffee lovers'. Your job is matching that intent to products honestly — clear photos, accurate prices, real usefulness — not spraying links."),
        ]),
        ("Programs compared", [
            ("table", ["Program", "Best for", "Pinterest fit", "Check before you pin"],
                [
                    ["Amazon Associates", "Almost any niche; trusted catalogue", "Strong via your own website (see the Amazon guide)", "Accepted traffic sources; cookie about 24 hours; strict disclosure + link rules"],
                    ["AliExpress Portals", "Visual, low-price gadgets and home finds", "Strong for home, decor and gadget boards", "Cookie around 30 days — check the current figure; shipping times vary"],
                    ["Awin (incl. ShareASale)", "Home, fashion, travel, craft brands in one network", "Broadest single network for Pinterest niches", "Terms vary by merchant — check each merchant's rules"],
                    ["Etsy Affiliates", "Handmade, vintage, craft supplies", "Strong for crafts and handmade niches", "Two programs exist — check which one you joined"],
                    ["CJ / impact.com", "Premium and larger brands", "Fashion, beauty, home, travel", "Availability and terms vary by brand"],
                ]),
            ("p", "Start with one or two programs that fit your niche. Add more only when the first ones earn clicks and your dashboard shows which products convert."),
        ]),
        ("Disclosure: required, on every pin", [
            ("p", "Every pin carrying an affiliate link needs a clear disclosure that a reader understands before clicking — wording like 'This pin contains affiliate links' in the description, and the same honesty on the landing page. This is required by Pinterest policy and by regulators such as the FTC in the US (and equivalents elsewhere). Disclosure is not a conversion killer; hidden affiliate relationships are a trust and account killer. The [affiliate disclosure guide](/guides/pinterest-affiliate-disclosure/) covers the rules, wording and placement across programs; the FTC's endorsement guidance is linked in the sources below — read it once, properly."),
        ]),
        ("Direct links vs your own pages", [
            ("p", "Pinning raw affiliate links is allowed by Pinterest, but program terms may restrict it, and you lose control of context, disclosure placement and measurement. The durable model — the one this site uses — is pins → your own page (review, comparison, guide) → affiliate links on that page. You control the disclosure, the product context and the analytics, and one page can earn from many pins. It also keeps you compliant with programs that require declared traffic sources you own. If you have no website at all, the [no-blog routes guide](/guides/make-money-on-pinterest-without-a-blog/) maps the destinations that work without one — and where direct links are a program risk. If Pinterest blocks a Pin's link as spam, the [blocked-link guide](/guides/pinterest-link-blocked-as-spam/) covers the official fix."),
        ]),
        ("The pre-pin checklist", [
            ("ol", [
                "Read the program's own terms for Pinterest/social traffic rules and disclosure requirements. Terms change; the program's page is the authority.",
                "Confirm your traffic sources are declared correctly in the program account (website, social profiles as required).",
                "Write the disclosure into the pin description and the landing page.",
                "Check the product page: photo, price and description must match what your pin shows. Mismatches kill trust and conversions.",
                "Use the program's official link tools — never shorten, cloak or alter affiliate links in ways the terms forbid.",
                "Track outbound clicks in Pinterest Analytics and conversions in the program dashboard. Judge monthly.",
            ]),
        ]),
        ("What affiliate marketing needs first: traffic", [
            ("p", "Commissions are a percentage of clicks, and clicks are a percentage of impressions. Our account's first month produced 9 outbound clicks total — honest proof the chain works, and a reminder that affiliate income is downstream of the [growth chain](/guides/start-a-blog-pinterest-traffic/). Build impressions → pin clicks → outbound clicks first; the affiliate layer monetises a chain that already runs."),
        ]),
    ],
    faqs=[
        ("Are affiliate links allowed on Pinterest?", "Yes, with clear disclosure — but each program's own terms also apply, and some restrict where links may appear. Check the program's terms before pinning, every time terms change."),
        ("Do I need a blog for Pinterest affiliate marketing?", "No, but a website you control makes disclosure, context and measurement far easier, and some programs require declared owned traffic sources. Pins → your page → affiliate links is the durable model."),
        ("Which affiliate program is best for beginners?", "The one whose products match your niche's searches. Amazon's catalogue fits most niches; AliExpress suits visual low-price finds. Start with one or two, not ten."),
        ("How long do affiliate cookies last?", "It varies: Amazon's is about 24 hours; AliExpress Portals' is around 30 days (check the current figure). Longer cookies help slow, seasonal searches; neither matters if the product page is weak."),
    ],
    key_takeaways=[
        "Pinterest allows affiliate links; each program's terms decide the details. Read them first.",
        "Disclose on every pin and landing page — required by Pinterest policy and regulators.",
        "Pins → your page → affiliate links beats raw links for control, compliance and measurement.",
        "Start with 1–2 programs matched to your niche's searches.",
        "Traffic first: commissions are downstream of outbound clicks.",
    ],
    sources=[
        ("Amazon Associates Central", "https://affiliate-program.amazon.com/"),
        ("AliExpress Portals", "https://portals.aliexpress.com/"),
        ("FTC Endorsement Guides", "https://www.ftc.gov/influencers"),
        ("Pinterest Help Center", "https://help.pinterest.com/"),
        ("Amazon Associates Operating Agreement", "https://affiliate-program.amazon.com/help/operating/agreement/"),
        ("Pinterest Commercial and Branded Content Guidelines", "https://policy.pinterest.com/en/commercial-and-branded-content-guidelines"),
        ("Pinterest Community Guidelines", "https://policy.pinterest.com/en/community-guidelines-2025"),
        ("FTC — .com Disclosures: four key points (summary)", "https://www.ftc.gov/business-guidance/blog/2013/03/ftc-reboots-com-disclosures-four-key-points-one-possible-way-bypass-issue-altogether"),
    ],
))

GUIDES.append(G(
    "amazon-associates-pinterest",
    "pinterest-earning",
    "Amazon Associates on Pinterest: Rules, Signup and the Safe Route",
    "Amazon Associates on Pinterest: Rules & Signup",
    "Amazon Associates with Pinterest traffic: the signup process, the accepted-networks rule most guides get wrong, and the compliant pins-to-website route.",
    "Amazon Associates is the most common Pinterest affiliate program — and the most commonly misdescribed. Here is the signup process, the traffic-source rule, and the compliant way to use Pinterest with it.",
    9,
    [
        ("Quick answer: use Pinterest to feed your website, not raw links", [
            ("p", "The compliant way to combine Amazon Associates with Pinterest is: pins send traffic to your own website (declared in your Associates account), and your Amazon affiliate links live on that website. Pinning raw Amazon affiliate links directly is where beginners get into trouble, because Amazon's program rules govern which traffic sources are accepted — and Pinterest is not on Amazon's list of accepted social networks for direct link placement. Many guides get this wrong; this one doesn't. The route that works: Pinterest for discovery, your site for the click, Amazon for the purchase."),
            ("img", "/assets/img/amazon-associates-signup.png", "Amazon Associates Central homepage, where you sign up and manage your affiliate account.", "Amazon Associates Central (affiliate-program.amazon.com) — signup, link tools, reports and the Operating Agreement all live here."),
        ]),
        ("The rule most guides get wrong", [
            ("p", "Amazon Associates requires you to declare your traffic sources (your websites and social accounts) and only use affiliate links in ways the Operating Agreement allows. Amazon maintains a list of accepted social media networks for direct link sharing; Pinterest is not on that list. That means: do not pin raw Amazon affiliate links as pin destinations. Instead, declare your website, place Amazon links on your website's pages with proper disclosure, and let Pinterest pins send visitors to those pages. Always confirm the current position in the Operating Agreement and your account settings — program rules change, and Amazon's own pages are the authority, not this guide."),
        ]),
        ("Signup process, step by step", [
            ("ol", [
                "Go to [Amazon Associates Central](https://affiliate-program.amazon.com/) and sign up with the Amazon account you want to earn with.",
                "Enter your account information and declare your traffic sources — your website first. Be accurate: undeclared sources are a compliance problem.",
                "Describe how you drive traffic and what your site is about. Honest, specific answers; Amazon reviews applications.",
                "Set up payment and tax information as prompted (required before payouts; follow Amazon's instructions for your country).",
                "Read the Operating Agreement properly — especially link placement, disclosure, and the rules against offline use, email use and link cloaking.",
                "Note the activation requirement: new Associates accounts must make a set number of qualifying sales within an initial window (currently 3 within 180 days — confirm the current figure in your account) or the application is closed and you reapply.",
            ]),
        ]),
        ("The compliant Pinterest workflow", [
            ("img", "/assets/img/amazon-routes.svg", "Diagram of Amazon on Pinterest: raw Associates links on pins carry account risk; Associates links on your own website and the Influencer Storefront are the compliant routes; disclosure always required.", "The two Amazon routes, honestly. Pinterest is not on Amazon Associates' accepted social-networks list — that single fact shapes the whole workflow."),
            ("ol", [
                "Create a page on your declared website for the product or topic: honest description, who it's for, drawbacks, and your Amazon link with clear affiliate disclosure.",
                "Make fresh pins for that page — keyword-first titles matched to buyer searches ('small kitchen gadgets under $20' style intent, without inventing prices you can't verify).",
                "Link pins to your page, never directly to Amazon.",
                "Keep prices and availability honest: don't print prices in pins that may change; let the Amazon page show the current price.",
                "Track outbound clicks in Pinterest Analytics and orders in Associates Central. Judge monthly.",
            ]),
        ]),
        ("Cookie reality", [
            ("p", "Amazon's affiliate cookie lasts about 24 hours from the click (with a longer window for items added to cart — check the current terms). Practically: the pin has to reach someone close to buying. Evergreen 'someday' content converts poorly on a 24-hour cookie; specific, problem-solving, gift-intent content converts better. This is a property of the program, not a flaw in your pins — plan content accordingly, and compare with longer-cookie programs like [AliExpress Portals](/guides/aliexpress-affiliate-pinterest/) for slow-burn topics."),
        ]),
        ("Disclosure wording", [
            ("p", "Amazon requires a specific disclosure statement on sites using its links (the 'As an Amazon Associate I earn from qualifying purchases' wording — use the current required text from the Operating Agreement) plus clear affiliate disclosure near links. On the Pinterest side, disclose in pin descriptions that the destination contains affiliate links. Both layers, every time — the [affiliate disclosure guide](/guides/pinterest-affiliate-disclosure/) explains how Amazon's wording sits on top of the FTC standard."),
        ]),
    ],
    faqs=[
        ("Can I pin Amazon affiliate links directly on Pinterest?", "Not safely. Pinterest is not on Amazon's accepted social networks list for direct link placement. The compliant route is pins → your declared website → Amazon links on your pages. Confirm the current rules in the Operating Agreement."),
        ("How long is the Amazon Associates cookie?", "About 24 hours from click, with a longer window for cart additions — confirm current terms in your account. Content must reach buyers close to purchase."),
        ("What do I need to get approved?", "A declared traffic source (website or accepted social account), accurate application details, and then qualifying sales within the initial window (currently 3 within 180 days — confirm in your account)."),
        ("Can I use Amazon product images on my pins?", "Only as the Operating Agreement and Amazon's image tools allow. Use official link/image tools; don't scrape or alter product images outside the permitted routes."),
    ],
    key_takeaways=[
        "Compliant route: pins → your declared website → Amazon links on your pages. Not raw links on pins.",
        "Pinterest is not on Amazon's accepted social networks list — the rule most guides get wrong.",
        "Cookie ≈24 hours: content must reach people close to buying.",
        "New accounts need qualifying sales in the initial window (currently 3 in 180 days — confirm).",
        "Amazon's required disclosure wording + Pinterest-side disclosure, every time.",
    ],
    sources=[
        ("Amazon Associates Central", "https://affiliate-program.amazon.com/"),
        ("FTC Endorsement Guides", "https://www.ftc.gov/influencers"),
        ("Pinterest Help Center", "https://help.pinterest.com/"),
        ("Amazon Associates Operating Agreement", "https://affiliate-program.amazon.com/help/operating/agreement/"),
    ],
))

GUIDES.append(G(
    "aliexpress-affiliate-pinterest",
    "pinterest-earning",
    "AliExpress Affiliate (Portals) on Pinterest: Signup and Workflow",
    "AliExpress Affiliate on Pinterest: Portals Guide",
    "AliExpress affiliate marketing with Pinterest: the Portals signup process, the ~30-day cookie, and a gadget-pin workflow matched to Pinterest's visual searches.",
    "AliExpress Portals suits Pinterest's visual, gadget-friendly searches — and its longer cookie forgives slow decisions. Here is the signup process and the workflow, honestly.",
    8,
    [
        ("Quick answer: a good fit for visual, low-price niches", [
            ("p", "AliExpress's affiliate program (Portals) fits Pinterest niches built on visual, low-price, problem-solving products — kitchen tools, home gadgets, organisers, lights. Its cookie runs around 30 days (check the current figure in Portals), which suits Pinterest's save-now-buy-later behaviour far better than a 24-hour cookie. Our own product pins are gadget pins for exactly this reason: the searches exist, the products photograph well, and the cookie window forgives slow decisions. This guide covers signup, link workflow and the honesty rules that matter with marketplace products."),
        ]),
        ("Signup process, step by step", [
            ("ol", [
                "Go to [AliExpress Portals](https://portals.aliexpress.com/) and register for the affiliate program with the account details requested.",
                "Complete your profile and payment information as prompted; follow the current instructions in Portals for your country.",
                "Read the program terms inside Portals — cookie duration, commission structure by category, and any traffic-source rules. Terms change; Portals is the authority.",
                "Generate your first tracked links with the Portals link tools and test one end-to-end (click it yourself, confirm it lands correctly).",
                "Check the reports view so you know where clicks and orders will appear before you need them.",
            ]),
        ]),
        ("The Pinterest workflow for gadget pins", [
            ("img", "/assets/img/aliexpress-steps.svg", "Flow diagram of the AliExpress affiliate workflow: join Portals, pick products with search demand, get your tracked link, pin with clear disclosure, track clicks monthly.", "Our AliExpress workflow for gadget pins. Portals' own link tools only — never a shortener."),
            ("ol", [
                "Pick products that solve a visible problem and photograph clearly — the pin has to explain itself at thumbnail size.",
                "Create a page on your own site for the product or roundup (honest description, who it's for, shipping-time reality), with your Portals link and clear affiliate disclosure. Direct pin links are possible where terms allow, but your own page gives you control and measurement.",
                "Make fresh pins per product angle: the problem, the before/after, the use case — distinct keyword titles each time.",
                "Link pins to your page. Track outbound clicks in Pinterest Analytics, orders in Portals.",
                "Retire products whose pages change, prices jump or quality complaints appear. Marketplace listings churn; your pins shouldn't outlive their accuracy.",
            ]),
        ]),
        ("Honesty rules for marketplace products", [
            ("ul", [
                "Shipping times: AliExpress delivery can take weeks. Say so on your page; a surprised buyer is a refund and a lost commission.",
                "Prices change constantly. Don't print prices on pins; let the product page show the current figure.",
                "Quality varies by seller. Pin products with clear photos, detailed descriptions and review history — and describe them as what they are, not as premium brands.",
                "Disclose affiliate links on pins and pages, every time, per Pinterest policy and regulator guidance.",
            ]),
        ]),
        ("Cookie and commission reality", [
            ("p", "Portals' cookie is around 30 days (confirm the current figure in your account), so a saved pin can still earn weeks later — a genuine advantage on Pinterest, where saves are 'buy later' behaviour. Commission rates vary by product category and change over time; Portals shows current rates per category, and this guide deliberately prints none — a rate quoted here would be stale within months. Judge the program on your own dashboard: clicks, orders, and effective earnings per hundred outbound clicks."),
        ]),
        ("Amazon vs AliExpress for Pinterest", [
            ("p", "Amazon: trusted catalogue, fast shipping, ~24-hour cookie, strict traffic-source rules — best via your own website ([Amazon guide](/guides/amazon-associates-pinterest/)). AliExpress: visual low-price finds, ~30-day cookie, slower shipping, listing churn — best for gadget/home niches where the product is the content. Many Pinterest affiliates run both: Amazon for trust-and-speed products, AliExpress for visual finds. The [affiliate overview](/guides/pinterest-affiliate-marketing-guide/) compares the wider field."),
        ]),
    ],
    faqs=[
        ("How long is the AliExpress affiliate cookie?", "Around 30 days — confirm the current figure in Portals, as terms change. It's substantially longer than Amazon's ~24 hours, which suits save-now-buy-later Pinterest behaviour."),
        ("Can I pin AliExpress affiliate links directly?", "Pinterest allows affiliate links with disclosure; Portals' own terms govern its links. We recommend pins → your own page → Portals links for control and measurement. Check current Portals terms before pinning."),
        ("What products work best from AliExpress on Pinterest?", "Visual problem-solvers: kitchen tools, organisers, lighting, small gadgets — products whose value is obvious in one image. Our top pin-click earners are exactly this category."),
        ("Are AliExpress commissions reliable?", "Commissions depend on completed, non-refunded orders and current category rates in Portals. Judge on your own dashboard over months, not on advertised maximums."),
    ],
    key_takeaways=[
        "Portals fits visual, low-price niches; ~30-day cookie suits Pinterest's save-later behaviour.",
        "Signup via portals.aliexpress.com; read current terms there — rates and cookies change.",
        "Workflow: product page on your site (with disclosure) → fresh pins → track both dashboards.",
        "Honesty rules: shipping times, changing prices, variable quality — say so on the page.",
        "Run Amazon and AliExpress side by side if your niche supports both.",
    ],
    sources=[
        ("AliExpress Portals", "https://portals.aliexpress.com/"),
        ("FTC Endorsement Guides", "https://www.ftc.gov/influencers"),
        ("Pinterest Help Center", "https://help.pinterest.com/"),
        ("Pinterest Commercial and Branded Content Guidelines", "https://policy.pinterest.com/en/commercial-and-branded-content-guidelines"),
    ],
))

GUIDES.append(G(
    "google-adsense-pinterest-blog",
    "pinterest-earning",
    "Google AdSense for a Pinterest Blog: The Real Application Process",
    "AdSense Low Value Content: Why Rejected, How to Fix",
    "AdSense 'low value content' rejection: what it means, why our site was rejected on 30 Nov, and the exact fixes before requesting review again.",
    "We applied for AdSense ourselves, waited three weeks in 'Getting ready', and were rejected for 'Low-value content'. Here is the real process, what the rejection means, and what we're fixing.",
    9,
    [
        ("Quick answer: AdSense reviews for value, not for traffic tricks", [
            ("p", "Google AdSense pays publishers to show ads on their websites — Pinterest traffic can feed those pages, but AdSense approval is about your website's content value, not your Pinterest account. Our own application is the case study: we applied on 9 November 2026, deployed the AdSense code and a correct ads.txt, sat in 'Getting ready' for about three weeks, and on 30 November 2026 the status changed to 'Needs attention' with the reason 'Low-value content'. Ownership was verified, ads.txt showed 'Authorised', and the Policy Centre showed no issues — the rejection was about content value, not technical setup. This guide walks the real process and the fixes, so your application doesn't repeat ours."),
            ("img", "/assets/img/adsense-start.png", "Google AdSense start page, where publishers sign up and manage site reviews.", "Google AdSense (adsense.google.com) — applications, site reviews, ads.txt status and the Policy Centre live here."),
        ]),
        ("The application process, as it actually went", [
            ("img", "/assets/img/adsense-timeline.svg", "Timeline of our AdSense application: applied 9 November 2026, rejected 30 November 2026 for low-value content, site rebuilt and review requested again 2 December 2026, currently 'Getting ready' under review.", "Our real AdSense timeline. The rejection was for 'Low-value content' — this guide is the fix list we worked through before reapplying."),
            ("ol", [
                "Create an AdSense account and add your site. Google gives you a code snippet to place on your pages (ownership verification) and an ads.txt line to publish at your domain root.",
                "Deploy both exactly as given. Our ads.txt line was verified byte-identical and showed 'Authorised' in AdSense — technical setup was never the problem.",
                "Request review. The status becomes 'Getting ready' while Google assesses the site. Ours stayed there from 9 November to 30 November 2026.",
                "The decision arrives in the Sites list: approved ('Ready'), or 'Needs attention' with a reason. Ours: 'Low-value content', with guidance that the site must provide authentic high-quality information, show ongoing curation, and generate genuine user interest.",
                "Fix, then request review again. We have NOT re-requested yet — reapplying into the same content state risks the same answer. The fixes are the rest of this guide.",
            ]),
        ]),
        ("What 'Low-value content' actually means", [
            ("p", "Google's message, in substance: the site does not yet meet the criteria for participation because its content doesn't demonstrate enough original value. For a site like ours at application time, the plausible gaps were visible in our own audit: accurate but generic text with no first-hand proof, zero images across all pages, an anonymous publisher, frozen update dates, and near-zero traffic. None of those is a policy violation — the Policy Centre showed 'No current issues' — they are value signals. The fix is not a trick; it is making the site demonstrably original: first-hand data, real screenshots, a named publisher, current dates, and content people actually search for."),
        ]),
        ("The fix list (what we're doing before reapplying)", [
            ("ul", [
                "First-hand proof on every guide: our own Pinterest Analytics data and screenshots, dated and labelled by scope. (This site's repositioning is built on exactly that.)",
                "Images on every page — screenshots of real tools and real results, not stock decoration.",
                "Ongoing curation made visible: correct update dates on pages and in the sitemap, and a results page updated monthly.",
                "Genuine user interest: content matched to real searches (Pinterest growth queries), with traffic arriving from Pinterest itself.",
                "A custom domain and real backlinks over time — authority signals a free subdomain can't provide.",
            ]),
        ]),
        ("AdSense + Pinterest traffic: how they fit", [
            ("p", "Pinterest sends readers; AdSense monetises pageviews on your site. The chain is the [traffic chain](/guides/start-a-blog-pinterest-traffic/): impressions → pin clicks → outbound clicks → visits → ad impressions. Two cautions. First, ad earnings scale with visits, and early Pinterest traffic is small — our first month produced 9 outbound clicks, which would earn approximately nothing; AdSense is a later-stage route, not a starting one. Second, never click your own ads or ask others to — invalid traffic ends accounts. Build genuine visits first; the ads are the last step, not the first."),
        ]),
        ("Before you apply: the checklist", [
            ("ol", [
                "Original content with first-hand value — data, screenshots, experience — not rewritten generic text.",
                "Images on your pages; a site with zero images reads as low-value at a glance.",
                "Complete site: About, Contact, Privacy Policy, Terms — a real publication, not a landing page.",
                "Correct ads.txt and ownership code deployed exactly as Google provides.",
                "Some genuine traffic arriving (Pinterest counts) and content matched to real searches.",
                "Patience: review takes weeks. 'Getting ready' for three weeks was our experience, not a malfunction.",
            ]),
        ]),
    ],
    faqs=[
        ("How long does AdSense review take?", "Weeks, commonly. Our site sat in 'Getting ready' from 9 to 30 November 2026 before the decision. Don't resubmit or re-add code while waiting — it restarts queues."),
        ("What does 'Low-value content' mean?", "Google judged the site's content not yet valuable/original enough for the program. It's a value assessment, not a policy strike — our Policy Centre showed no issues. Fix originality, proof, images, freshness and traffic, then reapply."),
        ("My ads.txt shows 'Not found' — what do I do?", "Check the file is at your domain root with the exact line Google provided, then wait — Google re-crawls on its own schedule. Ours flipped from 'Not found' to 'Authorised' with no changes. Don't remove and re-add the site; that restarts review."),
        ("Can Pinterest traffic get me approved?", "Traffic helps demonstrate genuine user interest, but approval is primarily about content value. Pinterest is a good traffic source for the 'interest' signal; it can't substitute for original content."),
        ("Should I reapply immediately after rejection?", "Only after real fixes. Reapplying into the same content state risks the same answer. We are fixing first, then re-requesting review."),
    ],
    key_takeaways=[
        "Our real timeline: applied 9 Nov 2026 → 'Getting ready' ~3 weeks → rejected 30 Nov, 'Low-value content'.",
        "Technical setup (code, ads.txt 'Authorised', ownership) was never the problem — content value was.",
        "Fixes: first-hand data + screenshots, images everywhere, current dates, real traffic, custom domain.",
        "Don't reapply into the same state; don't remove/re-add the site (restarts review).",
        "AdSense monetises visits — build the Pinterest traffic chain first.",
    ],
    sources=[
        ("Google AdSense Help", "https://support.google.com/adsense/"),
        ("Google AdSense", "https://adsense.google.com/start/"),
        ("Pinterest Business", "https://business.pinterest.com/"),
        ("Google AdSense Help — ads.txt guide", "https://support.google.com/adsense/answer/12171612"),
        ("Google AdSense Help — Make sure your site's pages are ready for AdSense", "https://support.google.com/adsense/answer/7299563"),
        ("Google AdSense Help — Eligibility requirements for AdSense", "https://support.google.com/adsense/answer/9724?hl=en-uk"),
        ("Google Search Central — How Google Search Works", "https://developers.google.com/search/docs/fundamentals/how-search-works"),
    ],
))

GUIDES.append(G(
    "sell-digital-products-pinterest",
    "pinterest-earning",
    "Selling Digital Products on Pinterest: Process, Honestly",
    "Selling Digital Products on Pinterest: Process",
    "Selling digital products with Pinterest: choosing, building, listing and pinning a product — the real process, including our not-yet-launched one.",
    "Digital products are Pinterest's highest-margin route — and the one with the most hype. Here is the real process: pick, build, list, pin. Including our own product, built but not yet launched.",
    9,
    [
        ("Quick answer: product first, pins second, patience throughout", [
            ("img", "/assets/img/product-steps.svg", "Flow diagram for selling a digital product on Pinterest: pick one specific problem, build the smallest useful product, list it where buyers are, pin the problem not the product, measure outbound clicks monthly.", "The honest sequence. Pins come fourth, not first — a product nobody searches for stays unsold however good the pins are."),
            ("p", "Selling digital products on Pinterest means creating something downloadable once — a planner, template, workbook, printable or guide — listing it on a storefront, and using pins matched to buyer searches to send customers to it. The margin is attractive because delivery is automatic, but the route demands the most upfront work of any on this site: a genuinely useful product, a listing that converts, and traffic. We built a digital product ourselves (a 16-sheet Excel workbook with 500+ formulas, QA-checked) — and, honestly, it is built but not yet launched, so this guide teaches the process from first-hand building experience, with no sales figures to show and none invented."),
        ]),
        ("Step 1: pick a product people search for", [
            ("p", "Start from demand, like everything on Pinterest: check [Pinterest Trends](/guides/pinterest-trends-niche-research/) and search autocomplete for the problem your product solves ('budget planner printable', 'content calendar template', 'meal prep planner'). Digital products that work on Pinterest are practical tools people plan with — the save-worthy category. Validate specificity: 'planner' is a crowd; 'weekly meal prep planner for beginners' is a search. If nobody searches for the problem, the product has no Pinterest future however good it is."),
        ]),
        ("Step 2: build something genuinely useful", [
            ("p", "Our own product is an Excel workbook for running a small agency's operations — 16 connected sheets, 500+ formulas, built and QA-checked with zero formula errors before any thought of selling it. That order matters: the product must survive a buyer's first ten minutes. Whatever you build, finish it to the standard you'd want as a customer, test it on someone who isn't you, and document what it does precisely. A half-finished template generates refunds and kills the pin traffic you worked for."),
        ]),
        ("Step 3: list it where buyers already are", [
            ("p", "Storefront options include Etsy (built-in search traffic, fees per sale), Gumroad (simple, creator-friendly), or your own site (full control, you bring all traffic). We prepared our product for Gumroad (store created, listing copy written, price decided) — the upload step is still pending, which is exactly the honest state many products sit in. Choose based on where your buyers already shop and how much traffic you can send yourself; Pinterest pins can feed any of them."),
        ]),
        ("Step 4: pin the product like a search result", [
            ("ol", [
                "One pin per buyer search phrase — the problem, the outcome, the format ('printable', 'template', 'spreadsheet').",
                "Show the product in use: screenshots, pages, the finished result. Digital products sell on visible usefulness.",
                "Link pins to the listing (or to your own product page that links onward), with honest descriptions of what's included.",
                "Make save-worthy companions: a free checklist or sample page pins well and pre-sells the full product.",
                "Track outbound clicks per pin; double down on the phrases that send buyers, not just viewers.",
            ]),
        ]),
        ("Step 5: price and expectations, honestly", [
            ("p", "We set our workbook's launch price at $29 — a deliberate decision, not a market promise. Price from the product's usefulness and comparable listings, not from income goals. And set expectations by the traffic chain: product sales are outbound clicks that convert, and early Pinterest traffic is small (our account's first month: 9 outbound clicks across all pins). A digital product is a long-tail asset: built once, pinned for months, judged quarterly — not a launch-week lottery."),
        ]),
        ("What we won't claim", [
            ("ul", [
                "No sales figures: our product is not launched yet, so there are none.",
                "No 'passive income' language: building, listing, pinning and supporting a product is work; the delivery is automatic, the business isn't.",
                "No market-size statistics: search demand you can check yourself in Trends beats any number printed here.",
            ]),
        ]),
        ("Watch: our video on this", [
            ("p", "We publish one short video per guide on our YouTube channel. This is the one for this guide."),
            ("video", "B5Ksx482LM8", "Pinterest Users Plan Weeks Ahead", "Our video on why Pinterest suits digital products: people plan weeks ahead, so a useful product pinned early keeps being found. This guide is the full sequence."),
        ]),
    ],
    faqs=[
        ("What digital products sell on Pinterest?", "Practical planning tools: planners, templates, workbooks, printables, checklists — products people search for by problem and save for later. Validate the exact phrases in Trends and autocomplete first."),
        ("Do I need my own website to sell digital products?", "No — Etsy or Gumroad can host the listing, and pins link there. Your own site adds control and a place for supporting content, but it isn't required to start."),
        ("How do I price a digital product?", "From usefulness and comparable listings, not income targets. We priced our workbook at $29 as a launch decision. Test, then adjust on real conversion data."),
        ("How long until a digital product sells via Pinterest?", "It depends on traffic, which takes months to build. Treat the product as a long-tail asset pinned steadily and judged quarterly."),
    ],
    key_takeaways=[
        "Product first: validate demand in Trends/autocomplete before building.",
        "Build to a standard that survives a buyer's first ten minutes — QA before listing.",
        "List where buyers are (Etsy/Gumroad/own site); pins feed any of them.",
        "Pin buyer searches, show the product in use, track outbound clicks per phrase.",
        "Our product: built, priced at $29, not yet launched — no sales claims, ever.",
    ],
    sources=[
        ("Pinterest Trends", "https://trends.pinterest.com/"),
        ("Pinterest Business", "https://business.pinterest.com/"),
        ("FTC Endorsement Guides", "https://www.ftc.gov/influencers"),
        ("Pinterest Commercial and Branded Content Guidelines", "https://policy.pinterest.com/en/commercial-and-branded-content-guidelines"),
    ],
))

GUIDES.append(G(
    "pinterest-for-youtube-creators",
    "pinterest-earning",
    "Pinterest for YouTube Creators: Cross-Traffic With Real Numbers",
    "How to Promote YouTube Videos on Pinterest (Real Data)",
    "How to promote YouTube videos on Pinterest: pinning videos, cross-posting Shorts, and our cross-platform numbers — including the day a Short got us indexed.",
    "We run the same videos on Pinterest and YouTube Shorts. Here is what cross-traffic actually looks like at beginner scale — small numbers, one surprising Google result, and the workflow that produced both.",
    8,
    [
        ("Quick answer: pin searchable videos, expect slow compounding", [
            ("p", "Pinterest can send viewers to YouTube videos and YouTube can send readers to your website — but at beginner scale both flows are a trickle, not a flood. We publish the same 30-second videos as Pinterest video pins and YouTube Shorts. In our first days, Shorts earned single-digit views (Day 1: 8, 4 and 5 views across three Shorts) while the same videos' pins earned comparable impressions — and then something unexpected happened: on 27 November 2026, Google crawled and indexed this site's [SEO guide](/guides/pinterest-seo-guide/) after following a link from one of our Shorts. Cross-traffic at this scale is less about volume and more about discovery paths."),
        ]),
        ("Our real cross-platform numbers", [
            ("table", ["Day", "Video", "Pinterest (impressions / views)", "YouTube Short views"],
                [
                    ["Day 1 (26 Nov 2026)", "Ad #22", "15 / 6", "8"],
                    ["Day 1", "Ad #23", "12 / 6", "4"],
                    ["Day 1", "Ad #24", "5 / 6", "5 (+1 like)"],
                    ["Day 2 (27 Nov 2026)", "Ad #25", "15 / 6", "4"],
                    ["Day 2", "Ad #26", "14 / 4", "3"],
                    ["Day 2", "Ad #27", "5 / 6", "6"],
                ]),
            ("p", "Small numbers, labelled as such. YouTube's own audience data for the channel showed 57.1% of Shorts viewers stayed to watch vs 42.9% swiping away — below the level that typically earns wider distribution, which is why the Shorts stayed in single digits. The lesson matches Pinterest's: the first seconds decide. Our hooks got stronger from ad #33 onward for exactly this reason."),
        ]),
        ("The workflow that works", [
            ("img", "/assets/img/crosspost-steps.svg", "Flow diagram of cross-posting: make one honest video, publish as a Pinterest video pin with a keyword-first title, publish as a Short with a shorter title, compare outbound clicks monthly.", "One video, two platforms, two different titles. We judge both on outbound clicks, not views."),
            ("ol", [
                "Make one vertical video (9:16) that stands alone: hook in 3 seconds, value by 10, one idea, on-screen text for muted viewing.",
                "Publish as a Pinterest video pin with a keyword-first title and a link to the exact guide page it teaches.",
                "Publish the same file as a YouTube Short with the guide link in the description (note: clickable description links and comment pinning may require YouTube's phone verification — a one-off step on your own device).",
                "Pin your best-performing Shorts' topics back on Pinterest with fresh designs — let each platform's data choose the next topic.",
                "Track both dashboards monthly. Judge topics on combined outbound behaviour, not one platform's vanity metric.",
            ]),
        ]),
        ("What each platform is actually for", [
            ("ul", [
                "Pinterest: search-driven discovery with a long tail — pins keep matching searches for months.",
                "YouTube Shorts: fast feedback on hooks and topics — retention data arrives in days.",
                "Your website: the destination both feed, where guides, ads and products live. Ours earned its first Google-indexed guide via a Short's link — proof that off-site links create discovery everywhere.",
            ]),
        ]),
        ("Mistakes to avoid", [
            ("ul", [
                "Pinning every video identically: each pin needs its own keyword title for Pinterest search, not the YouTube title copied over.",
                "Announcing instead of teaching: 'new video out' pins earn nothing; pins that teach the video's point earn clicks.",
                "Expecting either platform to rescue the other at zero scale. Both need the same 90 days of consistent, searchable content.",
                "Ignoring retention: if viewers swipe in 2 seconds on Shorts, the same hook fails on Pinterest. Fix the first 3 seconds once, benefit twice.",
            ]),
        ]),
    ],
    faqs=[
        ("Does pinning YouTube videos on Pinterest actually send views?", "At beginner scale, a trickle — our Shorts earned single-digit views in their first days. The compounding value is discovery paths: one Short's link led Google to index our SEO guide."),
        ("Should I post the same video to both platforms?", "Yes — one vertical file, two keyworded titles (each platform's search differs), each linking to the same guide page. That's our daily routine."),
        ("Why aren't my Shorts getting pushed?", "Retention: our channel showed 57.1% stayed vs 42.9% swiped — below typical push thresholds. Strengthen the first 3 seconds; the same fix improves Pinterest video pins."),
        ("Do I need phone verification on YouTube?", "For clickable external links in descriptions and some features, yes — a one-off verification on your own device. Until then, links are plain text; the workflow still functions."),
    ],
    key_takeaways=[
        "Cross-traffic at beginner scale is a trickle — its real value is discovery paths.",
        "Our Day 1–2 Shorts: 3–8 views each; retention 57.1% stayed — hooks decide everything.",
        "One vertical video, two keyworded titles, one destination page.",
        "A Short's link got our SEO guide indexed by Google (27 Nov 2026).",
        "Let each platform's data choose the next topic; fix the first 3 seconds once, benefit twice.",
    ],
    sources=[
        ("Pinterest Business", "https://business.pinterest.com/"),
        ("YouTube Help", "https://support.google.com/youtube/"),
        ("Pinterest Help Center", "https://help.pinterest.com/"),
        ("Pinterest Help Center — Pin performance and distribution", "https://help.pinterest.com/en/business/article/pin-performance-and-distribution"),
    ],
))



GUIDES.append(G(
    "claim-website-pinterest-rich-pins",
    "pinterest-strategy",
    "How to Claim Your Website on Pinterest and Enable Rich Pins",
    "How to Claim Your Website on Pinterest + Rich Pins",
    "How to claim your website on Pinterest step by step — HTML tag, file or DNS — and enable Rich Pins automatically from your pages' metadata. No validator.",
    "Claiming your website is the five-minute step that turns Pinterest from a place you post into a place you can measure. Here is the exact claim walkthrough we used on this site on 11 November 2026, how to check it worked, and how Rich Pins switch on by themselves.",
    11,
    [
        ("Quick answer: claim in minutes, Rich Pins automatic", [
            ("p", "To claim your website on Pinterest: open Settings, choose Link to Pinterest, click Claim next to Websites, prove ownership with an HTML tag, an HTML file, a DNS TXT record (or Google Merchant Centre, on some accounts), then click Verify. Pinterest checks automatically. Rich Pins need no application and no validator: add Open Graph or Schema.org markup to each page and Pinterest populates the extra information by itself, allowing up to 24 hours to sync. We claimed this website on 11 November 2026 with the HTML tag route. If you still need the business account itself, start with the [business account setup guide](/guides/pinterest-business-account-setup/) — this guide goes deep on the claim and Rich Pins only."),
        ]),
        ("What claiming does, in Pinterest's own terms", [
            ("p", "Claiming connects your website to your Pinterest profile. In Pinterest's own description, it gives you insight into how often your content is shared on Pinterest, and whenever an image from your claimed website is saved, your profile picture appears alongside the pin, the pin links to your Pinterest profile, and people see the option to follow you. The full official steps live in [Claim your website](https://help.pinterest.com/en/business/article/claim-your-website) in the Pinterest Help Center — follow that page if anything here and Pinterest ever disagree."),
            ("p", "Without a claim, a pin linking to your article is just a link: Pinterest shows it, people may click it, and you learn almost nothing about it. With a claim, three things change:"),
            ("ul", [
                "Attribution. Pins from your domain are connected to your profile. When someone saves your article from your site, Pinterest knows it came from you.",
                "Analytics for your domain. You can see impressions, saves, pin clicks and outbound clicks for pins linking to your site — including pins other people created from your pages, not only your own. The [analytics guide](/guides/pinterest-analytics-explained/) defines each of those numbers.",
                "Rich Pin attribution. Rich Pins pull extra information from your pages automatically from your page markup. With a claim, those pins are connected to your profile and their performance is counted in your domain analytics.",
            ]),
            ("p", "Claiming is free, and it changes nothing about how your website looks to visitors. The verification code Pinterest gives you sits in your site's code or DNS settings, invisible on the page itself. Two honest limits: claiming does not boost your pins in search by itself, and it does not guarantee traffic. It is plumbing — the measurement and attribution that makes every later decision possible. One rule from Pinterest worth knowing before you start: a website can only be claimed by one Pinterest account, and you must own the domain, subdomain or subpath and be able to edit its source code, so most social accounts and marketplace shops (Etsy, eBay, Amazon) cannot be claimed."),
        ]),
        ("The four claim methods (and which to pick)", [
            ("p", "Pinterest currently lists four ways to claim a website. Which ones you see depends on your account, so check the current list in the Help Center before you start — but in practice the choice is simple:"),
            ("table", ["Method", "What you do", "Pick it when"], [
                ["HTML tag", "Copy a personalised tag from Pinterest into the head section of your homepage source code.", "Most sites. Easiest to check: open your homepage source and see the tag before you verify. This is the route this site used."],
                ["HTML file", "Download a small file from Pinterest and upload it to your web server's root folder.", "You can upload files but cannot edit your homepage code. A subfolder upload will not be found."],
                ["DNS TXT record", "Copy a personalised TXT record from Pinterest into your domain host's DNS records (add @ as Host if your host asks).", "You manage DNS yourself and would rather not touch the site. Pinterest warns changes can take up to 72 hours to take effect."],
                ["Google Merchant Centre", "Enter your Merchant Centre ID and connect that Google account (currently available for some accounts only).", "You already run product data through Google Merchant Centre."],
            ]),
            ("p", "If you are unsure, take the HTML tag. It is the fastest to verify with your own eyes: the tag went into this site's homepage, the homepage was redeployed, the tag was confirmed live in the page source, and only then did we press Verify in Pinterest."),
        ]),
        ("Step by step: claiming your website", [
            ("img", "/assets/img/claim-steps.svg", "Flow diagram of claiming a website on Pinterest: Settings to Link to Pinterest to Claim, pick one of four methods, add the tag/file/record, wait for verification, Rich Pins switch on automatically.", "The five claim steps. DNS verification can take up to 72 hours; the tag and file methods are usually quick."),
            ("ol", [
                "Use a business account. Pinterest says a business account is not strictly required to claim, but recommends one to get the most from a claimed website — Analytics and the other business tools need it, and it is free. The [setup guide](/guides/pinterest-business-account-setup/) covers creating or converting an account without losing your pins.",
                "Find the claim section. Log in, open the menu in the top right corner, select Settings, click Link to Pinterest in the left-hand navigation, then click Claim next to Websites.",
                "Choose your verification method from the options Pinterest shows and follow its instructions. For the HTML tag: click the text in the box to copy it, click Continue, paste the tag into the head section of your homepage, and publish or redeploy so it is actually live. For the file: download it and upload it to the root folder. For DNS: paste the TXT record at your domain host.",
                "Confirm the tag or file is live before you verify. Open your homepage and view its source, searching for the code Pinterest gave you; or open the uploaded file's address and confirm it loads. Verifying too early just produces a failed attempt.",
                "Return to Pinterest, enter your website URL exactly as it appears — including https and any subdomain, for example https://pinterest-earning-method.netlify.app/ — and click Verify. Pinterest checks for the tag, file or record automatically. Copy the address from your browser rather than typing it from memory; a mismatch here is the most common reason a claim fails.",
                "After a successful claim, Pinterest says you may remove the tag, file or TXT record. Leaving it in place is also fine and costs nothing — this site's tag is still in its homepage head today. Either way, do not remove it before Verify succeeds.",
            ]),
        ]),
        ("How to check the claim worked", [
            ("ul", [
                "Your settings list the site. Go to Settings and select Claimed accounts: your website should appear under Websites. That list is the definitive check.",
                "Your profile shows the website. Open your public Pinterest profile: your website address should appear connected to it, and pins saved from your site carry your profile picture and link back to your profile.",
                "Analytics recognises your domain. Open Pinterest Analytics and look for your claimed domain. New data takes time to appear — a claim made today will not show a month of history tomorrow — but the domain should be recognised.",
                "A pin from your site carries attribution. Save a pin from one of your own pages and open it: it should connect back to your profile and your site cleanly, with no warnings.",
            ]),
            ("p", "If any of these fail, see the troubleshooting section below before changing anything else."),
        ]),
        ("What Rich Pins are, and how to enable them", [
            ("p", "Rich Pins are pins that automatically sync extra information from your website, so the pin stays accurate even if the page changes. Pinterest lists three types:"),
            ("ul", [
                "Article Pins add the headline, description and author of an article or blog post. For most readers of this site, this is the relevant type: every guide you publish can become one. Pinterest does not count listicles or pages with mostly images and little text as articles.",
                "Product Pins include the most up-to-date pricing, availability and product information — shown only when the product is in stock, the price is accurate, the data was updated recently and merchant guidelines are met.",
                "Recipe Pins add a title, serving size, cook time, ratings, diet preference and an ingredient list to recipes saved from your site.",
            ]),
            ("p", "How to enable Rich Pins on Pinterest, in full: add the right markup to each page you want enabled, and Pinterest does the rest. For articles, Pinterest's [Create rich Pins](https://help.pinterest.com/en/business/article/rich-pins) page asks for Open Graph or Schema.org markup in the head section of each page — for Open Graph, the required fields are og:title (your headline), og:description (a short description) and og:type set to article. Most modern site builders and blogging platforms add this automatically; if your site is hand-built, check that each article page includes it. Once the markup is in place, Pinterest's system starts populating Rich Pin content for pins linked to those pages automatically — there is no application, no validator and no approval step. Older guides describe a Rich Pin Validator tool; Pinterest retired it. Allow up to 24 hours for Pinterest to sync a page's information to its pins, and verify by saving a pin from a live article page and opening it to look for the extra information."),
            ("p", "Honesty about our own site: every guide here carries Open Graph tags, but we have not yet confirmed Rich Pin information appearing on a saved pin from this site, so we do not claim Rich Pins are live here. Treat the save-a-pin check as part of your own setup, not an assumption. Two more limits: Rich Pins add information to your pins, they do not redesign them — your image, title and description still do the attracting, which is why the [Pinterest SEO guide](/guides/pinterest-seo-guide/) matters as much as the markup. And editing a pin's details manually on Pinterest overwrites the synced rich metadata for that pin, so let the automatic information stand."),
        ]),
        ("Troubleshooting: when the claim does not go through", [
            ("ul", [
                "Verify fails or the claim never clears. The most common cause is verifying before the tag or file was actually live — a deploy that had not finished, or a DNS record still spreading (Pinterest allows up to 72 hours). Re-check that the tag is visible in your live homepage source, then verify again.",
                "Wrong domain or subdomain. example.com and www.example.com are different addresses, and so is a subdomain such as blog.example.com. Claim the exact address your site actually lives on, and check what you entered character by character. Each website you claim is treated as a separate domain unless they route to the same place.",
                "The tag is on the wrong page. The HTML tag belongs in the head of the homepage Pinterest checks — not on a single article, and not in a draft that was never published. If your platform has separate fields for the homepage and for posts, use the homepage one.",
                "A plugin or theme ate the tag. Some platforms strip code they do not recognise. If the tag is in your settings but absent from the live page source, that is what happened — use your platform's official verification field or plugin instead of pasting raw code. Pinterest's claim page lists per-platform resources for common hosts.",
                "The site is already claimed. A website can only be claimed by one Pinterest account. If a previous account or a colleague claimed it, that claim has to be removed there first (Settings, Claimed accounts, Unclaim) before yours can succeed.",
                "More than one website. You can claim more than one website, but each one is claimed separately, with its own verification. Claim the main one first and get it working before adding a second.",
            ]),
            ("p", "If you have checked all six and the claim still fails, leave it for a day and try once more — DNS and platform caches are the usual hidden cause, and they clear on their own. Do not keep re-verifying every few minutes; repeated failed attempts do not speed anything up."),
        ]),
        ("What to do with the claim once you have it", [
            ("p", "The claim itself earns nothing. What it earns you is the ability to see what works. Put it to use in this order:"),
            ("ol", [
                "Publish pins that link to exact pages — never to your homepage when the image promises a specific article. The claim makes those pins measurable; the exact link makes them useful.",
                "Wait a week, then open Analytics. Note which of your pages earned the first outbound clicks. Those are early signals, not verdicts — but they tell you which topics to write more about. Our own dated record is on [Our Pinterest Results](/guides/our-pinterest-results/).",
                "Fix the pages that get clicks but lose visitors. A pin that earns clicks and a page that answers the pin's promise is the whole system. If the page is thin, improve the page before making more pins about it.",
                "Keep the claim and the metadata maintained. Every new article needs the same Open Graph or Schema.org markup as the old ones, or its Rich Pin simply will not populate.",
            ]),
            ("p", "Claiming is step zero of measurement, the same way a business account is step zero of publishing. Do it once, check it properly, and then get back to the work it exists to measure: helpful pages, honest pins, and steady publishing. New to the whole sequence? The [Start Here roadmap](/start-here/) puts this step in order with the rest of your first 90 days."),
        ]),
        ("Watch: our video on this", [
            ("p", "We publish one short video per guide on our YouTube channel. This is the one for this guide."),
            ("video", "WpUCFnHQ5rQ", "Claim Your Website: Rich Pins, More Credibility", "Our video on claiming: Rich Pins switch on automatically from your pages' data once the site is claimed — no application, no validator. Steps above."),
        ]),
    ],
    faqs=[
        ("Why should I claim my website on Pinterest?", "Because it connects pins from your domain to your profile — your profile picture appears alongside them and they link to your profile — and unlocks analytics for pins linking to your site, including pins other people make from your pages. Without it, you publish blind."),
        ("How long does Pinterest website claiming take?", "Minutes once the verification tag, file or DNS record is live. The slow part is getting that verification live: a site deploy takes minutes, while Pinterest warns a DNS change can take up to 72 hours. Verify only after you have confirmed the tag or file is live on your own site."),
        ("How do I enable Rich Pins on Pinterest?", "Add Open Graph or Schema.org markup to the head of each page you want enabled — for articles: og:title, og:description and og:type set to article. Pinterest then populates Rich Pin content automatically; there is no validator, application or approval step. Allow up to 24 hours to sync, then save a pin from the page to check."),
        ("Do I need to claim my website before Rich Pins work?", "The markup on your pages is what enables Rich Pins. Claiming connects those pins to your profile and counts them in your domain analytics, so do both — claim first, then check your pages' markup."),
        ("Can I claim more than one website?", "Yes, but each website is claimed separately with its own verification, and a website can only be claimed by one Pinterest account. Claim your main site first and confirm it works before adding another."),
    ],
    key_takeaways=[
        "Claiming is free and invisible to visitors; it buys you attribution and domain analytics — we claimed this site on 11 Nov 2026.",
        "Pick the HTML tag unless you have a reason not to — and confirm it is live in your homepage source before pressing Verify.",
        "Claim the exact address your site lives on; a subdomain or www mismatch is the most common failure. DNS can take up to 72 hours.",
        "Rich Pins need correct page markup (Open Graph or Schema.org) — no validator or approval; Pinterest populates them automatically, allowing up to 24 hours for sync.",
        "The claim earns nothing by itself; it exists so you can see which pins and pages earn outbound clicks, and do more of that.",
    ],
    sources=[
        ("Pinterest Help Center — Claim your website", "https://help.pinterest.com/en/business/article/claim-your-website"),
        ("Pinterest Help Center — Create rich Pins", "https://help.pinterest.com/en/business/article/rich-pins"),
        ("Pinterest Help Center — Types of Pins on Pinterest", "https://help.pinterest.com/en/article/types-of-pins-on-pinterest"),
        ("Pinterest Business", "https://business.pinterest.com/"),
    ],
))

GUIDES.append(G(
    "pinterest-seo-checklist",
    "pinterest-seo",
    "Pinterest SEO Checklist: Pre-Publish & Weekly Audit",
    "Pinterest SEO Checklist: Pre-Publish & Weekly Audit",
    "Tick-box Pinterest SEO checklist: audit setup, keywords, pins, boards and reviews before you publish — every step linked to the guide that teaches it.",
    "A tick-box audit for Pinterest SEO: setup, keywords, pins, boards and reviews — each check linked to the guide that teaches it. Run it before every publish.",
    8,
    [
        ("Quick answer: a two-minute audit, not another guide", [
            ("img", "/assets/img/audit-loop.svg", "Checklist diagram of the two-minute pre-publish audit: title, description, board, link, image, and freshness — checked before every publish.", "The two-minute audit this checklist teaches. Run it before every publish; the full tick-box version is below."),
            ("p", "This page is a tick-box audit, not a second SEO guide. The [Pinterest SEO guide](/guides/pinterest-seo-guide/) teaches the system — how Pinterest search works and why each step matters. This checklist is the routine that makes sure you applied that system: a one-time setup audit, a two-minute check before every pin you publish, a five-minute weekly check, and a thirty-minute monthly review. Every tick below links to the guide that teaches it, so if a check fails you can learn the step instead of guessing."),
            ("p", "One honest limit before you start: ticking every box does not guarantee ranking or traffic. Pinterest still needs time, demand for your topic, and people engaging with your pins. What the checklist does is remove the fixable misses that quietly cost beginners weeks — on our account, twelve pins sharing one title earned zero clicks for weeks, and pins linked to our homepage earned impressions with zero website visits. Those were checklist failures, not algorithm punishment. Run the audit, fix what fails, then judge results monthly like the [growth roadmap](/guides/how-to-grow-on-pinterest/) describes."),
            ("ul", [
                "Setup audit (once, then quarterly): business account, claimed website, Rich Pin markup, baseline numbers.",
                "Per-pin audit (about two minutes, every publish): phrase, title, description, image, alt text, freshness, destination.",
                "Weekly check (five minutes): pins went out on schedule; note early clicks, change nothing yet.",
                "Monthly review (thirty minutes): read the funnel, list what earned outbound clicks, plan next month from winners.",
            ]),
        ]),
        ("1. Account and setup audit (run once, recheck quarterly)", [
            ("p", "Setup comes first because everything measurable depends on it. Without a business account and a claimed website you cannot see domain-level results, so every later check is guesswork. Work through these once; recheck them quarterly or whenever you change websites."),
            ("table", ["☐ Check", "Done when", "Learn it"],
                [
                    ["Business account active", "You can open Pinterest Analytics", "[Business account setup](/guides/pinterest-business-account-setup/)"],
                    ["Website claimed and verified", "Claim shows verified and domain analytics are visible", "[Claim your website + Rich Pins](/guides/claim-website-pinterest-rich-pins/)"],
                    ["Rich Pin markup on your pages", "Article pages carry Open Graph or Schema.org tags; a fresh pin shows the extra info within about 24 hours", "[Claim your website + Rich Pins](/guides/claim-website-pinterest-rich-pins/)"],
                    ["Profile says what you pin about", "Name and bio use the words people search, not only a brand name", "[Business account setup](/guides/pinterest-business-account-setup/)"],
                    ["Day-one baseline recorded", "Starting impressions, pin clicks and outbound clicks noted with a date", "[Analytics explained](/guides/pinterest-analytics-explained/) · [Our results](/guides/our-pinterest-results/)"],
                ]),
            ("p", "We claimed this website on 11 November 2026 with the HTML tag route. If your claim fails, the usual cause is claiming a slightly different address than the one your site actually lives on — the [claim guide](/guides/claim-website-pinterest-rich-pins/) walks through the fixes in order."),
        ]),
        ("2. Keyword research checklist (one row per pin)", [
            ("p", "Every pin starts as one row in a simple list: one main search phrase, written down before you design anything. The free workflow — autocomplete, guided search, Trends, your own analytics — is taught in full in the [keyword research guide](/guides/pinterest-keyword-research/). This section is just the audit version of it."),
            ("table", ["☐ Check", "Done when", "Learn it"],
                [
                    ["One main phrase chosen, exact wording recorded", "Phrase copied as typed in Pinterest search, not paraphrased", "[Keyword research](/guides/pinterest-keyword-research/)"],
                    ["Demand checked in Trends", "Shape is steady, rising or seasonal — not flat near zero; seasonal topics scheduled 6–10 weeks ahead of the peak", "[Pinterest Trends](/guides/pinterest-trends-niche-research/)"],
                    ["Search intent matched", "Top pins for the phrase match your format (steps, list, ideas, how-to)", "[Keyword research](/guides/pinterest-keyword-research/)"],
                    ["Phrase specific enough for a new account", "Specific phrase beats a broad crowd phrase", "[Keyword research](/guides/pinterest-keyword-research/)"],
                    ["List row started", "Phrase, source, demand shape, planned title and destination filled in", "[Keyword research](/guides/pinterest-keyword-research/)"],
                ]),
        ]),
        ("3. Pin creation checklist (run before every publish)", [
            ("p", "This is the two-minute audit you run on every pin, in this order. Title first, destination last — if either fails, fix it before publishing, because both are cheap to fix now and expensive to discover a month later. The reasoning behind each rule is in the [SEO guide](/guides/pinterest-seo-guide/); this table is the pass/fail version."),
            ("table", ["☐ Check", "Done when", "Learn it"],
                [
                    ["Title: phrase first, then benefit — and distinct", "Search phrase opens the title; no other pin uses the same title", "[SEO guide](/guides/pinterest-seo-guide/) · [Which pins get clicks](/guides/which-pins-get-clicks/)"],
                    ["Description: natural sentences, related phrases", "2–3 readable sentences with a clear reason to click — not a keyword dump", "[SEO guide](/guides/pinterest-seo-guide/)"],
                    ["Affiliate disclosure present (if the pin carries an affiliate link)", "Disclosure on the pin and on the landing page", "[Affiliate marketing guide](/guides/pinterest-affiliate-marketing-guide/)"],
                    ["Image text readable at thumbnail size", "Key phrase or short version legible when small", "[SEO guide](/guides/pinterest-seo-guide/)"],
                    ["Alt text written", "Plain, accurate description including the topic — not left blank", "[SEO guide](/guides/pinterest-seo-guide/)"],
                    ["Fresh: new design and new title angle", "Not an identical re-pin of an existing pin", "[Pin strategy](/guides/pinterest-pin-strategy/)"],
                    ["Destination is the exact page promised — and tested", "Clicking the pin lands on the promised page, never the homepage", "[SEO guide](/guides/pinterest-seo-guide/) · [Which pins get clicks](/guides/which-pins-get-clicks/)"],
                    ["Promise matches the page", "Page title and content deliver what the pin promises", "[Which pins get clicks](/guides/which-pins-get-clicks/)"],
                ]),
        ]),
        ("4. Board setup checklist", [
            ("p", "Boards are ranking assets, not folders. A board named for a search helps Pinterest place every pin saved to it; a cute personal name helps no one find anything. Audit boards when you create them, then tidy quarterly."),
            ("table", ["☐ Check", "Done when", "Learn it"],
                [
                    ["Board name reads like a search", "Name uses the words people type for that topic", "[SEO guide](/guides/pinterest-seo-guide/)"],
                    ["Board description keyworded", "One or two natural sentences naming the topic", "[SEO guide](/guides/pinterest-seo-guide/)"],
                    ["Pin saved to its most relevant board first", "First save is the strongest topical match", "[SEO guide](/guides/pinterest-seo-guide/)"],
                    ["Boards focused, not overlapping", "A handful of sharp boards; no near-duplicates", "[Pin strategy](/guides/pinterest-pin-strategy/)"],
                    ["Quarterly tidy scheduled", "Merge or rename anything that does not read like a search", "[Pin strategy](/guides/pinterest-pin-strategy/)"],
                ]),
        ]),
        ("5. Publish routine checklist", [
            ("p", "A checklist per pin only works inside a rhythm you keep. Our account publishes 3 fresh video pins a day at fixed times; yours can be one a day — the audit is the same. What matters is that the rhythm survives busy weeks."),
            ("table", ["☐ Check", "Done when", "Learn it"],
                [
                    ["Fixed rhythm kept this week", "Pins went out at the planned times — no burst, then silence", "[Pin strategy](/guides/pinterest-pin-strategy/)"],
                    ["Every pin fresh and keyworded", "Quality held at your chosen volume; if quality drops, the volume is wrong", "[Pin strategy](/guides/pinterest-pin-strategy/)"],
                    ["Batch link check done", "Every destination clicked once before scheduling", "[Pin strategy](/guides/pinterest-pin-strategy/)"],
                    ["One variable changed at a time", "Next experiment isolated so the result means something", "[SEO guide](/guides/pinterest-seo-guide/)"],
                ]),
        ]),
        ("6. Weekly and monthly review checklist", [
            ("p", "Reviews are where the checklist pays off: your own numbers tell you which phrases and topics to repeat. Keep weekly checks to five minutes and monthly reviews to thirty — daily judging on a new account mostly measures noise, and deleting slow pins destroys the evidence you need. Definitions for every number below are in [Analytics explained](/guides/pinterest-analytics-explained/)."),
            ("table", ["When", "☐ Check", "Done when", "Learn it"],
                [
                    ["Weekly (5 min)", "Pins published on schedule", "No gaps in the rhythm", "[Pin strategy](/guides/pinterest-pin-strategy/)"],
                    ["Weekly (5 min)", "Unusual early clicks noted", "Written down — not acted on yet", "[Pin strategy](/guides/pinterest-pin-strategy/)"],
                    ["Monthly (30 min)", "Funnel read: impressions → pin clicks → outbound clicks", "Weakest step named in one sentence", "[Analytics explained](/guides/pinterest-analytics-explained/)"],
                    ["Monthly (30 min)", "Top Pins sorted by outbound clicks; winners listed", "Next month's topics come from winners", "[Which pins get clicks](/guides/which-pins-get-clicks/)"],
                    ["Monthly (30 min)", "Saves checked (keep-worthiness)", "If saves sit near zero, more save-worthy formats planned", "[How the algorithm works](/guides/pinterest-algorithm/)"],
                    ["Monthly (30 min)", "Impressions judged on a 30-day view", "Trend assessed — not a 7-day comparison against a peak", "[Pinterest impressions](/guides/pinterest-impressions/)"],
                    ["Monthly (30 min)", "Winning phrases expanded, dead phrases retired", "Result column updated for every pin", "[Keyword research](/guides/pinterest-keyword-research/)"],
                    ["Monthly (30 min)", "Numbers logged with scope and date range", "This month comparable to last month", "[Our results](/guides/our-pinterest-results/)"],
                ]),
        ]),
        ("Common fails: what a missed tick actually costs", [
            ("p", "Most of these cost us real weeks before we understood them. None of them needs a new tool to fix — each one is a tick that was skipped. The full list of twelve, with fixes, is in [12 Pinterest mistakes beginners make](/guides/pinterest-mistakes-to-avoid/)."),
            ("table", ["Missed tick", "What it cost us", "Fix"],
                [
                    ["Same title on many pins", "Twelve pins with one identical title earned zero clicks for weeks", "One distinct, phrase-first title per pin — [Which pins get clicks](/guides/which-pins-get-clicks/)"],
                    ["Pins linked to the homepage", "Impressions arrived while outbound clicks stayed at zero", "Link the exact page promised — [SEO guide](/guides/pinterest-seo-guide/)"],
                    ["Clever titles with no searchable words", "Pinterest had nothing to match the pins against", "Phrase first, hook second — [Pinterest impressions](/guides/pinterest-impressions/)"],
                    ["Content nobody saves", "Zero saves across our first 36 pins to this website, capping distribution", "Plan save-worthy formats — [How the algorithm works](/guides/pinterest-algorithm/)"],
                    ["Judging daily and deleting slow pins", "Pins earned first clicks weeks later, untouched — deleted pins teach nothing", "Judge monthly; fix future pins — [Pin strategy](/guides/pinterest-pin-strategy/)"],
                    ["Bursts, then silence", "Fresh-pin evidence stops, and impressions slide with it", "Fixed rhythm you can hold for 90 days — [Pin strategy](/guides/pinterest-pin-strategy/)"],
                ]),
        ]),
        ("Your first run (15 minutes)", [
            ("ol", [
                "Run the setup audit (section 1). If the website is not claimed yet, claim it first — [how to claim your website on Pinterest](/guides/claim-website-pinterest-rich-pins/).",
                "Pick one phrase for your next pin using the keyword checks (section 2) and write the list row.",
                "Build the pin, then run the pin creation checks (section 3) top to bottom. Fix failures before publishing — title and destination first.",
                "Save it to its most relevant board (section 4), publish on your fixed rhythm (section 5), and put the weekly and monthly reviews in your calendar (section 6).",
                "New to the whole sequence? The [Start Here roadmap](/start-here/) puts this checklist in order with the rest of your first 90 days.",
            ]),
        ]),
        ("Watch: our video on this", [
            ("p", "We publish one short video per guide on our YouTube channel. This is the one for this guide."),
            ("video", "itruApkVSTY", "Pinterest SEO Checklist for Beginners: 5 Steps Before You Pin", "Our video walkthrough of the pre-publish audit: five steps before you pin, in under a minute. The full tick-box version is above."),
        ]),
    ],
    faqs=[
        ("How is this checklist different from the Pinterest SEO guide?", "The [SEO guide](/guides/pinterest-seo-guide/) teaches the system — how Pinterest search works and why each step matters. This checklist is the audit routine: tick-box checks you run before publishing and on review days, each linked back to the guide that teaches it. Read the guide to learn; use this page to verify."),
        ("How often should I run the full checklist?", "Setup checks once, then quarterly. Pin creation checks before every publish (about two minutes). Weekly checks in five minutes. Monthly review in thirty minutes. Running the full audit daily is unnecessary — pins rank over weeks, not hours."),
        ("Should I fix old pins that fail the checklist?", "Generally, fix future pins and leave the library intact. Pins are placed slowly — several of ours earned their first outbound click weeks after publishing, untouched. Deleting slow pins removes both the pin and the evidence. The exception is a broken or wrong destination link: fix that wherever you find it."),
        ("What if a pin fails one check — publish anyway?", "Fix the title and the destination before publishing; both take seconds and both decide whether the pin can be found and clicked at all. Alt text and description wording are also quick fixes. Publishing a pin you know fails a basic check just creates another zero to explain later."),
        ("Will ticking every box guarantee rankings or traffic?", "No. The checklist removes fixable misses; it cannot create demand for a topic, speed up Pinterest's testing of a new account, or make people engage. Our account still needed most of a month of daily keyworded pins to move from 142 to 2,183 impressions. Judge on 30-day trends, and treat the checklist as hygiene, not a promise."),
    ],
    key_takeaways=[
        "Setup once, pin checks every publish, review weekly and monthly — that rhythm is the checklist.",
        "The three ticks that matter most: one phrase per pin, a distinct phrase-first title, and the exact page promised as the destination.",
        "This page audits; the linked guides explain. If a check fails, learn the step instead of guessing.",
        "A missed tick is cheap before publish and expensive after — duplicate titles cost us weeks of zero clicks.",
        "No checklist guarantees ranking. Remove the misses, publish steadily, and judge on 30-day trends.",
    ],
    sources=[
        ("Pinterest Business", "https://business.pinterest.com/"),
        ("Pinterest Help Center", "https://help.pinterest.com/"),
        ("Pinterest Trends", "https://trends.pinterest.com/"),
        ("Pinterest Help Center — Review Pin specs", "https://help.pinterest.com/en/article/review-pin-specs"),
        ("Pinterest Help Center — Pin performance and distribution", "https://help.pinterest.com/en/business/article/pin-performance-and-distribution"),
    ],
))

GUIDES.append(G(
    "make-money-on-pinterest-without-a-blog",
    "pinterest-earning",
    "Make Money on Pinterest Without a Blog: The No-Blog Routes, Honestly",
    "Make Money on Pinterest Without a Blog (Honest Guide)",
    "Make money on Pinterest without a blog: link pins straight to affiliate products, marketplaces, YouTube or services — verified routes and the Amazon exception.",
    "No blog? Pins can still earn: link them straight to affiliate products, your marketplace listings, YouTube videos or a service page. Here is what each route allows, what Amazon forbids, and what you give up without a website of your own.",
    9,
    [
        ("Quick answer: yes — the destination changes, not the work", [
            ("img", "/assets/img/noblog-routes.svg", "Diagram of four no-blog earning routes: affiliate product pins, marketplace listings, YouTube videos, and a service page — plus what you give up without a website and the Amazon warning.", "The four no-blog routes. The work — keywords, fresh pins, disclosure — is identical; only the destination changes."),
            ("p", "Yes, you can make money on Pinterest without a blog. A pin's destination link does not have to be your own article: it can be an affiliate product page, your listing on a marketplace, a YouTube video, or a page where people hire you. What does not change is everything before the click — Pinterest still pays $0 per view (its Creator Rewards program ended on 30 November 2022 and no per-view payment replaced it), so the destination has to earn, and you still need the traffic chain first: keyword-matched fresh pins earning impressions, pin clicks and outbound clicks. The [earning overview](/guides/how-to-make-money-on-pinterest/) compares every route, blog included; this page covers only the destinations that work with no website at all — including the Amazon exception that catches beginners out."),
        ]),
        ("What 'without a blog' really means", [
            ("p", "Think of the pin as a signpost. With a blog, the signpost points to your article, and the article earns — ads, affiliate links, product sales. Without a blog, the signpost points straight at someone else's checkout: a retailer's product page carrying your affiliate link, your own listing on Gumroad or Etsy, a monetised YouTube video, or a booking page for your services. You skip writing articles, hosting and AdSense (which needs your own site — see the [AdSense guide](/guides/google-adsense-pinterest-blog/)), and you skip claiming a website for domain-level analytics, because you cannot claim what you do not own (see [claim your website](/guides/claim-website-pinterest-rich-pins/)). You do not skip niche demand, keyword research, fresh pins, disclosure, or program approval. No-blog removes the website, not the work."),
        ]),
        ("Route 1: direct affiliate links on pins", [
            ("p", "This is the route most no-blog guides mean, and Pinterest does allow it. Pinterest's own Commercial and Branded Content Guidelines say affiliate links help creators 'get paid for the work that they do', and its creator guide walks through adding an affiliate link as a pin's destination — with the link going directly to the shop's product detail page, and the pin title and description matching that page. Pinterest is not a party to your affiliate agreement: you join a program or network yourself (Pinterest names Rakuten, LTK, ShopStyle and Amazon Associates US as official partners), and that program's terms decide whether its links may sit on pins."),
            ("p", "Pinterest's affiliate rules, from the same guidelines: follow the paid partnership rules, which means a clear disclosure of the commercial nature of the content (Pinterest gives #ad and its paid partnership label as examples); operate generally one authentic account; keep affiliate content original and adding unique value; be transparent about your links and how they behave — some shortener services are not supported, and a blocked link has to be edited; never use fake accounts, quid-pro-quo saves, or ask others to pin your affiliate ID; and do not create affiliate pins repetitively or in large volumes, which Pinterest treats as spam. On top of Pinterest's rules, regulators apply: in the US, the FTC treats an affiliate commission as a material connection that must be disclosed clearly and conspicuously on the pin itself — pins count as endorsements. That is general information, not legal advice; the [affiliate disclosure guide](/guides/pinterest-affiliate-disclosure/) has the rules and wording, and the [affiliate marketing guide](/guides/pinterest-affiliate-marketing-guide/) has the full method and checklist."),
            ("p", "We run this route ourselves: our WEXON account (@wexontech) publishes AliExpress affiliate video pins in a gadget niche, with the affiliate relationship disclosed in every video. AliExpress Portals' own terms govern those links (its cookie runs around 30 days — check the current figure in Portals), and the [AliExpress guide](/guides/aliexpress-affiliate-pinterest/) covers signup and workflow. The honest limits of the direct route: you have no page of your own, so no comparison content, no email capture, and no control if a listing changes or disappears — your pin outlives its accuracy unless you maintain it."),
        ]),
        ("The Amazon exception: read this before pinning Amazon links", [
            ("p", "Pinterest allowing affiliate links is only half the question, because Amazon's own rules point the other way. Amazon Associates' Application Review page lists the social networks it currently accepts as traffic sources: Facebook (open groups and fan pages), Instagram, Twitter, YouTube, TikTok and Twitch. Pinterest is not on that list. So a direct Amazon Associates link on a pin is a risk to your Associates account — not to your Pinterest account — which is why this site's [Amazon guide](/guides/amazon-associates-pinterest/) uses Pinterest as traffic to pages that carry the links."),
            ("p", "The sanctioned no-blog Amazon route is the Amazon Influencer Program with Storefront linking. Pinterest's Help Center documents it: you need a Pinterest business account, participation in the Amazon Influencer Program, and an Amazon Storefront; once linked, affiliate links and an affiliate disclosure are applied automatically when you tag eligible Amazon products, and your Storefront features on your profile. Amazon's own explainer says creators apply with a qualifying TikTok, Instagram, YouTube, Pinterest or Facebook account and are judged on content quality, engagement rate and follower count, with no published minimum — approval is not guaranteed, and Pinterest describes the connection as available to eligible creators only. If you are a plain Associate with no Storefront, the compliant route remains pin → your page → Amazon links, which is the blog model."),
        ]),
        ("Route 2: your own products, listed on a marketplace", [
            ("p", "If the product is yours, the pin can link straight to its listing — no blog in between. On Gumroad, you create the product page, upload the file, and share the link anywhere; Gumroad handles checkout, delivery and sales tax, and charges a percentage of each sale rather than a monthly fee (check its current pricing page before you depend on a figure). On Etsy, Etsy's own help encourages sellers to share listings to social media, Pinterest included, through its Social Media tool, and its Share & Save program rewards you for driving your own traffic to your shop. Stan (Stan Store) is a paid link-in-bio storefront for digital products and services — no website needed, but it is a subscription, so it only makes sense once sales exist (check current pricing). Whichever you use, Pinterest's rules still apply: original pin creative, a title and description that match the listing, and plain honesty that the product is yours. We built a digital product ourselves — a 16-sheet Excel workbook — and the [digital products guide](/guides/sell-digital-products-pinterest/) documents the process, including that ours is built but not yet launched, so there are no sales figures to show you."),
        ]),
        ("Route 3: send the click to YouTube", [
            ("p", "Pins can link to YouTube videos, and any money then comes from YouTube's monetisation rules, not Pinterest's — check YouTube's current Partner Program requirements before planning around them. This is a traffic route, not a Pinterest income program. We cross-post our video pins as YouTube Shorts and pin our content back; the [YouTube creators guide](/guides/pinterest-for-youtube-creators/) shares our real numbers, including the day Google followed a Short's link and indexed this site's SEO guide. The requirement is the same as every route: videos worth the click, matched to searches."),
        ]),
        ("Route 4: services and brand partnerships", [
            ("p", "A pin can point to a service, portfolio or booking page — one page is enough; it does not have to be a blog. Businesses pay for done-for-you Pinterest work (keyword research, pin design, scheduling, reporting), and your own account is the portfolio, which is why this route needs the least traffic of all. Brand partnerships work the same way: Pinterest provides the paid partnership label and requires clear disclosure (#ad or the label), and the payment is arranged with the brand directly — Pinterest does not facilitate payment for partnerships, product tagging or affiliate links. Honest trade-off: services sell your time, not passive income."),
        ]),
        ("Link-in-bio pages: useful hub, wrong middleman", [
            ("p", "Linktree-style pages give you one link listing all your destinations, and as a profile hub for your own products, services and videos they are fine. As a middleman for affiliate pins they are the wrong tool: Pinterest's affiliate guidance is to link directly to the shop's product detail page, and some shortener services are not supported at all — links that redirect or look spammy can be blocked. A link hub is also not a website: it gives you no Google SEO asset, no claimed-domain analytics, and no ownership. Use it to gather your own links; keep affiliate pins direct."),
        ]),
        ("No-blog vs blog: the honest comparison", [
            ("table", ["", "No blog (this page)", "Your own website/blog"],
                [
                    ["Setup", "Program approval + listings; no hosting or writing", "Site build + articles before anything earns"],
                    ["Control", "Rented destinations — listings and rules can change under you", "You own the pages, links and disclosure placement"],
                    ["Google SEO", "None — Pinterest search only", "Articles can rank on Google as well as Pinterest"],
                    ["Measurement", "Pin-level analytics for your own pins", "Claimed-domain analytics across all pins to your site"],
                    ["Amazon Associates", "Only via Influencer Program + Storefront linking", "The compliant standard route: pins → your pages → links"],
                    ["AdSense", "Not possible — needs your own site", "Possible once content passes review"],
                    ["Platform risk", "Total: one rule change can close the route", "Spread: your site survives any single platform"],
                ]),
            ("p", "Our own choice was to build the website — for the claimed-domain analytics, the Google SEO asset, the Amazon-safe route and the AdSense option — while still running no-blog affiliate pins on WEXON. The two models coexist fine. If you have no site and no wish to build one, the routes above are legitimate starting points; if you want an asset you own, start with the [traffic guide](/guides/start-a-blog-pinterest-traffic/). Either way, pick one route and give it a consistent 90 days."),
        ]),
        ("What doesn't change without a blog", [
            ("p", "Every route on this page is downstream of the same chain: a niche with real searches ([Trends research](/guides/pinterest-trends-niche-research/)), keyword-first pins ([SEO guide](/guides/pinterest-seo-guide/) and the [checklist](/guides/pinterest-seo-checklist/)), fresh pins on a rhythm you keep ([pin strategy](/guides/pinterest-pin-strategy/)), and monthly judgement on outbound clicks, not impressions ([which pins get clicks](/guides/which-pins-get-clicks/)). Our own account's first month produced 9 outbound clicks — proof the chain works, and a reminder that no destination, blog or not, pays at zero clicks. There are no income figures on this page because we have none to publish, and invented ones would be exactly the hype this site exists to avoid."),
        ]),
    ],
    faqs=[
        ("Do I need a blog to make money on Pinterest?", "No. Pins can link straight to affiliate product pages, your marketplace listings, YouTube videos or a service page. You still need program approval, disclosure, and traffic — the blog is optional, the work is not."),
        ("Can I put Amazon affiliate links directly on my pins?", "Pinterest allows affiliate links in general, but Amazon Associates' accepted social networks list does not include Pinterest, so direct links risk your Associates account. Use the Amazon Influencer Program with Storefront linking, or send pins to your own pages that carry the links — see the [Amazon guide](/guides/amazon-associates-pinterest/)."),
        ("Does Pinterest pay creators for views?", "No. Creator Rewards ended on 30 November 2022 and no per-view or revenue-share program replaced it. Pinterest's selective Inclusion Fund is a one-off grant for chosen creators (its 2026 applications closed on 4 August 2026), not an income route."),
        ("Can I use Linktree or Stan as my pin destination?", "For your own products and services, yes — that is what they are for. For affiliate pins, Pinterest's guidance is to link directly to the product detail page, and some shorteners are unsupported, so keep affiliate pins direct and use the hub in your profile instead."),
        ("Which no-blog route is cheapest to start?", "Direct affiliate links need no product and no storefront fees — only program approval and disclosure. Your own products need a product; services need a demonstrable skill. All three need outbound clicks before they pay anything."),
    ],
    key_takeaways=[
        "No blog needed: pins can link straight to affiliate products, marketplace listings, YouTube or a service page.",
        "Pinterest pays $0 per view — Creator Rewards ended in November 2022. The destination pays, never Pinterest.",
        "Direct affiliate links are allowed with clear disclosure — but Amazon Associates does not list Pinterest; use Influencer/Storefront linking or your own pages.",
        "Without a website you rent every destination: no Google SEO asset, no claimed-domain analytics, no AdSense.",
        "Traffic still comes first. No route on this page pays at zero outbound clicks.",
    ],
    sources=[
        ("Pinterest Commercial and Branded Content Guidelines", "https://policy.pinterest.com/en/commercial-and-branded-content-guidelines"),
        ("Pinterest Create: Getting started with affiliate links", "https://create.pinterest.com/en-ph/blog/affiliate-marketing-link-basics/"),
        ("Pinterest Help: Connect Amazon and Pinterest", "https://help.pinterest.com/en/business/article/connect-amazon-and-pinterest"),
        ("Amazon Associates Application Review Process", "https://affiliate-program.amazon.com/help/node/topic/G8TW5AE9XL2VX9VM?pf_rd_p=22197818-8f80-48ce-8862-6f691c22539c&ref_=amb_link_0SCmvU4qQnOltlh4q-t01g_5&pf_rd_r=R7DEJY781RW2A26PBDVF"),
        ("Amazon Influencer Program (Amazon newsroom)", "https://www.aboutamazon.com/news/retail/how-amazon-influencer-program-works"),
        ("Etsy Help: How to Promote Your Etsy Shop", "https://help.etsy.com/hc/en-gb/articles/360035903014-How-to-Promote-Your-Etsy-Shop"),
        ("FTC Endorsement Guides", "https://www.ftc.gov/influencers"),
    ],
))

GUIDES.append(G(
    "pinterest-affiliate-disclosure",
    "pinterest-earning",
    "Pinterest Affiliate Disclosure: Rules, Wording and Placement",
    "Pinterest Affiliate Disclosure: Rules & Wording",
    "Pinterest affiliate disclosure rules in plain English: when you must disclose, the exact wording that works, where it goes on a pin, and what fails — from FTC and Pinterest sources.",
    "If a pin can earn you money, the reader has to know before they click. Here are the disclosure rules from the FTC and Pinterest, the wording that passes, and where it belongs on a pin.",
    9,
    [
        ("Quick answer: if money could change hands, say so on the pin", [
            ("p", "Disclosure is required whenever you have a connection to what you recommend that your audience would not expect and that could affect how they judge the recommendation — an affiliate commission, a payment, a free or discounted product, or a paid partnership. The US Federal Trade Commission (FTC) calls this a 'material connection', and its guidance is explicit that pins count as endorsements. Pinterest's own Commercial and Branded Content Guidelines say the same thing from the platform side: be transparent about the commercial nature of your content, and paid partnerships must include a clear disclosure such as #ad or Pinterest's paid partnership label. The disclosure goes with the endorsement itself — on the pin, where people see it before they click — in plain words like 'I earn a commission if you buy through this link.' This page explains the rules across programs; the [affiliate marketing guide](/guides/pinterest-affiliate-marketing-guide/) covers the method, and the [Amazon guide](/guides/amazon-associates-pinterest/) covers Amazon's program rules. This page is general information, not legal advice — the official sources linked below are the authority, and rules change."),
        ]),
        ("When disclosure is required", [
            ("p", "The FTC's test is whether a significant minority of your audience would evaluate your recommendation differently if they knew about the connection. If yes, disclose. In practice, on Pinterest that means:"),
            ("ul", [
                "Affiliate links: you earn a commission if someone buys through your link — the classic case, and the one most pins involve.",
                "Paid partnerships: a brand paid or otherwise incentivised you to create or save the content.",
                "Free or discounted products: a brand sent you something to review or feature — disclose even if they did not ask you to post about that specific product.",
                "Other perks and relationships: discounts, contest entries, early access, employment, or a family/personal connection to the brand.",
                "Your own products: if the pin promotes something you sell, say so plainly — readers should not have to guess that the recommendation and the shop are the same person.",
            ]),
            ("p", "Two common misunderstandings the FTC addresses directly: disclose even if you believe your opinion is unbiased, and do not assume your followers already know. If you bought a product yourself and have no brand relationship, no disclosure is needed — the rule is about connections, not about mentioning products."),
        ]),
        ("The standard: clear and conspicuous", [
            ("p", "The FTC's Endorsement Guides (revised 2023) define 'clearly and conspicuously' as difficult to miss — easily noticeable — and easily understandable by ordinary consumers. Three practical consequences follow. First, placement: the disclosure sits with the endorsement message itself, not only on a profile or About page, not at the end where it needs a MORE click to be seen, and not mixed into a group of hashtags. Second, medium: a visual endorsement needs a visual disclosure, an audible one needs an audible disclosure, and if your endorsement is both, disclose both ways. Third, language: simple, unambiguous words — 'advertisement', 'ad', 'sponsored', or a plain sentence — not vague shorthand like 'sp', 'spon', 'collab', or a stand-alone 'thanks' or 'ambassador'. The disclosure should also be in the same language as the endorsement."),
        ]),
        ("Where it goes on a pin", [
            ("img", "/assets/img/disclosure-places.svg", "Diagram of where affiliate disclosure belongs: on the pin itself before the click, at the top of the page, in your own clear words, every time.", "Disclosure placement that passes: visible before the click, in plain words, on every pin and page that can earn you money."),
            ("ol", [
                "Pin description, early: the first or second sentence, before the reader has to expand anything. The FTC's guiding principle is that the closer the disclosure is to the recommendation, the better — a disclosure separated from the link may never be connected to it.",
                "On the image, when the image itself is the endorsement: if your pin creative recommends the product, superimpose the disclosure on the image so it is readable at the size people actually see.",
                "Paid partnership label, for brand partnerships: Pinterest's tool (applied in the app under advanced settings when you create the pin) tags one brand partner, who approves or declines the tag. It cannot be added after publishing. Pinterest's guidelines treat #ad and the label as alternative clear disclosures for partnerships — but the FTC warns not to assume a platform's disclosure tool is good enough on its own, so use the label in addition to your own words, not instead of them.",
                "Landing page, near the links: if the pin sends people to your own page, that page needs its own disclosure where readers will see it before acting on the links — a disclosure only in a footer or on a separate page is easy to miss. Our own site keeps a standing [affiliate disclosure page](/affiliate-disclosure/) as an example, but the point-of-link disclosure still does the real work.",
                "Video pins, inside the video: the FTC says the disclosure belongs in the video itself, not only in the description uploaded with it, and viewers are more likely to notice it when it is both spoken and shown on screen — some watch without sound, others miss superimposed text.",
            ]),
        ]),
        ("Wording that works — and wording that doesn't", [
            ("p", "The FTC gives the model sentence for affiliates: 'I get commissions for purchases made through links in this post.' Adapted for a pin: 'Affiliate link — I earn a commission if you buy through this pin, at no extra cost to you.' The FTC also says 'paid link' placed right next to an affiliate link should be adequate. What does not work, per the FTC's own Q&A:"),
            ("ul", [
                "'Affiliate link' by itself: consumers might not understand it means you are paid for purchases through the link.",
                "'Commissionable link': probably not a clear disclosure.",
                "A 'buy now' button with no words: not adequate.",
                "Vague hashtags and shorthand: #partner, #ambassador, #collab, 'sp', 'spon', or a lone 'thanks' — ambiguous, and ambiguous fails.",
                "A disclosure buried in a hashtag stack, after the fold, or only on your profile page: likely to be missed, which is the definition of failing the standard.",
            ]),
            ("p", "Amazon adds its own layer: the Associates Operating Agreement requires you to clearly and prominently state 'As an Amazon Associate I earn from qualifying purchases' on your site or other authorised locations. That sentence is Amazon's requirement on top of the FTC standard, not a replacement for pin-level disclosure — the [Amazon guide](/guides/amazon-associates-pinterest/) covers the full Amazon workflow."),
        ]),
        ("What Pinterest adds on top", [
            ("p", "Pinterest's Commercial and Branded Content Guidelines (last updated April 2025) require affiliates to follow the paid partnership guidelines: comply with applicable advertising laws, include a clear disclosure of the commercial nature of the content, operate generally one authentic account, keep affiliate content original and adding unique value, and be transparent about your links and how they behave — some shortener services are not supported, and a blocked link can be edited. Creating affiliate pins repetitively or in large volumes is treated as spam. If you reside in the European Economic Area, Pinterest additionally requires commercial content to include a clear disclosure of its commercial purpose using whatever functionality Pinterest makes available, such as a hashtag or label. Other countries have their own advertising regulators and rules — check the guidance that applies where you live and where your audience is; this page describes the US FTC position and Pinterest's platform rules."),
        ]),
        ("Our own practice", [
            ("p", "We run affiliate video pins ourselves: our WEXON account (@wexontech) publishes AliExpress affiliate video pins in a gadget niche, with the affiliate relationship disclosed in every video — the same standard described above, applied to our own content. This website carries a standing [affiliate disclosure](/affiliate-disclosure/) explaining how the site earns, and guides that mention programs link to the programs' official pages so readers can check current terms. We publish no income figures, because we have none to publish — disclosure is about honesty before the click, not about results after it. The [no-blog routes guide](/guides/make-money-on-pinterest-without-a-blog/) shows where disclosure sits when the pin links straight to a product instead of to your own page."),
        ]),
        ("A pre-publish disclosure checklist", [
            ("ol", [
                "Is there a material connection (commission, payment, free product, partnership, own product)? If yes, disclosure is required — no exceptions for 'my opinion is honest anyway'.",
                "Is the disclosure on the pin itself, early in the description, in plain words an ordinary reader understands?",
                "If the image or video is the endorsement, is the disclosure on the image / inside the video (spoken and shown for video)?",
                "For a brand partnership, is the paid partnership label applied at creation — plus your own words?",
                "Does the landing page carry its own disclosure before the links — and, for Amazon, the required Associates sentence?",
                "Have you avoided the failures: hashtag stacks, vague terms, profile-only or footer-only disclosure, disclosure separated from the link?",
            ]),
            ("p", "Run it on every pin, not once per account: the FTC's position is that each new endorsement without a disclosure could mislead viewers who never saw your earlier posts. Disclosure is per-pin hygiene, like the rest of the [SEO checklist](/guides/pinterest-seo-checklist/)."),
        ]),
    ],
    faqs=[
        ("Do I have to disclose affiliate links on Pinterest?", "Yes. An affiliate commission is a material connection under the FTC's Endorsement Guides, and pins count as endorsements. Pinterest's guidelines also require transparency about the commercial nature of your content. Disclose on the pin itself, in plain words, before the click."),
        ("Is #ad enough on a pin?", "#ad is an accepted disclosure term, and Pinterest lists it as a clear disclosure for paid partnerships. But placement still matters: it must be hard to miss — early, not buried in a hashtag stack — and for affiliate links a plain sentence ('I earn a commission if you buy through this link') is clearer than a hashtag alone. Don't rely on a platform tool by itself."),
        ("Does the paid partnership label replace my own disclosure?", "No. Pinterest's label is designed for brand partnerships (one tagged brand, applied at creation, brand approves the tag). The FTC explicitly warns not to assume a platform's disclosure tool is good enough — use it in addition to your own clear disclosure, not instead of it."),
        ("What if the brand only sent me a free product?", "Disclose it. Free or discounted products and other perks are material connections even if the brand didn't ask you to post about that product. The FTC's example wording is simple: 'Thanks to [brand] for the free product' — placed where it's hard to miss."),
        ("Do these rules apply outside the US?", "This page describes the US FTC position and Pinterest's platform rules. The FTC notes US law can apply to posts from abroad if they foreseeably affect US consumers, and other countries have their own regulators. Pinterest requires EEA creators to use its disclosure functionality. Check the guidance for your country — this page is general information, not legal advice."),
    ],
    key_takeaways=[
        "Commission, payment, free product or partnership = material connection = disclose, on the pin, before the click.",
        "Standard: difficult to miss and easily understood — early in the description, plain words, same medium as the endorsement.",
        "'I earn a commission if you buy through this link' works; 'affiliate link' alone, 'commissionable link', #partner and buried hashtags do not.",
        "Paid partnership label supplements your own disclosure; it does not replace it. Amazon adds its own required sentence.",
        "Per pin, every pin — a profile or footer disclosure alone is not enough. General information, not legal advice.",
    ],
    sources=[
        ("FTC Disclosures 101 for Social Media Influencers", "https://www.ftc.gov/influencers"),
        ("FTC's Endorsement Guides: What People Are Asking", "https://www.ftc.gov/tips-advice/business-center/guidance/ftcs-endorsement-guides-what-people-are-asking"),
        ("Pinterest Commercial and Branded Content Guidelines", "https://policy.pinterest.com/en/commercial-and-branded-content-guidelines"),
        ("Pinterest Help: Paid partnerships for creators", "https://help.pinterest.com/business/article/paid-partnerships-for-creators"),
        ("Amazon Associates Operating Agreement", "https://affiliate-program.amazon.com/help/operating/agreement/"),
        ("FTC — .com Disclosures: four key points (summary)", "https://www.ftc.gov/business-guidance/blog/2013/03/ftc-reboots-com-disclosures-four-key-points-one-possible-way-bypass-issue-altogether"),
    ],
))

GUIDES.append(G(
    "pinterest-board-strategy",
    "pinterest-growth",
    "Pinterest Board Strategy for Beginners: Boards That Get Found",
    "Pinterest Board Strategy for Beginners",
    "Pinterest board strategy for beginners: how many boards to start, naming for search, sections vs boards, and the quarterly tidy — from our real account.",
    "Boards are shelves with search labels. Start with a few focused boards named the way people search, save every new pin to its most relevant board first, and tidy quarterly. Here is the setup behind our own account.",
    9,
    [
        ("Quick answer: a few sharp boards, named for searches", [
            ("p", "Board strategy for a beginner is simple: start with three to five public boards, each named with the words people actually type into Pinterest search, each covering one clear topic. Save every new pin to its single most relevant board first. Add a board only when a topic has enough pins to fill it, and use sections — named groups inside a board — for sub-topics instead of spawning near-duplicate boards. That is the whole system. The rest of this guide is the detail: how many is enough, the naming formula, descriptions, sections versus separate boards, covers, private and group boards, what to do with old or off-topic boards, and the quarterly tidy that keeps it all honest. The keyword system behind board names is taught in the [Pinterest SEO guide](/guides/pinterest-seo-guide/); the publishing rhythm that fills the boards is in [pin strategy](/guides/pinterest-pin-strategy/). This page owns the board architecture decisions themselves."),
        ]),
        ("What a board actually does (and what it doesn't)", [
            ("p", "A board is a themed collection of pins on your profile. Pinterest's own description is plain: boards are where you save, collect and organise your pins so people can browse your profile and explore your ideas. For a growing account, a board does three useful things. First, it gives Pinterest context: a pin saved to a board named for a search sits inside a labelled topic, which supports relevance. Second, it gives visitors a browsable shelf: someone who opens one pin can see the rest of that topic in one place. Third, it organises your own thinking: one board per topic forces one clear promise per pin. What a board does not do is rank pins by itself. A perfectly named board full of weak pins still underperforms; boards support the keyword and freshness work, they don't replace it. Judge boards by the same funnel as everything else — impressions, pin clicks, outbound clicks — in [Analytics](/guides/pinterest-analytics-explained/)."),
        ]),
        ("How many boards to start with", [
            ("img", "/assets/img/board-structure.svg", "Diagram of a beginner board structure: main topic board, biggest sub-topics, sections inside boards, the first-save rule, quarterly audit, and never 30 vague boards.", "A beginner board structure. Start with 3–5 search-named boards; add only when a topic has its own searches and pins ready."),
            ("p", "Start with three to five. That is enough to cover your niche's main topics without splitting your early pins so thin that every board looks empty. A practical starter set for most beginners: one board for your main topic, one or two for its biggest sub-topics, and one for the beginner/how-to angle of the niche if that is a distinct search. Add a new board when two things are true: the topic matches its own searches, and you already have (or are about to publish) several pins for it. A board created 'for later' earns nothing while it sits empty — our own account has an empty 'digital product' board, and the honest lesson is that it contributes zero until pins exist. Pinterest's developer documentation puts the storage cap at 2,000 boards per account; that is a limit, not a target, and no beginner needs anywhere near it. Fewer, fuller boards beat many thin ones, because each board's pins reinforce one topic instead of scattering it."),
            ("table", ["Your stage", "Boards", "Rule"],
                [
                    ["Brand new account", "3–5 public boards", "One clear topic each, named for searches"],
                    ["First 30–90 days", "Add only when a topic earns pins", "New board needs its own searches + several pins ready"],
                    ["Established topics", "Split or section by sub-topic", "Sections first; separate board when sub-topic has its own demand"],
                    ["Any stage", "Never 30 vague boards", "Near-duplicates compete with each other and look unfocused"],
                ]),
        ]),
        ("The naming formula: name boards the way people search", [
            ("p", "Name each board with a search phrase: the words a stranger would type. 'Pinterest SEO Tips', 'Small Kitchen Gadgets', 'Beginner Home Workouts' — specific, plain, searchable. Avoid cute, personal or brand-only names ('My Faves', 'Stuff I Love', your shop name alone): Pinterest cannot match a pin to a search through a name that contains no searchable words. The formula is: [topic people search] + [specific angle if needed]. One board, one phrase family — if two board names could swap pins without anyone noticing, they are one board. Find the phrases with the free methods in the [keyword research guide](/guides/pinterest-keyword-research/) — autocomplete and Trends show the exact wording people use. Renaming is allowed and easy: Pinterest's Edit board screen lets you change the name and description at any time, so an early mistake is fixable in a minute. Our own product board is simply called 'Gadget' — short, but it matches how people search for the products on it, which is why it works."),
        ]),
        ("Board descriptions: one or two honest sentences", [
            ("p", "Write a short description for every board: one or two natural sentences naming the topic and who it helps, using the same phrase family as the name plus close relatives. Example shape: 'Pinterest SEO tips for beginners: keyword-first pin titles, board names and fresh-pin routines that get pins found in search.' Descriptions support matching for longer, specific searches and tell a profile visitor in seconds whether the board is for them. Keep them readable — a description is not a keyword dump, and stuffing it reads as spam to humans even where it might fool a matcher. Descriptions are edited in the same Edit board screen as the name, so improving one costs nothing. If a board has no description, that is the first fix in your next tidy."),
        ]),
        ("The first-save rule: one pin, one home board", [
            ("p", "Save every new pin to its single most relevant board first. That first save is the strongest topical signal you control: it tells Pinterest which topic the pin belongs to before any engagement data exists. A pin about Pinterest SEO belongs on your SEO board, not on a general 'marketing' board and not on whichever board you saved to last. Practical consequences: decide the home board while writing the pin's title (one phrase per pin, per the [SEO guide](/guides/pinterest-seo-guide/)); if no board fits, that is evidence either for a new board (topic has its own searches) or against the pin (off-topic for your account). Saving the same pin to additional boards later is possible, but the first save should always be the best match — and identical re-saves are not a growth strategy, because fresh pins are what earn distribution (see [pin strategy](/guides/pinterest-pin-strategy/))."),
        ]),
        ("Sections vs separate boards", [
            ("p", "Sections are named groups inside one board — sub-shelves on the same shelf. Pinterest's own example: a 'Birthday party' board with 'Decorations' and 'Party games' sections. Use a section when the sub-topic clearly belongs to the board's topic and helps visitors browse, but does not yet have its own distinct searches or enough pins to stand alone. Use a separate board when the sub-topic matches different searches than the parent topic, or when you are publishing to it regularly and it would swamp the parent board. A simple test: if you would write a different board name and description for it — different search phrase, different promise — it wants its own board; if the name would just be the parent topic plus a detail, it is a section. Sections can be merged back together later, and boards can be merged too, so this decision is reversible; start with sections and promote the winners."),
            ("table", ["Situation", "Use", "Why"],
                [
                    ["Sub-topic of an existing board, few pins", "Section", "Keeps the board focused while you test demand"],
                    ["Topic with its own searches, pins ready", "Separate board", "Own name + description = own matching surface"],
                    ["Seasonal angle of a main topic", "Section (or board, if it recurs yearly)", "Sections keep seasonal pins findable without clutter"],
                    ["Two boards that keep swapping pins", "Merge into one", "Near-duplicates split relevance; merge keeps all pins"],
                ]),
        ]),
        ("Board covers and header images", [
            ("p", "Pinterest lets you edit how a board looks on your profile: the board cover is the largest image shown when someone views the board from your profile, and a header image sits at the top of the board itself (you need at least one pin saved to the board before you can add a header image). For a beginner, this is polish, not strategy — but cheap polish. Choose a cover pin that represents the board's topic clearly and reads well small; a visitor scanning your profile decides in seconds which shelf to open. Do not spend an afternoon on covers before your boards have pins worth covering: names, descriptions and the first-save habit matter more. Revisit covers in the quarterly tidy, once each board has a proven pin to feature."),
        ]),
        ("Public, private (secret) and group boards", [
            ("p", "Pinterest boards come in three flavours, per its Help pages. Public boards are visible on your profile and in search — your growth boards should be public. Private boards (Pinterest also calls them secret boards) are visible only to you and anyone you invite; the toggle is set when you create the board or later in Edit board, and it is reversible. Private boards are for planning — drafts, personal collections, ideas not ready to publish — and pins saved there are not doing public distribution work, so never park your growth content on one by accident. Group boards are boards with collaborators: you invite people to one of your boards, and as owner you manage the settings and what collaborators can do (add, move and delete pins and sections, comment and react, depending on the access you grant). Group boards can be public or private. For beginners they are optional: they can add reach when a board is active and on-topic, but rules and features change, so check Pinterest's current group-board Help page before joining or starting one, and judge any group board by whether its pins actually earn outbound clicks — not by its member count. Our account currently grows on its own public boards; that is a legitimate starting point."),
        ]),
        ("Off-topic and old boards: rename, archive, merge or delete", [
            ("p", "Every growing account accumulates boards that no longer fit. Pinterest gives you four tools, and they do very different things — pick by what should happen to the pins. Rename when the board's topic is right but the name doesn't read like a search (Edit board, one minute). Archive when the board is off-topic now but you might want the pins later: archived boards disappear from your public profile, you cannot save new pins to them, and you can unarchive at any time. Merge when two boards cover the same topic: merging moves every pin into the board you keep and deletes the other — note that the merged board's followers do not transfer, and undoing a merge means moving pins back one by one. Delete only when you want the board and its pins gone: deleting a board deletes all the pins on it too, with a seven-day window to restore from Recently deleted (desktop or Android; business accounts restore on desktop). The safe order for a beginner: rename first, archive second, merge duplicates, delete last — and never delete a board whose pins you have not checked, because pins that look dead sometimes earn their first clicks weeks later."),
        ]),
        ("The quarterly board audit", [
            ("ol", [
                "List every public board. For each: does the name read like a search? If not, rename it now.",
                "Check every board has a one-or-two-sentence description with the topic's phrase family. Fill the gaps.",
                "Look for near-duplicates — two boards whose pins could swap. Merge them into the stronger name.",
                "Archive boards that are off-topic for your current niche but hold pins you may reuse. Delete only boards whose pins you have inspected and truly don't want.",
                "Promote winning sections: any section with its own searches and a steady pin supply becomes its own board; merge sections that stayed empty.",
                "Refresh covers: feature each board's clearest, best-performing pin.",
                "Record the board list with the date, so next quarter's audit compares like with like — the same monthly discipline as the [analytics review](/guides/pinterest-analytics-explained/).",
            ]),
            ("p", "Fifteen minutes a quarter is enough. Boards drift quietly — a renamed topic here, an abandoned board there — and the audit is what stops drift becoming clutter. The full pre-publish version of these checks sits inside the [Pinterest SEO checklist](/guides/pinterest-seo-checklist/)."),
        ]),
        ("Our boards, honestly", [
            ("p", "Our @wexontech account runs a small set of boards, and the structure is the lesson. 'Tool and website' holds the pins that point to this website — one board, one destination family, named for the topic people search. 'Gadget' holds product pins in a gadget niche; the name is one plain word because that is the search. 'digital product' exists and is empty — it earns nothing, and we say so because an empty board is the most common beginner board mistake: creating the shelf before having anything to put on it. Account-wide, those boards together produced 10,637 impressions in the 30 days from 30 October to 29 November 2026 (whole account, all boards — the dated record is on [Our Pinterest Results](/guides/our-pinterest-results/)). We do not publish a board-by-board split, so we won't invent one here; the honest claim is narrower: a few focused, search-named boards were enough to grow from near zero, and no board magic was involved — keywords, fresh pins and time did the work, with boards keeping the topics clean."),
        ]),
    ],
    faqs=[
        ("How many boards should a beginner have on Pinterest?", "Three to five focused public boards is the right start — one clear topic each. Add a board only when a topic has its own searches and several pins ready. Pinterest's storage cap is 2,000 boards per account, but that is a limit, not a goal."),
        ("Can I rename a Pinterest board later?", "Yes. Open the board, choose Edit board, and change the name or description at any time. Renaming a board to match how people search is the cheapest board fix there is."),
        ("Should I delete old boards that get no traffic?", "Usually not first. Rename if the topic fits, archive if it is off-topic but the pins might be reused, merge near-duplicates. Delete only when you want the pins gone too — deleting a board deletes its pins, with seven days to restore."),
        ("Do group boards help beginners grow?", "They can, when the board is active and strictly on-topic, but they are optional. As owner you control collaborators and settings; as a contributor you are a guest. Check Pinterest's current group-board rules, and judge by outbound clicks, not member counts."),
        ("Do board names affect Pinterest search?", "Board names and descriptions are part of the text Pinterest can match against searches, so naming boards for searches supports relevance — it is not a guarantee of ranking. Titles, freshness and engagement still decide most of the outcome."),
    ],
    key_takeaways=[
        "Start with 3–5 public boards, one clear topic each, named with search phrases.",
        "Save every new pin to its most relevant board first — that first save is your strongest topical signal.",
        "Sections for sub-topics; separate boards only when a topic has its own searches and pins.",
        "Old boards: rename, archive, merge — delete last, because deleting a board deletes its pins (7-day restore).",
        "Audit boards quarterly for 15 minutes: names, descriptions, duplicates, covers.",
    ],
    sources=[
        ("Pinterest Help: Create a board", "https://help.pinterest.com/en/article/create-a-board"),
        ("Pinterest Help: Edit a board", "https://help.pinterest.com/en-gb/article/edit-a-board"),
        ("Pinterest Help: Archive or delete a board", "https://help.pinterest.com/en/article/archive-or-delete-a-board"),
        ("Pinterest Help: Merge boards and sections", "https://help.pinterest.com/en/article/merge-boards-and-sections"),
        ("Pinterest Help: Create and manage group boards", "https://help.pinterest.com/en/article/group-boards"),
        ("Pinterest Help: Private boards", "https://help.pinterest.com/en/article/secret-boards"),
        ("Pinterest Business", "https://business.pinterest.com/"),
    ],
))

GUIDES.append(G(
    "pinterest-account-suspended",
    "pinterest-growth",
    "Pinterest Account Suspended: Why It Happens and How to Appeal",
    "Pinterest Account Suspended: What to Do",
    "Pinterest account suspended or deactivated? Diagnose what actually happened, use the official appeal routes, and fix the root cause — from Pinterest's own pages.",
    "A suspension shows up at login, not in your analytics. Here is how to tell suspension from a login block, the appeal routes Pinterest actually names, and the spam rules behind most of it.",
    9,
    [
        ("Quick answer: read the notice, then appeal once — properly", [
            ("p", "If your Pinterest account is suspended, you will know at login: Pinterest's Help Center says a deactivated account shows a deactivation notice when you try to log in, and its login help says a suspended account shows an error message. Pinterest uses both words — the Help article is titled 'Account deactivation', the login article says 'We've suspended your account' — for the same situation: you cannot get in, and your pins and boards are no longer available. The fix runs through Pinterest's own appeal routes only: the one-click appeal link in the enforcement notice email, the Help Center, or in-product. Pinterest publishes no appeal timeline — its Help page says only that once you send a request, it will take a look and get back to you — so any page promising your account back in a set number of hours is guessing. One honest note before the detail: our own account has never been suspended, so this guide is built from Pinterest's published rules, not from recovery experience. Where Pinterest does not publish a number, we say so. Prevention — the mistakes that stall accounts without any policy action — is covered in [12 Pinterest mistakes beginners make](/guides/pinterest-mistakes-to-avoid/); this page covers suspension and the appeal itself."),
        ]),
        ("First, diagnose: suspended, limited, or just locked out?", [
            ("p", "Half the panic around 'suspension' is a different problem wearing the same clothes. Pinterest's own Help pages describe several distinct states, and each has a different fix. Work down this list before you appeal anything."),
            ("table", ["What you see", "What it actually is", "What to do"],
                [
                    ["Error or deactivation notice at login; pins and boards gone", "Account suspended / deactivated for a Community Guidelines violation", "Appeal via the enforcement email link, Help Center, or in-product (below)"],
                    ["You can log in, but content is missing from search and home feed", "Limited distribution: content stays accessible but is not featured in discovery surfaces", "Check the Reports and violations center; appeal the restriction there"],
                    ["Blocked from logging in or saving pins after lots of repeated actions", "Rate limit block: a temporary automatic block for repeated actions in a short period", "Wait a few minutes; Pinterest says most limits are removed automatically within 24 hours"],
                    ["Login blocked, or can't save a Pin, 'suspicious activity' error", "Anti-spam limit on your IP address or area", "Wait thirty minutes before trying again; most limits are removed automatically"],
                    ["Logged out everywhere, password reset by Pinterest, email about strange activity", "Account protection: Pinterest reset your password after noticing strange activity", "Reset your password and log back in — this is security, not a suspension"],
                    ["Pins or boards missing, account looks empty or different", "You may be in a second account created by accident (common after a new phone)", "Log out and search for your original account to log back in"],
                    ["Impressions low, but login and pins are fine", "Not a suspension — ordinary low distribution", "See [why pins get no views](/guides/why-pins-get-no-views/) and the shadowban section of the [mistakes guide](/guides/pinterest-mistakes-to-avoid/)"],
                ]),
            ("p", "The dividing line is simple: a suspension is an account state you meet at the login screen. Low impressions, slow distribution and missing search placement are content problems — frustrating, but fixable with the boring work in the [growth roadmap](/guides/how-to-grow-on-pinterest/), and not something an appeal will change."),
        ]),
        ("Why Pinterest suspends accounts", [
            ("p", "Pinterest's Account deactivation article names four areas: Pinner Safety (for example hateful speech, pornography, graphic imagery and misinformation), account security (including impersonation and third-party logins), spam, and intellectual property. Deactivation can follow a single violation or repeat violations, and Pinterest says it finds them through both automated processes and human review. The Terms of Service put it in legal words: Pinterest may terminate or suspend your right to access or use Pinterest for any violation of the Terms, will provide written notice where appropriate, and you may appeal a decision you think was made in error. For anyone growing an account for traffic or income, the relevant area is almost always spam — so here is what Pinterest's Community Guidelines actually list under Spam."),
            ("ul", [
                "Automation Pinterest has not explicitly approved, including unauthorized services that automatically perform actions on your behalf. Approved partner tools are listed on Pinterest's Partners website.",
                "Accounts that aren't authentic, accounts created en masse, or new accounts created for the purpose of violating the guidelines.",
                "Content that is repetitive, deceptive, or irrelevant in an attempt to make money — and, in general, making money from Pinners or their traffic in ways that are misleading, detract from the experience, or don't add value.",
                "Links to websites that are unsafe, deceptive, untrustworthy, unoriginal, or that facilitate or encourage spam. Websites should have original content that adds unique value.",
                "Repeated, unsolicited messages, especially commercial or deceptive ones; repetitive or irrelevant comments.",
                "Operating multiple accounts or coordinating with other people to manipulate the platform.",
                "Unscrupulous tactics to improperly influence distribution, clicks or other metrics: buying or selling engagement, 'stuffing' irrelevant keywords, generating inauthentic traffic, or redirecting existing Pins to new destinations.",
                "Evading the anti-spam systems — for example using redirection to link to a site not permitted on Pinterest. Links should follow a 'no surprises' principle: Pinners should be able to anticipate where a link takes them. Links with excessive or deceptive redirection, and shortener services abused for spam, may be blocked.",
            ]),
            ("p", "Affiliate pinning has its own layer in the same guidelines: follow the paid partnership rules (clear disclosure of the commercial nature of your content), operate generally one authentic account, keep affiliate content original and adding unique value, be transparent about your links, and do not create affiliate Pins repetitively or in large volumes. Pinterest states plainly that it may remove, limit or block the distribution of content or accounts that violate the Affiliate Guidelines. The full disclosure mechanics are in the [affiliate disclosure guide](/guides/pinterest-affiliate-disclosure/). Two numbers Pinterest does not publish: how many violations trigger a deactivation, and a 'safe' number of pins per day. The rules are written about behaviour — repetitive, deceptive, automated, manipulative — not about counts. A page that gives you a strike count or a magic daily pin limit is inventing it."),
        ]),
        ("How to appeal: the routes Pinterest actually names", [
            ("img", "/assets/img/appeal-steps.svg", "Flow diagram of the Pinterest suspension appeal path: read the notice, check the Reports and violations centre, appeal within 6 months once per decision, do not create a replacement account, wait for the decision.", "The official appeal path. One appeal per decision, within 6 months — and no published response timeline, whatever anyone promises you."),
            ("p", "Pinterest's Enforcement page names three appeal routes: in-product, via the Help Center, or by clicking the one-click appeal link in an enforcement notice email Pinterest sent you. The Account deactivation article says the same thing more briefly: if you think Pinterest shouldn't have deactivated your account, get in touch — once you send a request, Pinterest will take a look at it and get back to you. Pinterest reviews appeal requests and updates its decision if it determines it made a mistake, or in some cases to give people another chance to abide by the rules. Copyright and intellectual property appeals run separately under Pinterest's Copyright policy (including DMCA counter-notices where applicable), so an IP deactivation does not go through the general route."),
            ("ol", [
                "Read the enforcement notice first. Keep the email: its one-click appeal link is the most direct route Pinterest names, and the notice tells you which account, pin or board the action concerns.",
                "If there is no email link, appeal via the Help Center from the login error, or in-product. For content restrictions on an account you can still log into, use the Reports and violations center: log in, open the menu at the top-right, choose Reports and violations center, open the violation, select 'Appeal decision', include information about your appeal and attach supporting documents if you have them, then submit. You can follow the appeal's status in the same center.",
                "Write facts, not feelings. Our advice — not Pinterest's instruction — is to say what happened in plain words, name the rule you believe was applied wrongly if you believe it was, and state what you have changed. Pinterest's own pages do not publish a template or a success formula, so treat any 'exact words that work' sold elsewhere with suspicion.",
                "Send it once and wait. The Reports and violations center gives you six months from notification to appeal a decision, each decision can only be appealed once, and appeals may not be available in every case. Pinterest may also limit appeals — including suspending the processing of appeals from people who frequently submit unfounded or abusive appeals — and may use automation to expand a decision made on one Pin to similar Pins. Repeated appeals do not speed anything up; they can close the route.",
            ]),
            ("p", "On timing, be honest with yourself: Pinterest publishes no appeal response time. The Help page promises only that it will look and get back to you. If your appeal succeeds, the content or account shows as reinstated in the Reports and violations center. If it fails, Pinterest's decision stands — the Terms note you may have rights under local law, and that Pinterest cannot provide legal advice. That is the whole official picture; anything more specific than this is not coming from Pinterest."),
        ]),
        ("What not to do", [
            ("ul", [
                "Do not create a new account to get around the suspension. The Terms of Service state that if Pinterest has previously disabled your account for violating the Terms, its policies or for legal reasons, you will not create a new Pinterest account without Pinterest's express written permission, provided at its sole discretion. Pinterest's own plain-English summary is blunter: unless it has agreed otherwise, if your account has been suspended you can't return to Pinterest. A replacement account is also exactly the pattern the spam rules describe — new accounts created to violate the guidelines, and multiple accounts used to manipulate the platform.",
                "Do not spam appeals or reports. Pinterest may limit how many times a decision can be appealed and may suspend processing appeals from people who frequently submit unfounded or abusive appeals.",
                "Do not pay an 'unban service'. Pinterest names only its own routes — in-product, Help Center, or the email link — and only Pinterest can reinstate an account. Nobody else has a back door to sell you.",
                "Do not keep doing the thing that triggered it from another account, a friend's account, or a scheduler. That converts a possibly mistaken action into a genuine pattern, and patterns are what the spam rules are written about.",
                "Do not delete the enforcement email or change the account email mid-appeal. The email link is an appeal route, and the account email is where Pinterest writes back.",
            ]),
        ]),
        ("If you get the account back: fix the root cause first", [
            ("p", "A reinstated account with the same behaviour is a second suspension waiting for its date. Before you publish again, audit against the spam list above: kill any unapproved automation, delete repetitive or deceptive pins rather than re-saving them, replace redirecting or shortened links with direct links to pages that deliver what the pin promises, and make sure every commercial pin discloses its commercial nature. Then restart at a human rhythm — fresh, distinct pins on a schedule you can hold, per the [pin strategy guide](/guides/pinterest-pin-strategy/) — and watch the Reports and violations center for any new restriction while you rebuild. If the deactivation was for intellectual property, the fix is different: only pin content you have the rights to post, and use the Copyright policy route for disputes."),
        ]),
        ("Prevention checklist: stay on the right side of the spam rules", [
            ("ol", [
                "One authentic account. The affiliate guidelines say to operate generally one Pinterest account — your authentic presence. No side accounts to amplify yourself.",
                "Original content that adds unique value. Every pin should be genuinely new — a fresh design and title, not the same pin saved again and again. The [SEO checklist](/guides/pinterest-seo-checklist/) runs this per pin.",
                "Honest links. Link directly to the page the pin promises; no redirect chains, no abused shorteners, no redirecting old Pins to new destinations. Pinners should be able to anticipate where a link goes. If a link itself is blocked while your account is fine, the [blocked-link guide](/guides/pinterest-link-blocked-as-spam/) covers diagnosis and the official fix.",
                "Disclose commercial content. Affiliate links and paid partnerships need clear disclosure of their commercial nature — the [affiliate disclosure guide](/guides/pinterest-affiliate-disclosure/) has the wording and placement.",
                "No unapproved automation. Scheduling through Pinterest's own tools or approved partners is one thing; services that automatically follow, save, comment or message on your behalf are what the spam rules prohibit.",
                "No bought engagement, no keyword stuffing, no inauthentic traffic. Titles carry one honest search phrase (see the [SEO guide](/guides/pinterest-seo-guide/)), and growth comes from saves and clicks you earned.",
                "Vary your actions. Rate limit blocks trigger on repeated identical actions in a short window — mass follows, rapid identical comments, saving lots of pins from one website quickly. A varied, human rhythm avoids them.",
                "Keep the account email current and monitored. Enforcement notices and one-click appeal links arrive by email; an email you no longer read is an appeal you cannot file. A [business account with a claimed website](/guides/pinterest-business-account-setup/) also gives you Analytics and the violations center visibility to catch restrictions early.",
                "Check the Reports and violations center monthly. A limited-distribution restriction you can see is a warning you can act on before it becomes a deactivation — the same monthly discipline as reading [Analytics](/guides/pinterest-analytics-explained/).",
            ]),
        ]),
        ("Our position, honestly", [
            ("p", "Our @wexontech account has never been suspended or deactivated, and has received zero policy warnings — its first-month record (10,637 impressions across 30 October to 29 November 2026, whole account) is published with screenshots on [Our Pinterest Results](/guides/our-pinterest-results/). So this guide cannot tell you 'how we got our account back', because that has never happened. What it can do is put Pinterest's own words in one place: what counts as spam, which states exist (deactivated, limited distribution, rate-limited, protected), where appeals actually go, and which numbers Pinterest simply does not publish. If your account is suspended today, the honest sequence is: diagnose which state you are in, read the notice, fix anything genuinely wrong, appeal once through an official route, and wait — without building a second account that turns a fixable problem into a permanent one."),
        ]),
    ],
    faqs=[
        ("Is a deactivated Pinterest account the same as a suspended one?", "Pinterest's own pages use both words for the same situation: the Help article is titled 'Account deactivation' and says you'll see a deactivation notice at login, while the login help says 'We've suspended your account' and describes an error message at login. Either way, you cannot log in and the account's pins and boards are unavailable."),
        ("How long does a Pinterest suspension appeal take?", "Pinterest does not publish a timeline. Its Help page says only that once you send a request, it will take a look and get back to you. Anyone quoting a number of hours or days is guessing — including pages that promise reinstatement by a deadline."),
        ("Can I just create a new Pinterest account?", "No. The Terms of Service say that if Pinterest has previously disabled your account for violating the Terms, its policies or for legal reasons, you will not create a new account without Pinterest's express written permission. Appeal the original account instead."),
        ("My impressions dropped to near zero — have I been suspended?", "Almost certainly not. A suspension shows at login, not in Analytics. Low impressions are a distribution problem — new-account testing, keyword matching, freshness — covered in [why pins get no views](/guides/why-pins-get-no-views/) and the shadowban section of the [mistakes guide](/guides/pinterest-mistakes-to-avoid/). The one enforcement state that affects reach without locking you out is limited distribution, and it is visible in the Reports and violations center."),
        ("How many warnings do you get before Pinterest suspends an account?", "Pinterest publishes no strike count. Its Help page says accounts may be deactivated due to single or repeat violations of the Community Guidelines — so one severe violation can be enough, and there is no promised number of warnings."),
    ],
    key_takeaways=[
        "Suspension is a login-screen state: notice or error at login, pins and boards gone. Low impressions are a different problem.",
        "Pinterest names three appeal routes: in-product, the Help Center, and the one-click link in the enforcement email. Appeals are one per decision, within six months.",
        "Pinterest publishes no appeal timeline and no strike count. Pages that quote either are guessing.",
        "Never create a replacement account: the Terms forbid it without Pinterest's express written permission.",
        "Most marketer suspensions trace to the spam rules: unapproved automation, repetitive or deceptive content, dishonest links, bought engagement. Prevention is cheaper than appeal.",
    ],
    sources=[
        ("Pinterest Help: Account deactivation", "https://help.pinterest.com/en/article/account-suspension"),
        ("Pinterest Help: Can't log in to Pinterest", "https://help.pinterest.com/en-gb/article/cant-log-in-to-pinterest"),
        ("Pinterest Help: Review your reports and violations", "https://help.pinterest.com/en/article/review-your-reports-and-violations"),
        ("Pinterest Help: Prevent rate limit blocks", "https://help.pinterest.com/en/article/rate-limit-blocks"),
        ("Pinterest Community Guidelines (incl. Spam and Affiliate guidelines)", "https://policy.pinterest.com/en/community-guidelines-2022"),
        ("Pinterest Enforcement", "https://policy.pinterest.com/en/enforcement-2024"),
        ("Pinterest Terms of Service", "https://policy.pinterest.com/en/terms-of-service"),
        ("Pinterest Policy — Enforcement and appeals", "https://policy.pinterest.com/enforcement"),
    ],
))

GUIDES.append(G(
    "pinterest-link-blocked-as-spam",
    "pinterest-growth",
    "Pinterest Link Blocked as Spam: Why It Happens and How to Fix It",
    "Pinterest Link Blocked as Spam: How to Fix It",
    "Pinterest blocked your link as spam? Confirm the block, remove shorteners and redirects, edit the Pin, and contact Pinterest officially — from its own pages.",
    "A blocked link is a link problem, not an account problem. Here is how to confirm the block, what Pinterest says triggers it, the official fix, and how to stop it happening again.",
    9,
    [
        ("Quick answer: it's the link, not your account", [
            ("p", "When Pinterest blocks a link as spam, the Pin still exists and your account usually still works — what breaks is the click: instead of your page, the visitor gets a notice that Pinterest blocked the link because it may lead to spam. Pinterest's Help Center explains the action in one sentence: it sometimes blocks links that redirect to other pages, contain misleading, inappropriate or spammy content, or otherwise violate its Terms of Service or Community Guidelines. The official fix for a single Pin is equally plain: edit the Pin's website link to a direct link that works — Pinterest advises linking directly to the source, because it does not allow certain redirects or URL shorteners. If every link to your whole domain is blocked, editing one Pin is not the whole answer, and the route runs through Pinterest's Help Center contact form. Pinterest publishes no unblock timeline, so any page promising your links back in a set number of hours is guessing. One honest note: our own links have never been blocked, so this guide is built from Pinterest's published rules, not from a recovery story. The account-level version of this problem — a suspension you meet at login — is covered in the [suspension guide](/guides/pinterest-account-suspended/); general prevention is in [12 Pinterest mistakes beginners make](/guides/pinterest-mistakes-to-avoid/). This page covers the link itself: diagnosis, the official fix, and prevention."),
        ]),
        ("Diagnose: blocked link, rate limit, or suspension?", [
            ("p", "Four different problems get called 'Pinterest blocked me', and each has a different fix. Work out which one you have before you change anything."),
            ("table", ["What you see", "What it actually is", "What to do"],
                [
                    ["Clicking a Pin shows a notice that the link was blocked as possible spam; you can still log in and publish", "A blocked link (or blocked domain): Pinterest's anti-spam systems flagged the destination", "Fix the link, then contact Pinterest if the whole domain is affected (below)"],
                    ["You can't save Pins or log in after lots of repeated actions in a short time", "Rate limit block: a temporary automatic block for repeated actions", "Wait a few minutes; Pinterest says most limits are removed automatically within 24 hours"],
                    ["Error or deactivation notice at login; pins and boards gone", "Account suspended / deactivated for a Community Guidelines violation", "Appeal via the official routes in the [suspension guide](/guides/pinterest-account-suspended/)"],
                    ["The Pin loads and the link works, but the Pin is missing from search and home feed", "Limited distribution, or ordinary low distribution on a new account", "Check the Reports and violations center for a restriction; otherwise see [why pins get no views](/guides/why-pins-get-no-views/)"],
                    ["The Pin opens a blank page, or a page that isn't yours", "A broken link — Pinterest says it may automatically replace a link that leads to a blank page", "Edit the Pin's Website field to the correct page (below)"],
                ]),
            ("p", "The dividing line: a blocked link is about one destination address, a rate limit is about your actions, and a suspension is about your account. Editing links will not fix a suspension, and appealing will not fix a shortener Pinterest doesn't support. Match the fix to the state."),
        ]),
        ("Why Pinterest blocks links", [
            ("p", "Pinterest's rules are written in three places, and they agree with each other. The Help Center's 'Fix a broken link' article gives the short version: links that redirect to other pages, contain misleading, inappropriate or spammy content, or otherwise violate the Terms or Community Guidelines may be blocked. The Community Guidelines' Spam section gives the principle behind it — a 'no surprises' rule: Pinners should be able to reasonably anticipate where a link will take them, and links with excessive or deceptive redirection, as well as shortener services abused for spam, may be blocked. The Affiliate Guidelines add the commercial layer: be transparent about your links and their behavior, some shortener services are not currently supported, and creating affiliate Pins repetitively or in large volumes falls under the spam policy. Put together, the triggers Pinterest actually names are:"),
            ("ul", [
                "URL shorteners Pinterest doesn't support. Pinterest does not publish a list of which shortener services are unsupported, so there is no safe list to check yours against — the official advice is simply to link directly to the source.",
                "Redirects and redirect chains. Links that redirect to other pages may be blocked; excessive or deceptive redirection is named explicitly. Affiliate-network redirects, link-cloaking plugins and link-in-bio middlemen all add hops between the click and the page the Pin promised.",
                "Misleading destinations. The Pin promises one thing and the page delivers another — or the 'page' is a thin shell whose only job is to bounce the visitor somewhere else. Websites are expected to have original content that adds unique value.",
                "Unsafe, deceptive or untrustworthy websites. Pinterest's business guidance says to maintain a safe domain: follow the guidelines, provide service information, and avoid spam, suspicious reviews or unsafe images. A hacked site that suddenly redirects visitors is the classic accidental case.",
                "Repetitive affiliate pinning. Creating affiliate Pins repetitively or in large volumes is treated as spam, as is repeatedly saving the same Pins — Pinterest's distribution guidance warns duplicate Pins may be flagged as spam.",
                "Redirection used to reach a site that is not permitted on Pinterest. This is named as evasion, not as a grey area: attempting to bypass the anti-spam systems is itself a Spam policy violation.",
            ]),
            ("p", "Two things Pinterest does not publish, however often third-party guides imply them: a list of blocked shortener services, and any 'domain trust score' you can check or raise. The official vocabulary is simpler — safe domain, honest links, direct destinations. If a guide gives you a trust-score number or a guaranteed-safe shortener, that detail is not coming from Pinterest."),
        ]),
        ("Step 1: confirm the block", [
            ("p", "Before you edit anything, prove what is actually blocked. This is our practical test sequence — Pinterest doesn't publish a diagnostic tool, so your own clicks are the evidence."),
            ("ol", [
                "Click your own Pin's link and read the notice. Open the Pin, click through to the destination, and note exactly what Pinterest shows. A blocked-link notice confirms the link (or its domain) is flagged; a page that loads fine means your problem is distribution, not a block.",
                "Test a second Pin to the same domain. If links to other pages on the same domain are also blocked, you are dealing with a domain-level block, not one bad URL — the fix then includes contacting Pinterest, not just editing.",
                "Test a link to a different domain. If other destinations work, your account is fine and the block is specific to the flagged link or domain. If nothing saves or clicks, you may be in a rate limit instead — wait and re-test.",
                "Open the destination page directly. Confirm it loads, shows the content the Pin promises, and does not redirect somewhere unexpected. A blank page, a parked domain or a hacked redirect is a site problem to fix before any appeal — Pinterest says it may replace links that lead to blank pages.",
                "Check the Reports and violations center. Content restrictions associated with your account appear there (log in, open the menu at the top-right, choose Reports and violations center). If the Pin shows a restriction such as limited distribution or deactivated, that entry is also where an appeal can be filed — see Step 3.",
            ]),
        ]),
        ("Step 2: fix the link — the official fix", [
            ("img", "/assets/img/link-fix-steps.svg", "Flow diagram for fixing a blocked link: test the exact link, remove shorteners and redirect chains, edit the pin's destination, check the destination page, contact Pinterest support if the whole domain is blocked.", "The fix order. Most blocks are the link itself — shorteners and redirect chains — not your account."),
            ("p", "Pinterest's Help Center gives the fix for a blocked Pin link directly: edit it. You can only edit links on Pins you created — not Pins you saved from Pinterest or through the browser button. The steps are: open the Pin, choose Edit (Edit Pin in the app), change the website link in the Website field, and save. What you put in that field matters more than the edit itself:"),
            ("ol", [
                "Replace the shortened or redirecting URL with the direct destination. Link to the exact page the Pin promises — for an affiliate Pin, the shop's product detail page, not a shortener, not a link-in-bio page, not your homepage. Pinterest's own advice is to link directly to the source because certain redirects and shorteners are not allowed.",
                "Remove redirect hops you control. If your site redirects the Pin's URL through a tracking or cloaking layer before the real page, point the Pin at the final page instead. Every hop is a chance for the link to look deceptive to an automated check.",
                "Fix the landing page. The page should contain original content that matches the Pin — Pinterest's distribution guidance says to check that your Pin's image, text and keywords match the landing page, and to link to a page that provides additional content clearly related to the Pin. If the site was hacked or the page bounces visitors elsewhere, clean that up first; appealing with a still-broken destination wastes the appeal.",
                "Claim your website if you haven't. Pinterest's business guidance recommends claiming your website (it unlocks analytics for Pins from your site), and claiming ties the domain to your account. Pinterest does not present claiming as an unblock step, so treat it as good hygiene that supports your case, not a guaranteed fix — the [claim guide](/guides/claim-website-pinterest-rich-pins/) covers the four methods.",
                "Publish one test Pin and click it yourself. Before mass-editing old Pins, create one fresh Pin with the fixed direct link and click through. If it works, edit the rest. If the fresh link is still blocked, the block is at domain level — move to Step 3 instead of editing fifty Pins.",
            ]),
            ("p", "For affiliate Pins specifically: affiliate links are allowed, with transparency about their commercial nature and behavior — the [affiliate marketing guide](/guides/pinterest-affiliate-marketing-guide/) covers program rules, and the [affiliate disclosure guide](/guides/pinterest-affiliate-disclosure/) covers wording. A blocked affiliate link is usually a link-format problem (shortener, redirect chain), not proof that affiliate links are banned."),
        ]),
        ("Step 3: if the whole domain is blocked, contact Pinterest", [
            ("p", "Editing fixes a Pin. It does not lift a domain-level block, and Pinterest's Help articles do not publish a dedicated 'unblock my site' form or a response timeline — the relevant Help pages end at 'Contact us'. So the official route for a blocked domain is the Help Center contact form. Menu wording in the form changes over time, so choose the option about a blocked site or a link blocked as spam if one is shown, and include the facts Pinterest needs to find your case:"),
            ("ol", [
                "Fix first, then write. Only claim you removed shorteners, redirects or broken pages if they are actually fixed when Pinterest re-checks — a reviewer (or a re-crawl) sees the live page, not your intentions.",
                "Include your website URL and a link to one blocked Pin. That pair identifies both the domain and a concrete example of the block.",
                "State verifiable facts in plain words: you own the site, it is claimed to your account (if true), the content is original, the links now go directly to the pages the Pins promise, and what you changed. Our advice, not Pinterest's template — Pinterest publishes no template or success formula.",
                "If the restriction appears in the Reports and violations center, appeal there instead: each decision can be appealed once, within six months of notification, and appeals may not be available in every case. You can follow the appeal's status in the same center.",
                "Send it once and wait. Pinterest publishes no response time for this, and repeated tickets do not speed anything up. Keep the confirmation email and check spam folders for the reply.",
            ]),
            ("ul", [
                "Do not move the same site to a new domain to dodge the block. The Spam policy prohibits attempting to bypass Pinterest's anti-spam systems and using redirection to link to a site that is not permitted — a fresh domain carrying the same flagged behaviour is evasion, and it converts a fixable block into a policy violation.",
                "Do not cloak links or rotate shorteners to slip past the filter. That is the deceptive-redirection pattern the 'no surprises' rule is written against.",
                "Do not create a new account to pin the same links. If the underlying problem escalates to account level, a replacement account is exactly what the [suspension guide](/guides/pinterest-account-suspended/) warns against.",
                "Ignore outdated recovery tricks. Older guides suggest forcing a re-crawl with the Rich Pins Validator — that tool was retired (Rich Pins are now automatic from page markup), so it cannot help you. Any 'unblock service' selling a faster route is selling something Pinterest does not offer: only Pinterest can lift its own block.",
            ]),
        ]),
        ("Prevention checklist: keep your links unblocked", [
            ("ol", [
                "Link directly to the exact page the Pin promises. No shorteners, no redirect chains, no homepage substitutes. This is Pinterest's own advice and the single strongest habit on this list.",
                "Make the destination deserve the click. Original content that adds unique value, matching the Pin's image, text and keywords. Thin pages built only to forward traffic are the pattern the spam rules describe.",
                "Use affiliate links in moderation, with disclosure. Original Pins, one authentic account, transparent links — the full rules are in the [affiliate marketing guide](/guides/pinterest-affiliate-marketing-guide/) and the [disclosure guide](/guides/pinterest-affiliate-disclosure/).",
                "Keep Pins fresh and distinct. Repeatedly saving the same Pins may be flagged as spam; the [pin strategy guide](/guides/pinterest-pin-strategy/) covers the rhythm, and the [SEO checklist](/guides/pinterest-seo-checklist/) runs the per-Pin audit.",
                "Maintain a safe domain. Follow the guidelines, avoid spam and suspicious reviews, keep the site loading properly, and fix hacks or broken pages fast — a blank page can get its link replaced, and a redirecting hack can get the domain blocked.",
                "Claim your website. It ties the domain to your account and unlocks domain-level analytics, so you can see which Pins to your site earn outbound clicks — see the [claim guide](/guides/claim-website-pinterest-rich-pins/).",
                "Vary your actions. Saving lots of Pins from the same website quickly is a named rate-limit trigger; a varied, human rhythm avoids temporary blocks that look like link problems.",
                "Click your own links after publishing. One click per Pin catches typos, dead pages and unexpected redirects before your audience does — and before an automated system does.",
            ]),
        ]),
        ("Our position, honestly", [
            ("p", "Our links have never been blocked, and this site's record shows why the boring habits work: the website was claimed on 11 November 2026, every Pin links directly to the exact guide it promises (an early mistake — Pins linked to the homepage — was fixed and is documented in the [mistakes guide](/guides/pinterest-mistakes-to-avoid/)), and our WEXON affiliate video Pins use direct product links with the affiliate relationship disclosed in every video. The dated results — 10,637 whole-account impressions across 30 October to 29 November 2026 — are published with screenshots on [Our Pinterest Results](/guides/our-pinterest-results/). So this guide cannot tell you 'how we got unblocked', because that has never happened. What it can do is put Pinterest's own words in one place: what triggers a block, how to prove which problem you have, the edit Pinterest itself prescribes, and the contact route for a domain-level block — with the numbers Pinterest does not publish (blocked-shortener lists, trust scores, unblock timelines) labelled as unpublished rather than invented."),
        ]),
    ],
    faqs=[
        ("Why does Pinterest say my link may lead to spam?", "Because its anti-spam systems flagged the destination. Pinterest's Help Center says it blocks links that redirect to other pages, contain misleading, inappropriate or spammy content, or violate its Terms or Community Guidelines — and the guidelines add that links with excessive or deceptive redirection, and shortener services abused for spam, may be blocked. The flag can be wrong; the fix is to remove the trigger and, for a domain-level block, contact Pinterest."),
        ("Will editing the Pin unblock my whole website?", "Editing fixes that Pin's link — Pinterest's Help Center explicitly offers editing as the remedy for a blocked link on a Pin you created. A domain-level block is different: every link to the domain is flagged, and Pinterest publishes no self-service unblock for that. Fix the causes, then use the Help Center contact route (and the Reports and violations center appeal if a restriction is listed there)."),
        ("Are affiliate links blocked on Pinterest?", "No. Pinterest's Affiliate Guidelines allow affiliate links with transparency about their commercial nature and behavior. What gets blocked is the format around them: some shortener services are not supported, redirect chains look deceptive, and creating affiliate Pins repetitively or in large volumes is treated as spam. Link directly to the product page and disclose — see the [affiliate marketing guide](/guides/pinterest-affiliate-marketing-guide/)."),
        ("How long does it take to get a link unblocked?", "Pinterest publishes no timeline for link or domain unblocks. Do not confuse it with a rate limit block, where Pinterest says most limits are removed automatically within 24 hours — that is a temporary account-action limit, not a blocked link. Anyone quoting hours or days for an unblock is guessing."),
        ("Can I use a new domain or a different shortener to get around the block?", "No. The Spam policy prohibits attempting to bypass Pinterest's anti-spam systems and using redirection to link to a site that is not permitted on Pinterest. Moving the same behaviour to a fresh domain or hiding it behind another shortener is evasion. Fix the link format and the landing page, then contact Pinterest if the domain stays blocked."),
    ],
    key_takeaways=[
        "A blocked link is a link problem, not an account problem: your account works, the click doesn't. Diagnose before you fix.",
        "Pinterest names the triggers: redirects, misleading or spammy destinations, excessive or deceptive redirection, and shortener services abused for spam.",
        "The official fix for a Pin is editing its Website field to a direct link. Link directly to the source — Pinterest's own advice.",
        "A domain-level block goes through the Help Center contact form (or a Reports and violations center appeal if listed). Pinterest publishes no unblock timeline.",
        "Never dodge a block with a new domain, cloaked links or a new account — bypassing the anti-spam systems is itself a Spam policy violation.",
    ],
    sources=[
        ("Pinterest Help: Fix a broken link", "https://help.pinterest.com/en/article/fix-a-broken-link"),
        ("Pinterest Help: Spam on Pinterest", "https://help.pinterest.com/en-gb/article/spam-on-pinterest"),
        ("Pinterest Help: Prevent rate limit blocks", "https://help.pinterest.com/en/article/rate-limit-blocks"),
        ("Pinterest Help: Review your reports and violations", "https://help.pinterest.com/en/article/review-your-reports-and-violations"),
        ("Pinterest Business Help: Pin performance and distribution", "https://help.pinterest.com/en/business/article/pin-performance-and-distribution"),
        ("Pinterest Community Guidelines (incl. Spam)", "https://policy.pinterest.com/en/community-guidelines"),
        ("Pinterest Commercial and Branded Content Guidelines (incl. Affiliate Guidelines)", "https://policy.pinterest.com/en/commercial-and-branded-content-guidelines"),
        ("Pinterest Community Guidelines", "https://policy.pinterest.com/en/community-guidelines-2025"),
    ],
))

PAGES = {
"about": {
        "title": "About Pinterest Earning Method",
        "meta_title": "About Us | Pinterest Earning Method",
        "description": "What Pinterest Earning Method is: a free site about growing on Pinterest with real data — our account's numbers, screenshots and honest standards.",
        "sections": [
            ("What this website is", [
                ("p", "Pinterest Earning Method is a free educational website about growing on Pinterest — impressions, pin clicks, outbound clicks, Pinterest SEO, niche research and honest analytics — and, once growth exists, the legitimate routes from traffic to income."),
                ("p", "What makes this site different is evidence. We run one real beginner Pinterest account (@wexontech) and publish what it actually does: every number on this site comes from our own Pinterest Analytics, labelled by scope and date, with screenshots on the [Our Pinterest Results](/guides/our-pinterest-results/) page. Where we have no data — income, for example — we say so instead of inventing figures."),
            ]),
            ("Who is responsible for this site", [
                ("p", "Pinterest Earning Method is published and maintained by Digital Office Services, the small online publishing business behind this website. Editorial responsibility for the accuracy of every guide rests with the publisher — there are no outside contributors, sponsored authors or paid placements behind the content."),
                ("p", "Pinterest Earning Method is an independent publication. It is not affiliated with or endorsed by Pinterest, Inc., Amazon, Alibaba, Google or any other company mentioned on this site."),
                ("p", "Questions, corrections and complaints about any page go to the publisher directly at thedigitalofficeservice@gmail.com (or via the [Contact page](/contact/)) and are answered by the publisher, not by an agency or a bot. If a correction changes a guide's substance, the guide's 'Last reviewed' date is updated with it."),
            ]),
            ("Our editorial standards", [
                ("ul", [
                    "No invented income figures, commission rates, statistics or success stories — ever.",
                    "Every number from our account is labelled with its scope (whole account vs pins to this website) and date range.",
                    "Where program terms change over time, we say so and point you to the official source.",
                    "No guaranteed-earnings language. Pinterest rewards skill and consistency, not luck, and we write like it.",
                    "Affiliate relationships are disclosed openly (see our Affiliate Disclosure page).",
                    "Guides are reviewed and updated as platforms change their rules and features.",
                ]),
            ]),
            ("How our guides are researched and written", [
                ("p", "Every guide starts from primary sources: Pinterest's own documentation (Pinterest Help Center, Pinterest Business, Pinterest Trends), each program's official terms (for example the Amazon Associates Operating Agreement and the AliExpress Portals terms), regulator guidance such as the FTC's endorsement rules — and our own account's analytics, which we publish rather than summarise from memory."),
                ("p", "Each guide is written to a fixed structure: the quick answer, how it works, the steps, the rules that keep you safe, and the mistakes to avoid — including ours. Where a fact changes over time — commission structures, cookie windows, eligibility — the guide says so and points you to the official page instead of printing a number we cannot guarantee."),
                ("p", "We publish no income claims and no screenshots of earnings. The screenshots on this site are analytics screenshots — impressions, clicks, views — because traffic is the stage our account is honestly at."),
            ]),
            ("How content is reviewed and updated", [
                ("ul", [
                    "Every guide carries a 'Last reviewed' date on the page itself.",
                    "Guides are re-checked when a platform announces a policy or feature change that affects them, and on a regular review cycle otherwise.",
                    "Our results page is updated monthly with new screenshots; previous months are never overwritten.",
                    "When a correction is made, the guide's reviewed date is updated — we do not silently rewrite history.",
                ]),
            ]),
            ("Report an error or outdated information", [
                ("p", "Platforms change faster than any website can track perfectly. If you find a statement here that is outdated, incorrect, or unclear, please tell us via the [Contact page](/contact/) — include the page address and the sentence you are questioning. Accuracy reports are read first, and verified corrections are made in the next update of that guide."),
            ]),
            ("Who this is for", [
                ("p", "Beginners who want one clear starting point, and growing creators, bloggers and small businesses who want Pinterest to become a serious traffic channel. Our content is written for an international, English-speaking audience, with examples relevant to the US, UK, Canada, Australia and worldwide."),
            ]),
        ],
    },
"contact": {
        "title": "Contact Us",
        "meta_title": "Contact | Pinterest Earning Method",
        "description": "Contact Pinterest Earning Method: questions, corrections and feedback about our Pinterest growth guides — email us and we will get back to you.",
        "sections": [
            ("Get in touch", [
                ("p", "Questions about a guide, a correction we should make, or a topic you'd like us to cover? Email us and we'll get back to you."),
                ("p", "Email: [thedigitalofficeservice@gmail.com](mailto:thedigitalofficeservice@gmail.com)"),
                ("p", "We read everything, but please understand: we can't review individual Pinterest accounts for free or give personal financial advice. For learning, start with the guides — that's what they're for."),
            ]),
            ("Corrections", [
                ("p", "Platform rules and program terms change. If you spot something outdated or wrong, tell us — accuracy is this site's whole reason to exist, and corrections are genuinely welcome."),
            ]),
            ("What to include in your message", [
                ("p", "To help us answer, include the page address and the exact sentence you are asking about — for a correction, that is the fastest route to a fix. Tell us what you were trying to do when the question came up. We read every message and reply as soon as we can; corrections are read first. There is no fixed turnaround time, so please do not re-send the same message — one copy is enough."),
            ]),
        ],
    },
    "privacy-policy": {
        "title": "Privacy Policy",
        "meta_title": "Privacy Policy | Pinterest Earning Method",
        "description": "How Pinterest Earning Method handles visitor data: analytics, cookies, advertising and affiliate links, and your choices.",
        "sections": [
            ("The short version", [
                ("p", "Last updated: November 2026. This website is an educational publication. We do not sell personal information, we do not run user accounts, and we do not collect payment information. This policy explains the data involved in visiting the site, emailing us, clicking affiliate links, and — when enabled — analytics and advertising cookies."),
            ]),
            ("Information we collect", [
                ("ul", [
                    "Information you send us: if you email us, we receive your email address and the contents of your message, and we keep it only as long as needed to respond and maintain the correspondence.",
                    "Hosting logs: like almost every website, our hosting provider automatically records standard technical logs (such as IP address, browser type and pages requested) for security and reliability. We do not use these logs to identify or profile individual readers.",
                    "We do not run accounts on this site, do not operate a mailing list signup at this time, and do not collect payment information.",
                ]),
            ]),
            ("Cookies, analytics and advertising", [
                ("p", "Cookies are small files stored by your browser. This website itself is a static publication and does not depend on cookies to function. Two categories may involve cookies when they are active:"),
                ("ul", [
                    "Analytics: if we enable a privacy-respecting analytics tool in future, it may use cookies to count visits and show us which pages help readers. It is not used to build advertising profiles of you on this site.",
                    "Advertising: this site may display advertising through Google AdSense. When AdSense is active, third-party vendors — including Google — use cookies to serve ads based on your prior visits to this website and other websites. Google's use of advertising cookies enables it and its partners to serve ads based on your visits to this and other sites on the Internet.",
                ]),
                ("p", "You can opt out of personalized advertising in [Google's Ads Settings](https://adssettings.google.com/) and through the [Digital Advertising Alliance opt-out page](https://www.aboutads.info/), and you can block or delete cookies in your browser settings at any time. Blocking cookies will not break this website's content."),
            ]),
            ("Affiliate links", [
                ("p", "Some links on this site are affiliate links, which use tracking (often a cookie set by the retailer's program) to attribute sales to us (see our Affiliate Disclosure). Clicking them takes you to third-party websites whose privacy practices are their own — please review their policies."),
            ]),
            ("Your rights and contact", [
                ("p", "Depending on where you live, you may have rights to access, correct or delete personal data we hold about you (for example, emails you sent us). Contact us at thedigitalofficeservice@gmail.com with any privacy request and we will respond within a reasonable time. We may update this policy as the site evolves; the current version will always be on this page, with its updated date shown above."),
            ]),
        ],
    },
    "terms": {
        "title": "Terms and Conditions",
        "meta_title": "Terms and Conditions | Pinterest Earning Method",
        "description": "The terms for using Pinterest Earning Method: educational content only, no earnings guarantees, intellectual property and liability.",
        "sections": [
            ("Educational content only", [
                ("p", "Last updated: November 2026. All content on Pinterest Earning Method is published for general education. It is not financial, business or legal advice, and it does not create any professional relationship between you and this website. Decisions about your business, accounts and money are yours; consider qualified professional advice for your specific situation."),
            ]),
            ("No earnings guarantee", [
                ("p", "We make no guarantee or promise of income or results. Examples and explanations describe how methods work; your results depend on your niche, effort, market conditions and factors outside anyone's control. Any third-party figures referenced are attributed and provided for context, not as predictions."),
            ]),
            ("Accuracy and third parties", [
                ("p", "We work to keep information accurate and current, but platforms and programs change their rules without notice. Always confirm program terms, fees and policies on the official source before acting. This site is not affiliated with or endorsed by Pinterest, Inc., Amazon, Alibaba, Google or any other company mentioned; all trademarks belong to their owners."),
            ]),
            ("Intellectual property and acceptable use", [
                ("p", "The content of this site is protected by copyright. You may share links and quote briefly with attribution; you may not republish articles wholesale or present our work as your own. You agree not to misuse this website, attempt to disrupt it, or use it for unlawful purposes."),
            ]),
            ("Liability", [
                ("p", "To the maximum extent permitted by law, this website is provided 'as is' without warranties, and we are not liable for losses arising from reliance on its content. These terms may be updated; continued use of the site constitutes acceptance of the current version."),
            ]),
        ],
    },
"affiliate-disclosure": {
        "title": "Affiliate Disclosure",
        "meta_title": "Affiliate Disclosure | Pinterest Earning Method",
        "description": "How Pinterest Earning Method earns money: affiliate links, how they work, and our promise that recommendations are editorial, not paid placements.",
        "sections": [
            ("How this site earns money", [
                ("p", "In short: some links on this site earn us a commission if you buy something through them. It costs you nothing extra, and it never changes what we recommend."),
                ("p", "Last updated: November 2026. Pinterest Earning Method is free to read. To keep it that way, some links on this site are affiliate links. If you click one and make a purchase, we may earn a commission from the retailer or program — at no additional cost to you."),
            ]),
            ("Our promise", [
                ("ul", [
                    "Recommendations are editorial: we explain how programs and tools work, including their drawbacks and limits.",
                    "No company can pay to be recommended or to have criticism removed.",
                    "Where a guide discusses a program we participate in, the guidance is the same guidance we would publish anyway: honest, with the rules and downsides included.",
                    "Affiliate links are identified in context on the pages where they appear, in line with FTC guidance and equivalent rules in other markets.",
                ]),
            ]),
            ("Programs we may link to", [
                ("p", "These include, among others, Amazon Associates, the AliExpress Affiliate Program (Portals), and other affiliate networks and marketplaces discussed in our guides. Each program's terms govern its links; Amazon's disclosure requirement in particular is noted in our Amazon guide. Questions about this disclosure: thedigitalofficeservice@gmail.com."),
            ]),
        ],
    },
"resources": {
        "title": "Resources: Tools and Official References",
        "meta_title": "Resources & Official References | Pinterest Earning Method",
        "description": "The essential tools and official documentation behind our guides: Pinterest Business, Trends, Analytics, design tools and program help centres.",
        "sections": [
            ("Start with the official sources", [
                ("p", "Links below last checked: 3 December 2026. Official pages move; if a link breaks, tell us via the [Contact page](/contact/)."),
                ("p", "Platform rules live on platform websites. Before acting on any program detail, check the official source — these are the pages that count."),
                ("ul", [
                    "[Pinterest Business](https://business.pinterest.com/) — business accounts, ads and shopping features.",
                    "[Pinterest Help Center](https://help.pinterest.com/) — account, pins, Rich Pins and policy documentation.",
                    "[Pinterest Trends](https://trends.pinterest.com/) — the free tool that shows what people search for by season and region.",
                    "[Pinterest Help Center — Claim your website](https://help.pinterest.com/en/business/article/claim-your-website) — the claiming instructions the business-account setup guide relies on.",
                    "[Pinterest Help Center — Analytics](https://help.pinterest.com/en/business/article/pinterest-analytics) — what each metric means, from Pinterest itself.",
                    "[Amazon Associates Central](https://affiliate-program.amazon.com/) — the Operating Agreement and current program rules.",
                    "[AliExpress Portals](https://portals.aliexpress.com/) — affiliate registration, links, reports and terms.",
                    "[Google AdSense Help](https://support.google.com/adsense/) — eligibility, policies and payments documentation.",
                    "[FTC Endorsement Guides](https://www.ftc.gov/influencers) — the disclosure rules for affiliate and sponsored content in the US.",
                "[Pinterest Community Guidelines](https://policy.pinterest.com/en/community-guidelines-2025) — the acceptable-use and spam rules every account is judged by.",
                "[Pinterest Predicts](https://business.pinterest.com/pinterest-predicts/) — Pinterest's official annual trend report (the 2027 edition releases 8 December 2026).",
                "[Google Search Central](https://developers.google.com/search/docs/fundamentals/seo-starter-guide) — Google's own SEO fundamentals, for the website side of your traffic.",
                "[Google AdSense Help — ads.txt guide](https://support.google.com/adsense/answer/12171612) — creating and fixing your ads.txt file.",
                ]),
            ]),
            ("Tools most beginners actually need", [
                ("ul", [
                    "Canva (free plan) — pin design, product mockups and simple graphics.",
                    "Pinterest Analytics (built in) — your impressions, saves and outbound clicks; your most important dashboard.",
                    "Pinterest Trends (free) — demand and seasonality checks before you commit to a niche or topic.",
                    "A keyword list you maintain yourself — a simple spreadsheet of phrases, updated from Pinterest autocomplete.",
                    "Your affiliate dashboards — program reports are the ground truth for clicks, orders and payments.",
                    "A scheduler you trust — Pinterest's built-in scheduler or an established third-party tool, once your volume justifies it.",
                ]),
            ]),
            ("A note on tools and courses", [
                ("p", "This niche sells a lot of expensive tools and courses. Almost everything in our guides can be started with the free tools above. Spend money only when a specific bottleneck — your time, a feature you genuinely need — justifies it, and be deeply skeptical of any tool or course that markets itself with income screenshots."),
            ]),
        ],
    },
"start-here": {
        "title": "Start Here: Your First 90 Days on Pinterest",
        "meta_title": "Start Here: Your First 90 Days on Pinterest",
        "description": "New to Pinterest growth? Follow this order: set up correctly, check demand, learn SEO, publish fresh pins, and read your first results — with our real timeline.",
        "sections": [
            ("Before day 1 — what you need", [
                ("p", "You need three things before the 90 days start: a free [Pinterest business account](/guides/pinterest-business-account-setup/), one niche checked against real demand in [Pinterest Trends](/guides/pinterest-trends-niche-research/), and a willingness to publish steadily for the full 90 days before judging anything. You do not need followers, a budget, or a finished website on day 1. What 90 days can show you is whether pins are earning impressions, pin clicks and outbound clicks that grow month over month — our account went from 142 impressions to 2,183 in its first month. What it cannot show you is a finished income: treat the first outbound clicks as proof the system works, not as the payoff."),
            ]),
            ("The path, in order", [
                ("ol", [
                    "Set up correctly first: [business account + claimed website](/guides/pinterest-business-account-setup/) — free, and everything measurable depends on it. The claim itself is walked through in [how to claim your website on Pinterest](/guides/claim-website-pinterest-rich-pins/). Record your day-one baseline.",
                    "Validate your niche in [Pinterest Trends](/guides/pinterest-trends-niche-research/) — demand first, content second. (We dropped gym products for gadgets at exactly this step.)",
                    "Read the [growth roadmap](/guides/how-to-grow-on-pinterest/) so you know which numbers move in which order.",
                    "Learn [Pinterest SEO](/guides/pinterest-seo-guide/) and build your keyword list with the [free keyword methods](/guides/pinterest-keyword-research/). Then run the [Pinterest SEO checklist](/guides/pinterest-seo-checklist/) before every publish.",
                    "Publish fresh pins on a fixed rhythm for 90 days — see [pin strategy](/guides/pinterest-pin-strategy/). Link every pin to the exact page it promises.",
                    "Review [Analytics](/guides/pinterest-analytics-explained/) monthly: fix the weakest funnel step, double down on topics earning outbound clicks.",
                    "Only then add an earning route — [affiliate](/guides/pinterest-affiliate-marketing-guide/), [ads](/guides/google-adsense-pinterest-blog/), [products](/guides/sell-digital-products-pinterest/) or services — one at a time. The honest overview is [how to make money on Pinterest](/guides/how-to-make-money-on-pinterest/).",
                ]),
            ]),
            ("What 'good' looks like at day 90", [
                ("ul", [
                    "A focused account with keyworded boards and a steady publishing rhythm you actually kept.",
                    "Impressions growing month over month; pin clicks following; first outbound clicks arriving.",
                    "A list of your proven topics and phrases to double down on — from your own data, not guesses.",
                    "A clear picture of your weakest funnel step and one change planned for the next 90 days.",
                ]),
            ]),
            ("Learn from our numbers", [
                ("p", "Our account's real results — impressions, clicks, video views, screenshots — are published monthly on [Our Pinterest Results](/guides/our-pinterest-results/), and the pin-by-pin lessons are in [which pins get clicks](/guides/which-pins-get-clicks/). Small numbers, honestly labelled. If your first month looks like ours did, you are on the normal curve."),
                ("video", "7b7rNVnRpuk", "Start Here: Your First 90 Days on Pinterest, Step by Step", "Our video version of this page: the first 90 days on Pinterest, step by step — the same path, in under a minute."),
            ]),
        ],
    },
}
