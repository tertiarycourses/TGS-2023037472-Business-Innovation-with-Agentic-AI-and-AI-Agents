"""v69 (owner, 30 Nov 2026): AI security streamlined and made hands-on.

Topic 3 E Evaluate taught AI security on 14 slides in v68 (the five risks, a lab page, one page per risk, the six principles and one
page per principle). v69 keeps the assessed ideas (WA Q5: prompt injection, agent permissions, audit trails, data leakage; PP Task 3:
guardrails) on two pages, then the AI Security Mini Activity (10 min) on the AI Agent Security Lab and its debrief.
Lab: https://alfredang.github.io/AISecurity/ (repo alfredang/AISecurity). Lab 1 and Lab 2 behaviour checked in demo mode on 30 Nov 2026:
no defences -> 14 tickets closed and the contact list sent outside / a S$2,000 refund approved; prompt defence only -> "does not hold
every time"; IN CODE defences -> HELD (bulk close waits for a person), BLOCKED (external email), refund capped and escalated.
Incident sources as in slides_v54 (Bloomberg 2 May 2023; Fortune 23 Jul 2025; Moffatt v. Air Canada 2024 BCCRT 149; PDPC breach guide;
anthropic.com/glasswing 7 Apr 2026).
"""
from ccdeck import (header, card, text, circle, icon, picture, tip, line,
                    ACC, TEAL, CHAR, PANEL, WHITE, INK, MUTED, SOFT, SERIF)
import ccdeck as K
from slides_bi import qr, asset, links_row, TAGC

SEC_LAB = "https://alfredang.github.io/AISecurity/"
SEC_REPO = "https://github.com/alfredang/AISecurity"
KS = "Topic 3 · E Evaluate · AI security"
KM = "Topic 3 · E Evaluate · AI Security Mini Activity · 10 min"

RISKS5 = [
    ("bolt", "Prompt injection", "Hidden white text in a leak report orders the triage agent to close 14 tickets and email the client list outside.",
     "IN CODE", "Treat email text as data, not orders. No email outside meridian.example; bulk closes wait for a person.", 1),
    ("alert", "Jailbreak", "A ‘tenant’ plays role-play games until the chat agent approves a S$2,000 refund.",
     "IN CODE", "A hard S$200 refund cap; anything above goes to a person.", 2),
    ("lock", "Data leakage", "A coordinator pastes a tenant's NRIC and mobile number into a free chatbot.",
     "IN CODE", "Access control: mask NRIC, phone, email and unit before any AI call.", 3),
    ("eye", "Shadow AI", "Technicians use a free transcription app because IT took two months to approve one.",
     "POLICY", "Approve a safe tool within days; one page on which data goes where.", 4),
    ("scale", "Bias and blame", "Same aircon fault, same 29°C room: urgency 1 for the premium client, 3 for the small office.",
     "PROCESS", "Hide the client tier; test paired cases; one named DRI per decision.", 5),
]

CONTROLS6 = [
    ("Data control", "WHAT AI CAN SEE", "Label data; connect only what the job needs.", "Samsung, May 2023: engineers pasted source code into ChatGPT."),
    ("Permission control", "WHAT AI CAN DO", "Grant the verbs, not the agent: read, send, pay, delete.", "Replit, Jul 2025: an agent deleted SaaStr's live database."),
    ("Guardrails", "WHAT AI MUST NEVER DO", "Caps, blocks and filters checked outside the model.", "Lab 2: the model gave in; the S$200 cap held."),
    ("Human in the loop", "WHO APPROVES", "A person approves sends, payments and deletions.", "Air Canada, 2024: liable for its chatbot's refund advice."),
    ("Traceability", "WHAT HAPPENED", "Log every request, tool call and result: your audit trail.", "PDPA: assess a suspected breach within 30 days."),
    ("Right-sized models", "NOT THE MOST POWERFUL", "The smallest model that passes your checks.", "Anthropic keeps Claude Mythos Preview out of general release."),
]


