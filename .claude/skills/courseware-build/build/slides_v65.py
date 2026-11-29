"""v65 (owner, 29 Nov 2026): the bonus activity becomes an interactive AI transformation dashboard built in Meta Muse as
a Space (KPI cards + project tracker), shared by link on WhatsApp, after tuning Muse's SOUL.md and MEMORY.md.
Facts checked 29 Nov 2026:
- Meta Help Center, "How to manage your Muse data": Soul = who your Muse is (core truths, boundaries, personality),
  Assistant icon -> Identity -> Soul, edit Soul.md directly; Memories: Assistant icon -> Identity -> Memory, edit Memory.md
  directly; Identity.md: Assistant icon -> Identity -> Edit. Ask Muse to forget a topic; reset in Settings -> Data Controls.
- Meta Help Center, "How to customize Muse's personality and memories": undo by asking "Go back to your default personality."
- Meta Newsroom, 6 Nov 2026: Spaces, a custom experience you build inside Muse by describing your idea.
- Owner built and shared Meridian's Space by link on 29 Nov 2026 (opens without a Muse login).
"""
from ccdeck import (header, card, text, icon, circle, box, footer, tip, picture, prompt, flow,
                    ACC, TEAL, CHAR, PANEL, WHITE, INK, MUTED, SOFT, LIGHT, SERIF)
import ccdeck as K
from slides_bi import asset, qr, src, icons

KB = "Bonus · Muse at work"   # v66: dashboard + connectors
MERIDIAN_SPACE = "https://muse.ai/s/meridian-ai-transformation-dashboard-kxl6excsxhcxbma/y7S3e_mQfde8vs5GQAR4Z2mbQbSSdOljvgFAyFKfAIQ"
HELP_DATA = "https://www.meta.com/help/superintelligence/2225571704857152/"
HELP_PERSONALITY = "https://www.meta.com/help/superintelligence/995796179982326/"
SPACES_NEWS = "https://about.fb.com/news/2026/11/introducing-spaces-customize-muse-app/"

SOUL_ADD = ["## When I work on our AI transformation",
            "- Lead with the number, then one line why.",
            "- Ask me before you send, post or share.",
            "- Mark every estimated number.",
            "- Push back on a KPI with no owner/target."]
MEMORY_ADD = ["## Our AI transformation",
              "- Company: [name], [industry], [staff].",
              "- Pilot: [process]; DRI: [role].",
              "- Target: [metric] [from] → [to] by [date].",
              "- KPIs every Monday: [four KPIs].",
              "- Projects: [name, owner, stage, due].",
              "- Never store NRIC, salaries, client names."]
SPACE_PROMPT = "\n".join([
    'Build me a space called "AI Transformation Dashboard"',
    "for [company].",
    "Top row: four KPI cards:",
    "- [main result: baseline → target]",
    "- [adoption %]",
    "- [hours or S$ saved this month]",
    "- [escalations and blocked actions]",
    "Each card: value, target, trend arrow, green/amber/red.",
    "Below: a project tracker with Project, Owner, Stage",
    "(idea / pilot / scale / parked), Due date, Status and",
    "Next step. Let me add, edit and tick off projects.",
    "Use only numbers in my MEMORY.md or pasted here;",
    "mark estimates. No personal data. Easy to read on a phone."])


def bonus_open(D):
    s = D.new(dark=True)
    circle(s, -2.2, 4.3, 3.0, ACC)
    text(s, 0.9, 0.9, 7.6, 0.45, "BONUS TOPIC  ·  SELF-PACED  ·  OPTIONAL", 12.5, ACC, bold=True, autofit=False)
    text(s, 0.85, 1.45, 7.9, 2.0, "Put Muse to Work: Your Dashboard, Your Deals, Your Ride Plan", 34, WHITE, bold=True, font=SERIF, cw=0.52, lh=1.04)
    text(s, 0.9, 3.75, 7.7, 0.9, "A KPI dashboard in a Muse Space, shared on WhatsApp. Then Muse finds a deal and plans your ride.", 19, SOFT, font=SERIF, lh=1.1)
    card(s, 0.9, 4.95, 7.6, 1.6, fill=PANEL, shadow=False)
    text(s, 1.15, 5.08, 7.1, 0.32, "OUTSIDE THE 16 CONTACT HOURS  ·  NOT ASSESSED", 11.5, ACC, bold=True, autofit=False)
    text(s, 1.15, 5.42, 7.1, 1.05, "No coding: tune Muse, describe the dashboard and Muse builds it as a Space. Use your Activity 2 numbers and Activity 3 projects.", 15, WHITE, minpt=11, lh=1.1)
    items = ["See HackerTube: one prompt, one site", "Tune Muse: SOUL.md and MEMORY.md", "Build the dashboard as a Space",
             "Share the link on WhatsApp", "Deal under S$100 + ShopBack cashback", "Grab: plan your ride, you book"]
    rowh = 0.62; ph = 0.4 + len(items) * rowh; py = max(0.55, (7.5 - ph) / 2 - 0.1)
    card(s, 8.95, py, 3.85, ph, fill=PANEL, shadow=False)
    for i, it in enumerate(items):
        yy = py + 0.22 + i * rowh
        text(s, 9.15, yy, 0.45, 0.42, str(i + 1), 17, ACC, bold=True, font=SERIF, autofit=False)
        text(s, 9.6, yy, 3.05, rowh, it, 13, LIGHT, minpt=9.5)
    footer(D, s)
    return s


