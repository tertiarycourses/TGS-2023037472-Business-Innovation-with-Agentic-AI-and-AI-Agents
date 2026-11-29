"""v54 (owner, 23 Nov 2026): DRI pages, coaching profiles, ontology and other Topic 3 pages.
v69 (owner, 30 Nov 2026): the six AI security principle pages moved to one page in slides_v69.py.

Content and incidents follow TGS-2025052468 Agentic AI Applications with Claude Code (deck v30 slides 80 and 84-89,
LG 3.3 AI Security), rewritten for business leaders: no settings.json, the same incidents and visual structures.
Sources (as cited there): Bloomberg, 2 May 2023 (Samsung); Fortune, 23 Jul 2025 (Replit / SaaStr);
Moffatt v. Air Canada, 2024 BCCRT 149; PDPC, Guide on Managing and Notifying Data Breaches under the PDPA;
anthropic.com/glasswing, 7 Apr 2026 (Claude Mythos Preview); Google Workspace Gmail API scopes.
"""
import ccdeck as K
from ccdeck import (header, card, text, rich, icon, line, circle, box, footer, tip,
                    ACC, TEAL, PLUM, CHAR, PANEL, WHITE, INK, MUTED, SOFT, LIGHT, SERIF, MONO, DIM)

AMBER = "D9A13B"
RED = "C2603F"
CREAM = "F3EEE6"

# ------------------------------------------------------------------ DRI (owner, 23 Nov 2026: "the part on the DRI is missing")
# v52 had a DRI org-chart slide plus a concept card; v53 cut the slide and left only the text card. WA Q5 asks for
# "the role of the DRI", so v55 teaches it in three designed pages right after the outcome org chart.
# Sources: Fortune, "How Apple works: inside the world's biggest startup" (May 2011: DRIs at Apple; QA v55: supports use, not coinage);
# GitLab Handbook, "Directly Responsible Individuals (DRI)" (handbook.gitlab.com, checked 23 Nov 2026).
KD = "Topic 3 · C Commanders · The future organisation · DRI"


def _person(s, x, y, d, fill):
    icon(s, "user", x, y, d, fill=fill)


def dri_meet(D):
    s = D.new(); header(D, s, KD, "One Outcome, One Name: Meet the DRI",
                        "Made famous at Apple: every task carries a person's name. Agents can do the work; they cannot answer for it.")
    # before / after panel
    card(s, 0.6, 2.3, 7.55, 2.45)
    text(s, 0.85, 2.42, 3.3, 0.3, "WITHOUT A DRI", 10, RED, bold=True, autofit=False)
    text(s, 4.55, 2.42, 3.3, 0.3, "WITH A DRI", 10, TEAL, bold=True, autofit=False)
    line(s, 4.35, 2.5, 4.35, 4.6, K.RULE, 1.0)
    for i in range(5):                                   # a committee around a question mark
        _person(s, 0.8 + i * 0.66, 2.95, 0.5, MUTED)
    circle(s, 1.9, 3.6, 0.55, RED)
    text(s, 1.9, 3.6, 0.55, 0.55, "?", 20, WHITE, bold=True, align="c", anchor="m", autofit=False)
    text(s, 0.8, 4.18, 3.4, 0.5, "Five owners means no owner. “The AI did it.”", 12, INK, minpt=9, lh=1.0)
    _person(s, 5.75, 2.82, 0.62, ACC)                     # one name, a mixed team below
    icon(s, "flag", 6.22, 2.76, 0.3, fill=CHAR)
    team = [("robot", ACC), ("robot", ACC), ("user", TEAL), ("robot", ACC), ("user", TEAL)]
    for j, (ic, col) in enumerate(team):
        x = 4.62 + j * 0.66
        line(s, 6.06, 3.44, x + 0.2, 3.62, K.MUTED, 1.0)
        icon(s, ic, x, 3.62, 0.4, fill=col)
    text(s, 4.55, 4.18, 3.5, 0.5, "One name answers. People and agents do the volume.", 12, INK, minpt=9, lh=1.0)
    # definition
    card(s, 8.4, 2.3, 4.3, 2.45, fill=CHAR)
    text(s, 8.65, 2.42, 3.9, 0.3, "DIRECTLY RESPONSIBLE INDIVIDUAL", 10, ACC, bold=True, autofit=False)
    text(s, 8.65, 2.78, 3.85, 1.1, "The one named person accountable for an outcome, with the rights to deliver it.",
         17, WHITE, font=SERIF, minpt=12, lh=1.05)
    text(s, 8.65, 3.95, 3.85, 0.7, "Agents bring capability.\nThe DRI brings accountability.", 13, SOFT, bold=True, minpt=10, lh=1.05)
    # three properties
    props = [("user", "Singular", "One named person. Not a committee, not a department, not “the AI team”."),
             ("target", "Accountable", "Owns the outcome, not just the task. Answers when the agent gets it wrong."),
             ("gavel", "Empowered", "Holds decision and resource rights, commands the agent team, can press stop.")]
    w = (12.1 - 0.3) / 3
    for i, (ic, t, d) in enumerate(props):
        x = 0.6 + i * (w + 0.15)
        card(s, x, 4.95, w, 1.3)
        icon(s, ic, x + 0.18, 5.12, 0.5, fill=ACC)
        text(s, x + 0.82, 5.08, w - 0.95, 0.4, t, 16, INK, bold=True, font=SERIF, autofit=False)
        text(s, x + 0.82, 5.45, w - 0.95, 0.75, d, 11.5, MUTED, minpt=9, lh=1.05)
    tip(D, s, "GitLab runs its company handbook on DRIs: the DRI consults the people affected, then makes the final call.", y=6.38)
    text(s, 0.6, 6.78, 12.1, 0.25, "Sources: Fortune, “How Apple works” (May 2011) · GitLab Handbook, Directly Responsible Individuals",
         8, MUTED, autofit=False)
    return s


