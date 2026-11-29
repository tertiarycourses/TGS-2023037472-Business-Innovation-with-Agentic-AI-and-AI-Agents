"""v66 (owner, 29 Nov 2026): the trainer's own HackerTube after Karpathy's, with the README screenshot, the live link and a
prompt that rebuilds it with Meta Muse (owner: "the prompt can be use meta muse to create").
Facts checked 29 Nov 2026:
- github.com/alfredang/hackertube README (29 Nov 2026, after the YouTube Data API update): 10,894 videos recommended by at least two different HN users, 38,780 HN comments,
  2007-2026, 112 topics in 15 areas; Claude Sonnet read 15,590 candidate videos; static site (vanilla JS/CSS/JSON, hash
  routing); site/data/ is committed; run with `cd hackertube/site && python3 -m http.server 8811`; GitHub Actions workflow
  .github/workflows/deploy-pages.yml publishes site/ to GitHub Pages; the full from-scratch prompt is in the README.
- https://alfredang.github.io/hackertube/ returns 200.
- Composio, "How to connect GitHub to Muse": Muse adds GitHub as a custom connector (MCP) and can then create repositories
  and commit files. Turning Pages on may need the repo owner's click, so the prompt asks Muse to say so.
- Screenshot: the live site, 29 Nov 2026 (footer: 10,894 videos), uploader names blurred (third-party names rule).
"""
from ccdeck import (header, card, text, circle, picture, prompt,
                    ACC, CHAR, WHITE, INK, MUTED, SOFT, LIGHT, SERIF)
import ccdeck as K
from slides_bi import asset, qr, links_row

HT_LIVE = "https://alfredang.github.io/hackertube/"
HT_REPO = "https://github.com/alfredang/hackertube"
HT_README_PROMPT = HT_REPO + "#build-your-own-with-claude"
MUSE_GITHUB = "https://composio.dev/toolkits/github/framework/muse"

REBUILD_PROMPT = "\n".join([
    "Rebuild HackerTube, a YouTube-style site of videos",
    "recommended in Hacker News comments, for me.",
    "Start from github.com/alfredang/hackertube:",
    "site/ is ready (static HTML, JS, CSS and JSON).",
    "1. Copy it into a new GitHub repo of mine",
    "   called [my-hackertube].",
    "2. Run site/ on http://localhost:8811",
    "   (python3 -m http.server 8811). Check the home",
    "   page, a watch page and the ? shortcuts.",
    "3. Publish site/ on GitHub Pages with the repo's",
    "   Actions workflow. If I must switch Pages on,",
    "   tell me the clicks. Send me the live link.",
    "4. Make it mine: [name, colours, one topic].",
    "Ask me before anything goes public."])


def hackertube_ours(D, KB):
    s = D.new()
    header(D, s, KB + " · Our build", "We Rebuilt HackerTube: 10,894 Videos, Live",
           "Same idea as Karpathy's, built with Claude and published on GitHub Pages. Open it on your phone now.")
    picture(s, asset("bonus", "hackertube-alfredang.png"), 0.6, 2.3, maxw=8.5, maxh=4.3)
    s.shapes[-1].click_action.hyperlink.address = HT_LIVE
    card(s, 9.45, 2.3, 3.25, 4.3, fill=CHAR)
    qr(s, HT_LIVE, 10.33, 2.5, 1.5, dark=True)
    t = text(s, 9.55, 4.12, 3.05, 0.4, "Open HackerTube", 14, "7FB8B6", bold=True, align="c", autofit=False)
    t.click_action.hyperlink.address = HT_LIVE
    for i, (big, lab) in enumerate([("38,780", "HN comments recommend them"), ("112", "topics in 15 areas, 2007-2026"),
                                    ("0", "accounts: For You runs in your browser")]):
        y = 4.6 + i * 0.64
        text(s, 9.65, y, 1.25, 0.5, big, 19, ACC, bold=True, font=SERIF, autofit=False)
        text(s, 10.85, y + 0.04, 1.8, 0.56, lab, 10.5, SOFT, minpt=8.5, lh=1.0)
    links_row(s, [("Live: alfredang.github.io/hackertube", HT_LIVE), ("Code + README: github.com/alfredang/hackertube", HT_REPO),
                  ("Idea: Karpathy, 31 Oct 2026", "https://karpathy.bearblog.dev/hacker-tube/")])
    s.notes_slide.notes_text_frame.text = (
        "The trainer's own HackerTube: " + HT_LIVE + " (code and README: " + HT_REPO + "). Facts from the README (29 Nov 2026): 10,894 videos "
        "recommended by at least two different HN users, 38,780 HN comments, 2007-2026, 112 topics in 15 areas. Claude Sonnet read "
        "15,590 candidate videos with their HN comments and kept only genuine recommendations. Static site, no server, no accounts: "
        "For You is computed in the browser from what you watch, like and hide. Cards use the mid-video frame, not the clickbait "
        "thumbnail. Press ? on the site for the keyboard shortcuts. Uploader names in the screenshot are blurred. "
        "Ask: what would your team's version show, and whose recommendations would it trust?")
    return s