def soul_memory_where(D):
    s = D.new(); header(D, s, KB + " · Tune Muse", "Tune Muse First: Where SOUL.md and MEMORY.md Live",
                        "Two plain-text files shape every answer Muse gives you. You can open and edit both in the Muse app.")
    steps = [("Open Muse", "The Muse app"), ("Assistant icon", "Tap it"), ("Identity", "Your Muse's profile"),
             ("Soul or Memory", "Opens SOUL.md or MEMORY.md"), ("Edit and save", "Change the text, save")]
    w = 2.25; g = 0.21
    for i, (t, d) in enumerate(steps):
        x = 0.6 + i * (w + g)
        card(s, x, 2.35, w, 1.3, fill=CHAR if i == 3 else WHITE)
        text(s, x + 0.15, 2.45, w - 0.3, 0.3, f"STEP {i + 1}", 11, ACC if i != 3 else "F2B49B", bold=True, autofit=False)
        text(s, x + 0.15, 2.75, w - 0.3, 0.45, t, 17, WHITE if i == 3 else INK, bold=True, font=SERIF, minpt=12)
        text(s, x + 0.15, 3.2, w - 0.3, 0.38, d, 12, SOFT if i == 3 else MUTED, minpt=10)
        if i < 4: K.box(s, x + w + 0.02, 2.85, 0.17, 0.3, fill=ACC, shape=K.MSO_SHAPE.CHEVRON)
    for j, (f, what, put, dk) in enumerate([
            ("SOUL.md", "Who your Muse is: core truths, boundaries, personality.", "How it reports to you, and what it must never do without asking.", True),
            ("MEMORY.md", "Facts about you that Muse has saved. Muse adds to it as you chat.", "Your company, pilot, KPIs and projects, so the dashboard uses your numbers.", False)]):
        x = 0.6 + j * 6.15
        card(s, x, 3.95, 5.95, 2.25, fill=CHAR if dk else WHITE)
        text(s, x + 0.3, 4.08, 5.3, 0.5, f, 22, ACC if not dk else "F2B49B", bold=True, font=K.MONO, autofit=False)
        text(s, x + 0.3, 4.6, 5.4, 0.7, what, 14.5, WHITE if dk else INK, bold=True, minpt=11)
        text(s, x + 0.3, 5.3, 5.4, 0.8, "Put here: " + put, 13.5, SOFT if dk else MUTED, minpt=10)
    tip(D, s, "Ask Muse “Go back to your default personality”, or ask it to forget a topic. Reset is in Settings → Data Controls.", y=6.35, label="UNDO")
    src(D, s, "Meta Help Center: How to manage your Muse data (Soul, Memory, Identity)", HELP_DATA)
    s.notes_slide.notes_text_frame.text = (
        "Paths from Meta Help Center (checked 29 Nov 2026): Soul = Assistant icon, Identity, Soul (edit Soul.md directly); Memories = Assistant icon, "
        "Identity, Memory (edit Memory.md directly); Identity.md (name, vibe, tagline) = Assistant icon, Identity, Edit. Muse also updates MEMORY.md itself. "
        f"Undo: ask 'Go back to your default personality' ({HELP_PERSONALITY}); forget skill: ask Muse to forget a topic; Settings, Data Controls, Reset "
        f"wipes everything and cannot be undone ({HELP_DATA}). Demonstrate on the trainer's Muse first; learners use their own account.")
    return s