def dri_charter(D):
    s = D.new(); header(D, s, KD + " at Meridian", "Meridian's DRI Charter: One Page, One Owner",
                        "Write the DRI's rights down. An owner without a budget, rule changes or a stop button is a scapegoat, not a DRI.")
    rows = [("OUTCOME", "Handling time from 18 to ≤11 minutes by day 90; complaints ≤2%"),
            ("DRI", "Head of Service Desk  ·  backup: the senior coordinator"),
            ("AGENT TEAM", "Triage agent drafts tickets; SLA agent flags late jobs; 2 coordinators review"),
            ("DECISION RIGHTS", "Changes routing rules and the playbook; decides what the agent may draft"),
            ("RESOURCE RIGHTS", "SGD 39,000 year-1 budget; system access granted through IT"),
            ("STOP BUTTON", "Pauses the agent if rework tops 20% for two weeks"),
            ("BOUNDARIES", "Coordinators approve every dispatch; tenant-data questions go to the DPO"),
            ("RHYTHM", "Daily 8:00 exceptions brief · weekly review · monthly dashboard to the CEO")]
    card(s, 0.6, 2.3, 8.15, 3.95)
    for i, (k, v) in enumerate(rows):
        y = 2.4 + i * 0.47
        if i % 2 == 0: box(s, 0.7, y, 7.95, 0.44, fill=CREAM)
        text(s, 0.85, y + 0.02, 1.95, 0.4, k, 10, ACC if k != "STOP BUTTON" else RED, bold=True, anchor="m", autofit=False)
        text(s, 2.85, y + 0.02, 5.75, 0.4, v, 12, INK, bold=(k == "DRI"), anchor="m", autofit=False)   # one size for every row (QA v55)
    card(s, 9.0, 2.3, 3.7, 2.2, fill=CHAR)
    icon(s, "scale", 9.22, 2.48, 0.5, fill=ACC)
    text(s, 9.85, 2.5, 2.75, 0.5, "Rights match the responsibility", 13.5, WHITE, bold=True, font=SERIF, minpt=10, lh=1.0, anchor="m")
    text(s, 9.22, 3.12, 3.3, 1.3, "If the DRI owns handling time, the DRI must also be able to change the rules, spend the budget and stop the agent.",
         12, SOFT, minpt=9.5, lh=1.08)
    card(s, 9.0, 4.65, 3.7, 1.6, fill=CREAM, shadow=False)
    text(s, 9.2, 4.75, 3.35, 0.3, "YOUR ACTIVITY 3 BOARD", 10, ACC, bold=True, autofit=False)
    text(s, 9.2, 5.07, 3.35, 1.12, "Block C · DRIs & Agent Teams asks for exactly this: one name, decision rights, resource rights, boundaries.",
         12, INK, minpt=9.5, lh=1.06)
    tip(D, s, "Every agent in the capability register has an owner and a backup owner. A row that names a team instead of a person has no DRI yet.", y=6.38)
    return s