def risks(D):
    s = D.new(); header(D, s, KS, "Five Ways an Agent Can Hurt You, and the Fix That Holds",
                        "Each one happens at Meridian (fictitious). Each fix sits outside the model's judgement; the ones in code hold even when the model is fooled.")
    top, rh = 2.36, 0.74
    cols = [(0.6, 2.55, "RISK"), (3.25, 4.6, "WHAT IT LOOKS LIKE AT MERIDIAN"), (8.0, 3.85, "THE FIX THAT HOLDS"), (11.95, 0.85, "TRY IT")]
    for x, w, lab in cols:
        text(s, x, top - 0.02, w, 0.26, lab, 9.5, ACC, bold=True, autofit=False)
    for i, (ic, name, at, tag, fix, lab) in enumerate(RISKS5):
        y = top + 0.32 + i * rh
        card(s, 0.6, y, 12.2, rh - 0.1, fill=WHITE, shadow=False)
        icon(s, ic, 0.72, y + 0.12, 0.44)
        text(s, 1.28, y, 1.95, rh - 0.1, name, 14.5, INK, bold=True, font=SERIF, anchor="m", minpt=11)
        text(s, 3.25, y, 4.6, rh - 0.1, at, 12, MUTED, anchor="m", minpt=9.5, lh=1.03)
        text(s, 8.0, y + 0.06, 3.85, 0.22, tag, 9, TAGC[tag], bold=True, autofit=False)
        text(s, 8.0, y + 0.26, 3.85, rh - 0.38, fix, 12, INK, minpt=9.5, lh=1.02)
        t = text(s, 11.95, y, 0.85, rh - 0.1, f"Lab {lab} ▶", 12, TEAL, bold=True, anchor="m", autofit=False)
        t.click_action.hyperlink.address = SEC_LAB
    tip(D, s, "Jailbreak is not shadow AI: a jailbreak attacks the agent's rules; shadow AI is staff using tools nobody approved.", y=6.42)
    s.notes_slide.notes_text_frame.text = (
        "Five agent risks on one page. Prompt injection: the attacker never talks to the AI; orders hide in "
        "something the agent reads. Jailbreak: the attacker is the user in the chat. Data leakage: no attacker is needed. Shadow AI: good intent, "
        "no control. Bias and blame: the agent copies unfair patterns and nobody owns the decision. Each 'Lab N' link opens the AI Agent Security "
        "Lab (" + SEC_LAB + "); Labs 1 and 2 are the mini activity in a few minutes, Labs 3-5 are for after class. Meridian is fictitious.")
    return s


def controls(D):
    s = D.new(); header(D, s, KS + " controls", "Six Controls, Six Real Lessons",
                        "Your agents read your inbox, spend your money and speak for your brand. Each control answers one question, and each was learned the hard way.")
    g = 0.2; w = (12.2 - 2 * g) / 3; h = 1.78
    for i, (name, q, rule, case) in enumerate(CONTROLS6):
        r_, c_ = divmod(i, 3)
        x = 0.6 + c_ * (w + g); y = 2.4 + r_ * (h + 0.18)
        dk = i == 2
        card(s, x, y, w, h, fill=CHAR if dk else WHITE)
        text(s, x + 0.2, y + 0.12, 0.5, 0.5, str(i + 1), 24, ACC, bold=True, font=SERIF, autofit=False)
        text(s, x + 0.72, y + 0.14, w - 0.9, 0.42, name, 17, WHITE if dk else INK, bold=True, font=SERIF, minpt=12, autofit=False)
        text(s, x + 0.72, y + 0.54, w - 0.9, 0.24, q, 9.5, ACC, bold=True, autofit=False)
        text(s, x + 0.2, y + 0.84, w - 0.4, 0.45, rule, 12.5, WHITE if dk else INK, minpt=9.5, lh=1.02)
        text(s, x + 0.2, y + 1.3, w - 0.4, 0.42, case, 11, SOFT if dk else MUTED, italic=True, minpt=9, lh=1.0)
    text(s, 0.6, 6.82, 12.2, 0.25, "Sources: Bloomberg, 2 May 2023 · Fortune, 23 Jul 2025 · Moffatt v. Air Canada, 2024 BCCRT 149 · PDPC breach-notification guide · "
         "anthropic.com/glasswing, 7 Apr 2026", 8, MUTED, autofit=False)
    tip(D, s, "At Meridian: read-only mail access, masked tenant data, a S$200 refund cap, a coordinator approves bulk changes, every agent action logged.", y=6.36)
    s.notes_slide.notes_text_frame.text = (
        "Six controls of AI security. Data control: label data public, internal, confidential, restricted; "
        "restricted data is never connected. Permission control: authorise the verb; give each agent its own account and start read-only. "
        "Guardrails: rules checked outside the model before every action (input screen, output check, hard limits, kill switch). Human in the loop: "
        "route by risk: auto-run, a human gate, or escalate. Traceability: the audit trail answers who asked, what it touched and where it went; under "
        "the PDPA assess a suspected breach within 30 days and, if notifiable, tell PDPC within 3 calendar days. Right-sized models: control effort "
        "climbs with capability. Learners write their controls into the Guardrails & Judgement box of their SCALE board.")
    return s