def soul_memory_what(D):
    s = D.new(); header(D, s, KB + " · Tune Muse", "What to Write: Rules in SOUL.md, Facts in MEMORY.md",
                        "Add a short section at the end of each file. Then ask Muse what it remembers, to check it took.")
    for j, (lab, lines, dk) in enumerate([("SOUL.md · ADD AT THE END", SOUL_ADD, True), ("MEMORY.md · ADD AT THE END", MEMORY_ADD, False)]):
        x = 0.6 + j * 6.15
        card(s, x, 2.35, 5.95, 3.75, fill=CHAR if dk else WHITE)
        text(s, x + 0.3, 2.5, 5.4, 0.35, lab, 12, "F2B49B" if dk else ACC, bold=True, autofit=False)
        text(s, x + 0.3, 2.95, 5.45, 3.0, "\n".join(lines), 13, WHITE if dk else INK, font=K.MONO, minpt=10, lh=1.15)
    tip(D, s, "Test: ask “What do you remember about our AI transformation?” and “How will you report a KPI to me?”", y=6.3, label="TEST")
    src(D, s, "Meta Help Center: How to customize Muse's personality and memories", HELP_PERSONALITY)
    s.notes_slide.notes_text_frame.text = (
        "Rules (tone, approvals, estimates, pushback) go in SOUL.md; facts (company, pilot, KPIs, projects) go in MEMORY.md. Keep the starter text and add a "
        "section at the end. Business facts only: no NRIC, salaries, customer or colleague personal data. Muse may update MEMORY.md itself, so re-read it "
        "before the CEO meeting. If a learner's Muse starts behaving oddly, remove the added section or ask it to go back to its default personality.")
    return s


def kpi_tracker(D):
    s = D.new(); header(D, s, KB + " · Plan the dashboard", "Four KPI Cards and One Project Tracker",
                        "The cards answer how we are doing. The tracker answers who does what next. If a card does not change a decision, cut it.")
    cards_ = [("MAIN RESULT", "10.7 min", "per request · target ≤11 · was 18"), ("ADOPTION", "77.5%", "of coordinators using the agent"),
              ("COMPLAINTS", "1.7%", "kept at or below 2%"), ("SAFETY", "14", "actions blocked by guardrails")]
    for i, (lab, big, d) in enumerate(cards_):
        r, c = divmod(i, 2); x = 0.6 + c * 2.65; y = 2.35 + r * 1.95
        card(s, x, y, 2.5, 1.8)
        text(s, x + 0.2, y + 0.12, 2.2, 0.3, lab, 11, ACC, bold=True, autofit=False)
        text(s, x + 0.2, y + 0.45, 2.2, 0.65, big, 26, INK, bold=True, font=SERIF, autofit=False)
        text(s, x + 0.2, y + 1.12, 2.2, 0.6, d, 11.5, MUTED, minpt=9)
        box(s, x + 0.2, y + 1.62, 2.1, 0.07, fill=TEAL)
    cols = [("Project", 2.05), ("Owner", 1.75), ("Stage", 0.85), ("Due", 0.85), ("Status", 0.95)]
    x0 = 6.1; y0 = 2.35
    card(s, x0, y0, 6.6, 3.75)
    xx = x0 + 0.2
    for name, w in cols:
        text(s, xx, y0 + 0.15, w, 0.32, name.upper(), 11, ACC, bold=True, autofit=False); xx += w
    rows_ = [("Request triage agent", "Head of Service Desk", "Scale", "Day 90", ("Green", TEAL)),
             ("Monthly client reports", "[name the owner]", "Idea", "Next", ("Amber", "D9A13B")),
             ("Fault predictor", "—", "Parked", "Re-score", ("Grey", "9A958A"))]
    for k, row in enumerate(rows_):
        y = y0 + 0.6 + k * 0.72
        K.line(s, x0 + 0.2, y - 0.08, x0 + 6.4, y - 0.08, color=LIGHT)
        xx = x0 + 0.2
        for (name, w), val in zip(cols, row):
            if name == "Status":
                circle(s, xx, y + 0.1, 0.22, val[1]); text(s, xx + 0.3, y, w - 0.3, 0.45, val[0], 12.5, INK, anchor="m", autofit=False)
            else:
                text(s, xx, y, w - 0.08, 0.5, val, 12.5, INK, bold=name == "Project", anchor="m", minpt=10)
            xx += w
    tip(D, s, "Meridian's numbers (fictitious). Yours come from your Activity 2 plan and your Activity 3 board, via MEMORY.md.", y=6.35)
    return s