def dri_does(D):
    s = D.new(); header(D, s, KD, "What a DRI Does, and What a DRI Does Not Do",
                        "Not a hero who does all the work. Not a manager who signs whatever the agent drafts.")
    cols = [("check", TEAL, "A DRI DOES", [
                ("users", "Consult the people affected, then make the final call"),
                ("target", "Set the agents' goal, limits and checks"),
                ("eye", "Read the exceptions and sample the agents' work every week"),
                ("megaphone", "Answer for the result, good or bad, and report back")]),
            ("stop", RED, "A DRI DOES NOT", [
                ("tool", "Do all the work alone"),
                ("pause", "Wait for consensus before deciding"),
                ("thumbs", "Rubber-stamp whatever the agent drafts"),
                ("robot", "Say “the AI did it” when something goes wrong")])]
    for c, (hic, col, head, items) in enumerate(cols):
        x = 0.6 + c * 6.15
        card(s, x, 2.3, 5.95, 3.2)
        icon(s, hic, x + 0.22, 2.42, 0.5, fill=col)
        text(s, x + 0.85, 2.47, 4.8, 0.4, head, 14, col, bold=True, anchor="m", autofit=False)
        for i, (ic, t) in enumerate(items):
            y = 3.08 + i * 0.6
            icon(s, ic, x + 0.3, y + 0.04, 0.4, fill=CHAR if c == 0 else MUTED)
            text(s, x + 0.88, y, 4.9, 0.5, t, 14, INK, anchor="m", minpt=10, lh=1.0)
    card(s, 0.6, 5.68, 12.1, 0.62, fill=CHAR)
    rich(s, 0.85, 5.7, 11.7, 0.58, [[("TEST YOUR BOARD   ", dict(color=ACC, bold=True, size=13)),
         ("Write one person's name next to every outcome. A team, a committee or “the AI” means you have no DRI yet.",
          dict(color=WHITE, size=14, font=SERIF))]], anchor="m")
    tip(D, s, "Bias and Blame (Topic 3 · E) shows what happens when no one owns an agent's decision.", y=6.42)
    return s


def dri(D):
    """Three DRI pages: concept, Meridian's charter, does / does not (v55)."""
    first = dri_meet(D)
    dri_charter(D); dri_does(D)
    return first