def hackertube_prompt(D, KB):
    s = prompt(D, KB + " · Rebuild it", "Rebuild HackerTube with One Prompt to Muse", REBUILD_PROMPT,
                  sub="Connect GitHub to Muse, paste the prompt and Muse copies, checks and publishes the site. You sign off.",
                  side=[("plug", "Connect GitHub first", "Add GitHub as a Muse custom connector; Muse can then create repos and commit."),
                        ("terminal", "Localhost = your laptop", "Step 2 needs an agent on your machine, e.g. Claude Code. Muse alone: skip it."),
                        ("file", "From scratch?", "The README prompt rebuilds the data too: 1-2 hours.")],
                  label="PROMPT · the from-scratch version is in the repo README · click", url=HT_README_PROMPT)
    from slides_bi import src
    src(D, s, "Composio, How to connect GitHub to Muse (custom connector: create repositories, commit files) · HackerTube README", MUSE_GITHUB)
    return s


def notes_prompt(s):
    s.notes_slide.notes_text_frame.text = (
        "Quick route: the repo already holds the built data (site/data/), so the agent only copies, runs and publishes. "
        "Muse: add GitHub as a custom connector first (Composio guide: " + MUSE_GITHUB + "); Muse can then create a repo and "
        "commit files. The repo's GitHub Actions workflow (deploy-pages.yml) publishes site/ to Pages on every push; the "
        "repo owner may need to switch Pages to 'GitHub Actions' in Settings > Pages. Localhost (step 2) needs an agent that "
        "runs on the learner's own computer, such as Claude Code; in Muse alone, skip step 2. The README's 'Build your own "
        "with Claude' prompt rebuilds everything from the Hacker News data (about 1-2 hours, mostly data steps).")


def add(D, KB):
    hackertube_ours(D, KB)
    notes_prompt(hackertube_prompt(D, KB))


# ------------------------------------------------------------------ v66 (owner): Muse connectors in the bonus
# Facts checked 29 Nov 2026:
# - Meta Newsroom, 27 Oct 2026, "Muse Is Now Available in Singapore": early local connector partners Shopee, Grab, Singapore Airlines,
#   Agoda, ShopBack, Klook, Trip.com, Lazada. Grab: plan grocery shopping and dining through GrabMart and GrabDineOut. ShopBack: earn
#   cashback on travel and shopping, claim in-store dining deals. Muse compares prices before buying on Shopee or Lazada. Muse checks
#   with you before sensitive actions such as a purchase.
# - Meta Help Center, "How Muse works with Connectors": ask Muse ("Connect my Gmail") or Settings -> Connectors -> Connect -> read ->
#   Continue -> any login; change when Muse asks for approval in Settings; disconnect any time in Settings -> Connectors.
# - Ride booking through the Grab connector is NOT in Meta's sources (owner asked for a taxi): v66 QA -> Muse plans the ride, the learner books it in
#   the Grab app. Price comparison is Shopee/Lazada; ShopBack adds the cashback (owner asked 'ShopBack, compare prices').
SG_NEWS = "https://about.fb.com/news/2026/10/muse-is-now-available-in-singapore-the-worlds-first-personal-ai-agent-built-for-everyone/"
HELP_CONNECT = "https://www.meta.com/help/superintelligence/1687253048996149/"
SHOPBACK_PROMPT = "\n".join([
    "Compare [wireless earbuds] under S$100",
    "on Shopee and Lazada: three options.",
    "Then check ShopBack for cashback.",
    "Table: store, price, cashback, price",
    "after cashback. Recommend one, say why.",
    "Do not buy anything."])
GRAB_PROMPT = "\n".join([
    "Plan my ride with Grab from [pickup]",
    "to [drop-off] at [time]: car options,",
    "fare estimate and the pickup point.",
    "Do not book. I will book it in the",
    "Grab app after I check the fare."])


def connectors_setup(D, KB):
    from ccdeck import flow
    s = flow(D, KB + " · Connect apps", "Connect Shopee, ShopBack and Grab From Settings", [
        ("gear", "Open Settings", "In the Muse app, tap Settings, then Connectors."),
        ("plug", "Tap Connect", "Next to Shopee or Lazada, ShopBack and Grab. Read what each can do."),
        ("check", "Tap Continue", "Authorise the connection."),
        ("login", "Log in", "Sign in to each app's account."),
        ("hand", "Keep approvals on", "Muse checks with you before a purchase. Keep it that way.")],
        sub="Or just ask: “Connect my Grab.” Disconnect any time in Settings → Connectors. In Singapore since 27 Oct 2026.")
    from slides_bi import src
    src(D, s, "Meta Help Center, How Muse works with Connectors · Meta Newsroom, Muse in Singapore, 27 Oct 2026", HELP_CONNECT)
    s.notes_slide.notes_text_frame.text = (
        "Steps from the Meta Help Center (" + HELP_CONNECT + "): ask Muse, or Settings > Connectors > Connect > read > Continue > any login. "
        "You can change when Muse asks for approval in Settings; leave approval on for anything that spends money. Singapore partners at launch "
        "(Meta Newsroom, 27 Oct 2026, " + SG_NEWS + "): Shopee, Grab, Singapore Airlines, Agoda, ShopBack, Klook, Trip.com and Lazada. "
        "Meta describes Grab for GrabMart and GrabDineOut, and ShopBack for cashback and dining deals.")
    return s