def space_brief(D):
    return prompt(D, KB + " · Brief Muse", "Describe the Dashboard and Muse Builds the Space", SPACE_PROMPT,
                  sub="Type or say it in a Muse chat. Muse builds a Space you can open, edit and keep improving by chatting.",
                  side=[("target", "Say who it is for", "The CEO and the project team, every Monday."),
                        ("eyecheck", "Only your numbers", "Muse uses MEMORY.md and what you paste."),
                        ("lock", "No personal data", "Totals and rates, never names or NRIC.")],
                  label="PROMPT TEMPLATE · replace the [brackets]")


def build_share(D):
    s = flow(D, KB + " · Build and share", "Tune, Describe, Check, Refine, Share", [
        ("wand", "Tune Muse", "SOUL.md rules and MEMORY.md facts in place."),
        ("chat", "Describe the space", "Paste the brief in a Muse chat."),
        ("eye", "Check every number", "Compare each card with its source."),
        ("edit", "Refine by chatting", "“Sort projects by due date”, “flag overdue in red”."),
        ("send", "Share the link", "Post the space's share link in your team's WhatsApp group.")],
        sub="Anyone with the link can open the space without a Muse account. Share it only with the people who should see these numbers.")
    s.notes_slide.notes_text_frame.text = (
        "Spaces: Meta Newsroom, 6 Nov 2026 (" + SPACES_NEWS + "). Sharing by link: the trainer shared Meridian's Space on 29 Nov 2026 and the link opened "
        "without a Muse login (next slide). Before posting the link, check the numbers are approved for that audience; a WhatsApp group can forward it.")
    return s


def meridian_space(D):
    s = D.new(); header(D, s, KB + " · Worked example", "Meridian's Space: KPI Cards and a Tracker, Shared by Link",
                        "Built in Muse and shared as a link. Open it on your phone: no Muse account needed to view.")
    picture(s, asset("screenshots", "meridian-muse-space.png"), 0.6, 2.3, maxw=8.9, maxh=4.4)
    s.shapes[-1].click_action.hyperlink.address = MERIDIAN_SPACE
    card(s, 9.8, 2.3, 2.9, 4.4, fill=CHAR)
    qr(s, MERIDIAN_SPACE, 10.4, 2.55, 1.7, dark=True)
    t = text(s, 9.95, 4.42, 2.6, 0.55, "Open Meridian's Space", 13, "7FB8B6", bold=True, align="c", autofit=False)
    t.click_action.hyperlink.address = MERIDIAN_SPACE
    text(s, 9.95, 5.02, 2.6, 1.5, "Four KPI cards on top, the tracker below. Meridian is fictitious; the figures are synthetic.", 12.5, SOFT, align="c", minpt=9.5)
    s.notes_slide.notes_text_frame.text = (f"Meridian's Space, built and shared from the trainer's Muse on 29 Nov 2026: {MERIDIAN_SPACE} . "
                                           "Scan the QR or click the screenshot. Point out the KPI cards, the progress bars and the tracker filters.")
    return s


def review(D):
    return icons(D, KB + " · Review before sharing", "Check the Space Before You Post the Link", [
        ("file", "Every number has a source", "Plan, board or system, with a date"),
        ("gauge", "Targets match the plan", "No target quietly moved"),
        ("lock", "No personal data", "Totals and rates only"),
        ("users", "Right people only", "The WhatsApp group that decides")], cols=4,
        sub="Anyone with the link can open the space. Post it only where the numbers may be seen.")


def bonus(D, C, mark, karpathy, karpathy_prompt):
    mark("bonus")
    bonus_open(D)
    karpathy(D, KB)
    karpathy_prompt(D, KB)
    import slides_v66   # v66: the trainer's HackerTube + the Muse rebuild prompt
    slides_v66.add(D, KB)
    soul_memory_where(D)
    soul_memory_what(D)
    kpi_tracker(D)
    space_brief(D)
    build_share(D)
    meridian_space(D)
    review(D)
    slides_v66.connectors_setup(D, KB)   # v66 (owner): ShopBack + Grab connectors
    slides_v66.connectors_try(D, KB)