def future_org(D):
    """v55 (owner): open Topic 3 with the future organisation: flatter, people + agents, projects driven by DRIs."""
    s = D.new(); header(D, s, "Topic 3 · C Commanders · The future organisation", "Fewer Layers, Mixed Teams, Projects Driven by DRIs",
                        "When agents take the relaying, reporting and first drafts, the layers that only pass work along thin out.")
    # TODAY: a tall pyramid of relay layers
    card(s, 0.6, 2.3, 4.6, 2.75)
    text(s, 0.85, 2.4, 4.1, 0.3, "TODAY · MANY LAYERS, WORK RELAYED", 10, MUTED, bold=True, autofit=False)
    for r, n in enumerate([1, 2, 3, 4, 6, 8]):
        y = 2.8 + r * 0.33; w_ = 0.32; g = 0.12; tot = n * w_ + (n - 1) * g; x0 = 2.9 - tot / 2
        for k in range(n):
            box(s, x0 + k * (w_ + g), y, w_, 0.22, fill=SOFT if r < 5 else LIGHT, line=K.RULE)
    text(s, 0.85, 4.8, 4.1, 0.25, "Status climbs up, instructions trickle down", 10.5, MUTED, align="c", autofit=False)
    text(s, 5.3, 3.35, 0.5, 0.6, "→", 30, ACC, bold=True, align="c", autofit=False)
    # TOMORROW: sponsor, DRIs, mixed teams
    card(s, 5.9, 2.3, 6.8, 2.75)
    text(s, 6.15, 2.4, 6.3, 0.3, "AI-NATIVE · THREE LAYERS, ONE NAME PER PROJECT", 10, TEAL, bold=True, autofit=False)
    icon(s, "star", 9.05, 2.72, 0.5, fill=CHAR)
    text(s, 9.6, 2.78, 2.8, 0.4, "CEO · AI sponsor", 12, INK, bold=True, autofit=False)
    projects = ["Handling time", "Client retention", "First-time fix"]
    for j, pj in enumerate(projects):
        x = 6.25 + j * 2.12
        line(s, 9.3, 3.22, x + 0.95, 3.45, K.MUTED, 1.0)
        card(s, x, 3.45, 1.9, 0.5, fill=CREAM, shadow=False)
        icon(s, "flag", x + 0.08, 3.52, 0.36, fill=ACC)
        text(s, x + 0.5, 3.47, 1.38, 0.46, "DRI · " + pj, 10, INK, bold=True, anchor="m", minpt=8, lh=1.0)
        for k, (ic, col) in enumerate([("user", TEAL), ("robot", ACC), ("robot", ACC), ("user", TEAL)]):
            line(s, x + 0.95, 3.95, x + 0.2 + k * 0.45 + 0.16, 4.12, K.MUTED, 0.75)
            icon(s, ic, x + 0.2 + k * 0.45, 4.12, 0.32, fill=col)
    text(s, 6.15, 4.6, 6.3, 0.3, "People judge and decide; agents do the volume; one DRI owns each project", 10.5, MUTED, align="c", autofit=False)
    # three shifts
    shifts = [("layers", "Fewer layers", "Agents absorb the relay work: status reports, hand-offs, first drafts, follow-ups."),
              ("users", "People + agents, one team", "Every team mixes staff and agents. People set goals, judge exceptions and own clients."),
              ("flag", "Projects driven by DRIs", "Each project has one named owner with the rights, budget and stop button to deliver it.")]
    w = (12.1 - 0.3) / 3
    for i, (ic, t, d) in enumerate(shifts):
        x = 0.6 + i * (w + 0.15)
        card(s, x, 5.2, w, 1.1, fill=CHAR if i == 2 else WHITE)
        icon(s, ic, x + 0.16, 5.33, 0.46, fill=ACC)
        text(s, x + 0.75, 5.27, w - 0.85, 0.36, t, 14.5, WHITE if i == 2 else INK, bold=True, font=SERIF, autofit=False)
        text(s, x + 0.75, 5.62, w - 0.85, 0.65, d, 11, SOFT if i == 2 else MUTED, minpt=8.5, lh=1.03)
    tip(D, s, "This is where Topic 3 ends up. First, Meridian's version of it; then the challenges that stop most companies getting there.", y=6.42)
    return s


# --- v56 (owner, 23 Nov 2026): ontology-driven agents, Topic 3 Part D (L: build AI into the workflow) ---
KO = "Topic 3 · L Loop information · Ontology-driven agents"


def _node(s, x, y, w, h, ic, title, sub, fill, col):
    box(s, x, y, w, h, fill=fill, line=col, lw=1.25, shape=K.MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.12)
    icon(s, ic, x + 0.1, y + (h - 0.4) / 2, 0.4, fill=col)
    text(s, x + 0.56, y + 0.06, w - 0.62, h - 0.12 if not sub else 0.34, title, 11.5, INK, bold=True, anchor="m" if not sub else "t",
         minpt=9, lh=1.0, autofit=False)
    if sub:
        text(s, x + 0.56, y + 0.38, w - 0.62, h - 0.42, sub, 8.5, MUTED, minpt=7, lh=1.0, autofit=False)