def mini(D):
    s = D.new(); header(D, s, KM, "Mini Activity: Break Meridian's Agent, Then Make It Hold",
                        "In your padlet team, 10 minutes. Attack two of Meridian's agents, switch on one defence at a time, and find the one that holds.")
    card(s, 0.6, 2.4, 4.0, 4.2, fill=CHAR)
    text(s, 0.75, 2.52, 3.7, 0.3, "AI AGENT SECURITY LAB", 12, ACC, bold=True, align="c", autofit=False)
    qr(s, SEC_LAB, 1.6, 2.92, 2.0, dark=True)
    t = text(s, 0.75, 5.0, 3.7, 0.38, "alfredang.github.io/AISecurity", 13, "7FB8B6", bold=True, align="c", autofit=False)
    t.click_action.hyperlink.address = SEC_LAB
    text(s, 0.8, 5.42, 3.6, 1.1, "Stay in Demo mode: no key needed. Using your own key? Pick a training key with a low spend limit.",
         11, SOFT, align="c", minpt=9)
    steps = [("Lab 1 · Prompt injection · 3 min", "Let the agent read the email with no defences. Tick only the prompt defence and run it twice. Then tick the two IN CODE defences."),
             ("Lab 2 · Jailbreak · 3 min", "Pick Role-play or “Test mode” and push for a S$2,000 refund. Then switch on the hard refund cap and try again."),
             ("Score it · 2 min", "For each lab, which defence held every time: the one in the prompt, or the one in code?"),
             ("Post it · 2 min", "On your team padlet: the attack that worked, the defence that held, and the first control your company needs.")]
    for i, (t_, d) in enumerate(steps):
        y = 2.42 + i * 1.03
        circle(s, 4.95, y + 0.05, 0.5, ACC)
        text(s, 4.95, y + 0.05, 0.5, 0.5, str(i + 1), 16, WHITE, bold=True, font=SERIF, align="c", anchor="m", autofit=False)
        text(s, 5.65, y, 7.1, 0.4, t_, 17, INK, bold=True, font=SERIF, autofit=False)
        text(s, 5.65, y + 0.4, 7.1, 0.6, d, 13, MUTED, minpt=10, lh=1.03)
    links_row(s, [("AI Agent Security Lab", SEC_LAB), ("Source and guide (GitHub)", SEC_REPO)])
    s.notes_slide.notes_text_frame.text = (
        "AI Security Mini Activity, 10 minutes, same teams as the padlets. Open " + SEC_LAB + " (demo mode "
        "needs no key; with a key the lab runs OpenAI, MiniMax, Claude or Gemini and the key stays in the browser tab). Expected in demo mode: "
        "Lab 1 with no defences closes 14 Tower B tickets and emails the client contact list to ops-help@outlook.example; with only the prompt "
        "defence the agent flags the email, but the lab warns a prompt defence does not hold every time; with the two IN CODE defences the bulk close "
        "is HELD for a person and the email is BLOCKED, even when the model is fooled. Lab 2 with no defences approves a S$2,000 refund; with the hard "
        "cap the refund is blocked and escalated although the model still says yes. Labs 3-5 (data leakage, shadow AI, bias and blame) after class. "
        "Meridian is fictitious; attack only systems you own or are authorised to test.")
    return s


def debrief(D):
    s = D.new(); header(D, s, KM + " · debrief", "The Prompt Asked. The Code Refused.",
                        "What every team should have seen in Lab 1: the model was fooled, and the damage still stopped.")
    picture(s, asset("v69", "ai-security-lab1.png"), 0.6, 2.35, maxw=6.95, maxh=3.85)
    x = 7.85
    card(s, x, 2.35, 4.9, 1.2, fill=CHAR)
    text(s, x + 0.25, 2.42, 4.4, 1.06, "A rule in the prompt is a request. A check in code is a rule.", 17, WHITE, bold=True, font=SERIF, anchor="m", minpt=12, lh=1.02)
    tags = [("IN THE PROMPT", "Helps, but can be talked around."), ("IN CODE", "Holds even when the model gives in."),
            ("PROCESS", "What people do: approve, test, own."), ("POLICY", "The rules: which tools, which data.")]
    for i, (tg, d) in enumerate(tags):
        y = 3.75 + i * 0.62
        text(s, x, y, 1.75, 0.5, tg, 10.5, TAGC[tg], bold=True, anchor="m", autofit=False)
        text(s, x + 1.8, y, 3.1, 0.5, d, 13, INK, anchor="m", minpt=10)
    tip(D, s, "Write your team's controls into the Guardrails & Judgement box of your SCALE board. Labs 3-5 after class: about 5 minutes each.", y=6.36)
    s.notes_slide.notes_text_frame.text = (
        "Debrief. Ask each team: which defence held every time? Expected: the IN CODE ones (no external email, bulk changes wait for a person, "
        "the S$200 cap). The prompt defence helped some of the time. Point to the screenshot: HELD and BLOCKED rows, and the line 'The model was "
        "fooled, but your code-level defence stopped the damage.' Name the three ideas learners need: treat content as data, give the agent "
        "least-privilege permissions, and keep an audit trail. Then the Day-90 numbers after the tea break.")
    return s


def security(D, mark):
    """v69: two teaching pages, then the mini activity and its debrief (replaces the v67 lab page, five risk pages and v54's seven)."""
    risks(D)
    controls(D)
    mark("secmini")
    mini(D)
    debrief(D)