def connectors_try(D, KB):
    s = D.new(); header(D, s, KB + " · Try two errands", "Let Muse Find a Deal Under S$100, Then Plan Your Ride",
                        "Muse does the legwork; you approve anything that costs money, and you book the ride yourself.")
    for j, (lab, title, body, note) in enumerate([
            ("SHOPEE / LAZADA + SHOPBACK", "The best deal under S$100", SHOPBACK_PROMPT, "Meta: Muse compares prices on Shopee or Lazada; ShopBack adds cashback. Check its terms."),
            ("GRAB · PLAN THE RIDE", "A taxi to your next meeting", GRAB_PROMPT, "Meta lists Grab for GrabMart and GrabDineOut, not rides. Muse plans; you book in Grab.")]):
        x = 0.6 + j * 6.15
        card(s, x, 2.3, 5.95, 4.15, fill=CHAR)
        text(s, x + 0.3, 2.45, 5.4, 0.32, lab, 12, ACC, bold=True, autofit=False)
        text(s, x + 0.3, 2.8, 5.4, 0.45, title, 20, WHITE, bold=True, font=SERIF, autofit=False)
        text(s, x + 0.3, 3.35, 5.4, 2.2, body, 14, "F1EDE4", font=K.MONO, minpt=10, cw=0.66, lh=1.08)
        text(s, x + 0.3, 5.6, 5.4, 0.75, note, 12, SOFT, minpt=9.5)
    links_row(s, [("Meta Newsroom: Muse in Singapore with Grab and ShopBack, 27 Oct 2026", SG_NEWS),
                  ("Meta Help Center: connectors", HELP_CONNECT)])
    s.notes_slide.notes_text_frame.text = (
        "Meta's launch post (27 Oct 2026): Muse can research products and compare prices before buying on Shopee or Lazada; ShopBack gives cashback "
        "on travel and shopping and in-store dining deals; Grab covers GrabMart and GrabDineOut. The prompt compares Shopee and Lazada under S$100, "
        "adds the ShopBack cashback, and does not buy. Ride booking is not in Meta's sources, so Muse only plans the ride and the learner books it "
        "in the Grab app after checking the fare and pickup point. Link back to Topic 3 E (Evaluate): permission control, authorise the verb, not just the agent.")
    return s


# ------------------------------------------------------------------ v66 (owner): Topic 3, the picture of AI transformation
def success_pitfalls(D):
    """v66 (owner, 29 Nov 2026): success factors and pitfalls for each component, so the picture of AI transformation is clear before
    the detail. Every line restates a point taught later in Topic 3 (no new figures)."""
    from ccdeck import table
    s = table(D, "Topic 3 · Success factors", "What Works, and the Trap Beside It, Component by Component",
              ["Component", "What successful firms do", "The pitfall that stalls it"], [
        ["S Story · buy-in", "The CEO says why, what changes and what does not; staff are asked what the plan misses", "Awareness campaigns and slogans while staff fear for their jobs"],
        ["C Commanders · leaders", "A visible sponsor; one DRI per outcome; autonomy earned stage by stage", "The sponsor launches and disappears; nobody owns the result; big-bang rollout"],
        ["A Augment people · jobs", "Jobs redesigned around decisions; coaching; training on real work", "Tools handed out, jobs unchanged; prompt classes instead of judgement"],
        ["L Loop information · process", "AI written into the procedure; a register of agents; feedback acted on", "Know-how lives in one enthusiast's chats and leaves with them"],
        ["E Evaluate · control", "Guardrails, access rules and a token budget; a day-90 decision on the numbers", "Shadow AI, a token bill nobody owns, no stop rule"]],
              colw=[2.6, 4.9, 4.6], size=12.5, hi_col=1,
              sub="Five components, five ways to win, five ways to stall. Find your company's weakest row: the diagnostic comes next.")
    s.notes_slide.notes_text_frame.text = (
        "The success factors and pitfalls in one table; each row is taught in its SCALE section after the diagnostic. Ask: which row is your "
        "company's weakest today? Keep the answer for the readiness diagnostic and the recap poll at the end of Topic 3.")
    return s