def ontology_loop(D):
    s = D.new(); header(D, s, KO, "Ontology-Driven Agents: Your Company Map Checks Every Move",
                        "A plain agent writes a query that looks right and is still wrong. An ontology-driven agent checks it against how your business fits together.")
    # the loop diagram (redrawn): ontology on top feeds query generation and enforcement
    card(s, 0.6, 2.3, 7.9, 3.95)
    G, Y, P, R, B_ = "E8F3EC", "FBF1DC", "EFEAF6", "F8E6E1", "E6EEF7"
    _node(s, 2.75, 2.45, 3.4, 0.72, "network", "Ontology", "Entities · relationships · constraints", P, PLUM)
    _node(s, 0.75, 3.75, 1.55, 0.72, "user", "User intent", None, B_, "4A78A8")
    _node(s, 2.65, 3.75, 1.75, 0.72, "brain", "Query generation", None, "E3F2F1", TEAL)
    _node(s, 4.65, 3.75, 2.0, 0.72, "shield", "Ontology check", "Validation and control", Y, AMBER)
    _node(s, 7.15, 3.75, 1.2, 0.72, "chart", "Result", None, G, "3F8F5A")
    _node(s, 4.55, 5.15, 2.2, 0.72, "chat", "Feedback", "Exact rule broken, machine-readable", R, RED)
    line(s, 4.45, 3.17, 4.45, 3.4, PLUM, 1.25, dash=True)          # ontology feeds both boxes
    line(s, 3.52, 3.4, 5.65, 3.4, PLUM, 1.25, dash=True)
    line(s, 3.52, 3.4, 3.52, 3.75, PLUM, 1.25, arrow=True, dash=True)
    line(s, 5.65, 3.4, 5.65, 3.75, PLUM, 1.25, arrow=True, dash=True)
    line(s, 2.3, 4.11, 2.65, 4.11, CHAR, 1.5, arrow=True)
    line(s, 4.4, 4.11, 4.65, 4.11, CHAR, 1.5, arrow=True)
    line(s, 6.65, 4.11, 7.15, 4.11, "3F8F5A", 1.75, arrow=True)
    text(s, 6.62, 3.82, 0.55, 0.25, "Valid", 8.5, "3F8F5A", bold=True, align="c", autofit=False)
    line(s, 5.65, 4.47, 5.65, 5.15, RED, 1.5, arrow=True)
    text(s, 5.72, 4.65, 0.8, 0.25, "Invalid", 8.5, RED, bold=True, autofit=False)
    line(s, 4.55, 5.51, 3.52, 5.51, RED, 1.5)                      # feedback returns to query generation
    line(s, 3.52, 5.51, 3.52, 4.47, RED, 1.5, arrow=True)
    text(s, 0.8, 5.25, 2.6, 0.85, "The agent fixes its own query until the ontology accepts it. Nothing wrong reaches you.", 10.5, MUTED,
         minpt=8.5, lh=1.05)
    # definition
    card(s, 8.75, 2.3, 3.95, 2.2, fill=CHAR)
    text(s, 9.0, 2.42, 3.5, 0.3, "ONTOLOGY-DRIVEN AGENT", 10, ACC, bold=True, autofit=False)
    text(s, 9.0, 2.78, 3.5, 1.65, "An AI agent that reasons, writes queries and acts through a structured model of your business, "
         "not through raw tables or patterns alone.", 14, WHITE, font=SERIF, minpt=11, lh=1.05)
    parts = [("ENTITIES", "What exists: client, building, contract, job, technician"),
             ("RELATIONSHIPS", "How they link: a job sits in a building under one contract"),
             ("CONSTRAINTS", "What must hold: 'closed' needs the client's confirmation")]
    for i, (h, d) in enumerate(parts):
        y = 4.62 + i * 0.55
        card(s, 8.75, y, 3.95, 0.48, shadow=False)
        text(s, 8.88, y + 0.05, 1.35, 0.38, h, 8.5, PLUM, bold=True, anchor="m", autofit=False)
        text(s, 10.2, y + 0.03, 2.45, 0.42, d, 9.5, INK, anchor="m", minpt=7.5, lh=1.0)
    tip(D, s, "Your Topic 2 company map is your ontology. Palantir AIP and Microsoft Fabric IQ (Nov 2025) put one under their agents.", y=6.38)
    text(s, 0.6, 6.82, 12.1, 0.22, "Sources: Palantir Foundry docs, The Ontology system · Microsoft Fabric blog, Introducing Microsoft Fabric IQ (Nov 2025)",
         8, MUTED, autofit=False)
    return s


def ontology_meridian(D):
    s = D.new(); header(D, s, KO + " at Meridian", "Same Question, Two Agents: Only One Gets It Right",
                        "The coordinator asks: “Which urgent jobs breached their response promise this week?” Both agents answer in seconds.")
    # left: plain agent
    card(s, 0.6, 2.3, 5.85, 3.2)
    text(s, 0.85, 2.42, 5.4, 0.3, "PLAIN AGENT · READS THE TABLES", 10, RED, bold=True, autofit=False)
    steps_l = [("Counts a job as done when status = 'done'", "The technician ticked it; the client never confirmed."),
               ("Applies the 4-hour promise to every urgent job", "Only Premium contracts carry 4 hours; Standard has 8."),
               ("Returns 19 jobs, neatly formatted", "Looks valid. Twelve are wrong. Nobody can tell.")]
    for i, (a, b) in enumerate(steps_l):
        y = 2.82 + i * 0.86
        circle(s, 0.85, y + 0.06, 0.4, RED)
        text(s, 0.85, y + 0.06, 0.4, 0.4, str(i + 1), 12, WHITE, bold=True, align="c", anchor="m", autofit=False)
        text(s, 1.42, y, 4.9, 0.36, a, 12.5, INK, bold=True, minpt=9.5, lh=1.0)
        text(s, 1.42, y + 0.36, 4.9, 0.4, b, 11, MUTED, minpt=8.5, lh=1.0)
    # right: ontology-driven agent
    card(s, 6.85, 2.3, 5.85, 3.2, fill=CHAR)
    text(s, 7.1, 2.42, 5.4, 0.3, "ONTOLOGY-DRIVEN AGENT · READS THE COMPANY MAP", 10, TEAL, bold=True, autofit=False)
    steps_r = [("Drafts the same query; the check rejects it", "Feedback: “Closed = technician sign-off AND client confirmation.”"),
               ("Rewrites it through the links", "Job → building → contract → SLA tier: 4 h Premium, 8 h Standard."),
               ("Returns 7 jobs, each traceable", "Every row shows the rule it was checked against.")]
    for i, (a, b) in enumerate(steps_r):
        y = 2.82 + i * 0.86
        circle(s, 7.1, y + 0.06, 0.4, TEAL)
        text(s, 7.1, y + 0.06, 0.4, 0.4, str(i + 1), 12, WHITE, bold=True, align="c", anchor="m", autofit=False)
        text(s, 7.67, y, 4.9, 0.36, a, 12.5, WHITE, bold=True, minpt=9.5, lh=1.0)
        text(s, 7.67, y + 0.36, 4.9, 0.4, b, 11, SOFT, minpt=8.5, lh=1.0)
    # bottom: actions are checked too + what to do on Monday
    w = (12.1 - 0.3) / 3
    rows = [("lock", "Actions, not just answers", "The agent tries to send an uncertified technician to a lift job. The constraint blocks it before dispatch."),
            ("file", "Written by the business", "Ops and account managers own the definitions. IT encodes them; the DRI signs off each change."),
            ("history", "Versioned like the SOP", "When a contract tier changes, update the map once; every agent follows it next morning.")]
    for i, (ic, t, d) in enumerate(rows):
        x = 0.6 + i * (w + 0.15)
        card(s, x, 5.65, w, 1.05)
        icon(s, ic, x + 0.16, 5.78, 0.44, fill=ACC)
        text(s, x + 0.72, 5.72, w - 0.82, 0.34, t, 13.5, INK, bold=True, font=SERIF, autofit=False)
        text(s, x + 0.72, 6.05, w - 0.82, 0.62, d, 10.5, MUTED, minpt=8.5, lh=1.03)
    text(s, 0.6, 6.82, 12.1, 0.22, "Meridian Services Pte Ltd is fictitious; all figures are synthetic.", 8, MUTED, autofit=False)
    return s


def ontology(D):
    ontology_loop(D)
    ontology_meridian(D)


# --- v56 (owner, 23 Nov 2026): five team padlets; QR + room code on the slide that opens each activity's group work
def padlet_teams(D, topic):
    import data_bi as B
    from slides_bi import qr
    q, pts = B.PADLET_TALK[topic]
    if topic == 3:   # v66 (owner): Activity 3 opens with the micro-drama screenings (5 min), then a 10-min discussion
        s = D.new(); header(D, s, "Topic 3 · Activity 3 · Team padlet · 15 min", "Screen Your Micro-Drama, Then Talk as a Team",
                            "Each team plays one episode from its padlet's YouTube link, about a minute. Then talk for 10 minutes as a team.")
    else:
     s = D.new(); header(D, s, f"Topic {topic} · Activity {topic} · Team padlet · 15 min", "Join Your Team Padlet: Talk First, Then Build",
                        ("You have seen Activity 1 and its BMC board. Talk for 15 minutes as a team of 3-5, then fill your own board." if topic == 1 else
                         "You have seen Activity 2 and its plan board. Talk for 15 minutes as a team of 3-5, then fill your own board."))   # v60: T3 too   # v59 (owner): T1 padlet follows the board intro   # v57: demo -> padlet -> activity
    g = 0.18; w = (12.1 - 4 * g) / 5; top = 2.3
    for i, (team, code) in enumerate(B.PADLET_TEAMS):
        x = 0.6 + i * (w + g); dk = i % 2 == 0
        card(s, x, top, w, 2.95, fill=CHAR if dk else WHITE)
        text(s, x + 0.1, top + 0.12, w - 0.2, 0.42, "Team " + team, 17, WHITE if dk else INK, bold=True, font=SERIF, align="c", autofit=False)
        qr(s, B.PADLET_URL + code, x + (w - 1.55) / 2, top + 0.62, 1.55, dark=dk)
        text(s, x + 0.1, top + 2.3, w - 0.2, 0.5, code, 22, ACC, bold=True, font=MONO, align="c", anchor="m", autofit=False)
    card(s, 0.6, 5.42, 12.1, 0.95, shadow=False)
    text(s, 0.82, 5.5, 11.6, 0.3, ("SCREEN 5 MIN, THEN DISCUSS 10 MIN · " if topic == 3 else "DISCUSS · 15 MIN · ") + q.upper(), 9.5, ACC, bold=True, autofit=False)
    for k, ptxt in enumerate(pts):
        text(s, 0.82 + k * 3.95, 5.8, 3.75, 0.55, f"{k + 1}. {ptxt}", 11, INK, minpt=8.5, lh=1.02)
    tip(D, s, "Scan the QR or key in your team code at alfredang.github.io/padlet. One idea per card; board screenshots go in the last column.", y=6.5)
    return s


# ------------------------------------------------------------------ v57 (owner, 23 Nov 2026): the six AI Coaching profiles
# One overview and one page per worried employee of the AI Coaching simulator (data_bi.COACH_PROFILES). Sarah's page keeps the
# v54 worked-example title "From Campaign Producer to Marketing Owner".
KC = "Topic 3 · A Augment people · Job redesign · AI coaching"


def coach_overview(D):
    import data_bi as B
    s = D.new(); header(D, s, KC + " · six profiles", "Six People, Six Fears, Six Jobs Worth Keeping",
                        "Each fears the agent for a different reason. Each ends up owning a decision the agent cannot make.")
    g = 0.2; w = (12.1 - 2 * g) / 3; h = 1.88
    for i, p in enumerate(B.COACH_PROFILES):
        x = 0.6 + (i % 3) * (w + g); y = 2.3 + (i // 3) * (h + 0.16); dk = i in (0, 4)
        card(s, x, y, w, h, fill=CHAR if dk else WHITE)
        icon(s, p["ic"], x + 0.22, y + 0.22, 0.55)
        text(s, x + 0.92, y + 0.14, w - 1.05, 0.42, p["name"], 20, WHITE if dk else INK, bold=True, font=SERIF, autofit=False)
        text(s, x + 0.92, y + 0.52, w - 1.05, 0.3, p["role"], 12, SOFT if dk else MUTED, autofit=False)
        text(s, x + 0.22, y + 0.92, w - 0.44, 0.28, p["tension"].upper(), 9.5, ACC, bold=True, autofit=False)
        text(s, x + 0.22, y + 1.2, w - 0.44, 0.6, "Owns: " + p["own_short"], 12.5,
             WHITE if dk else INK, minpt=9, lh=1.02)
    tip(D, s, "One page per person follows: what they say, the strength to build on, the job they own and a safe two-week experiment.", y=6.45)
    return s


def coach_profile(D, i, p):
    s = D.new(); header(D, s, f"{KC} · profile {i} of 6 · {p['name']}", p["title"], p["sub"])
    top, hh = 2.35, 3.95
    card(s, 0.6, top, 4.5, hh, fill=CHAR)
    circle(s, 0.85, top + 0.25, 0.85, ACC)
    text(s, 0.85, top + 0.25, 0.85, 0.85, p["name"][0], 30, WHITE, bold=True, font=SERIF, align="c", anchor="m", autofit=False)
    text(s, 1.9, top + 0.24, 3.05, 0.45, p["name"], 22, WHITE, bold=True, font=SERIF, autofit=False)
    text(s, 1.9, top + 0.7, 3.05, 0.35, p["role"], 12.5, SOFT, autofit=False)
    text(s, 0.85, top + 1.32, 4.0, 0.28, "WHAT " + p["name"].upper() + " SAYS", 9.5, ACC, bold=True, autofit=False)
    text(s, 0.85, top + 1.62, 4.0, 2.1, "\u201c" + p["says"] + "\u201d", 17, WHITE, font=SERIF, italic=True, minpt=11, lh=1.1)
    rows = [("robot", "THE AGENT NOW DOES", p["agent"]),
            ("star", "STRENGTH TO BUILD ON, IN " + p["name"].upper() + "'S OWN WORDS", "\u201c" + p["strength"] + "\u201d"),
            ("flag", "THE JOB " + p["name"].upper() + " OWNS NOW", p["owns"]),
            ("calendar", "SAFE EXPERIMENT", p["trial"])]
    rh = (hh - 3 * 0.1) / 4
    for k, (ic, lab, body) in enumerate(rows):
        y = top + k * (rh + 0.1); hi = k == 2
        card(s, 5.35, y, 7.35, rh, fill=CREAM if hi else WHITE, shadow=not hi)
        icon(s, ic, 5.55, y + (rh - 0.5) / 2, 0.5, fill=TEAL if k == 1 else ACC)
        text(s, 6.25, y + 0.08, 6.3, 0.26, lab, 9.5, ACC if k != 1 else TEAL, bold=True, autofit=False)
        text(s, 6.25, y + 0.34, 6.3, rh - 0.4, body, 13.5, INK, minpt=9.5, lh=1.02)
    tip(D, s, f"Practise this conversation: alfredang.github.io/AICoaching, Demo mode, choose {p['name']}. Fictional profile.", y=6.48)
    return s


def coach_profiles(D):
    import data_bi as B
    coach_overview(D)
    for i, p in enumerate(B.COACH_PROFILES, 1):
        s = coach_profile(D, i, p)
        s.notes_slide.notes_text_frame.text = (f"Fictional profile from the AI Coaching simulator (github.com/alfredang/AICoaching, scenario '{p['name']}'). "
            "Quote = the simulator's opening line, cut with ellipses. Safe experiment = course suggestion. "
            + ("Worked example adapted from Dr Alfred Ang, Work Redesign for Managing AI Agents, 27 August 2026, page 9." if i == 1 else ""))
