"""v67 (owner, 29 Nov 2026): the AI Agent Security Lab, a browser simulator of the five agent risks
(https://alfredang.github.io/AICoaching/security/, source alfredang/AICoaching role-play-simulator/security/index.html).
Live mode: Anthropic Claude Haiku 5.5 with the learner's own key (session storage only); demo mode without a key.
Introduced before the five risk pages; each risk page links to its lab."""
from ccdeck import header, card, text, circle, tip, ACC, CHAR, WHITE, INK, MUTED, SOFT, SERIF
from slides_bi import qr, SEC_LAB, RISKS, TAGC


def security_lab(D):
    s = D.new()
    header(D, s, "Topic 3 · E Evaluate · AI security · try it", "Attack the Agent Yourself, Then Switch On the Defences",
           "Five labs, one per risk. Run the attack with no defences, then add one defence at a time and watch which one holds.")
    top = 2.35
    for i, r in enumerate(RISKS):
        y = top + i * 0.66
        circle(s, 0.6, y + 0.05, 0.44, ACC)
        text(s, 0.6, y + 0.05, 0.44, 0.44, str(i + 1), 14, WHITE, bold=True, font=SERIF, align="c", anchor="m", autofit=False)
        text(s, 1.2, y, 2.6, 0.55, r["name"], 16, INK, bold=True, font=SERIF, anchor="m", minpt=12)
        text(s, 3.8, y, 4.6, 0.55, r["short"], 13, MUTED, anchor="m", minpt=10)
    card(s, 0.6, 5.75, 7.8, 0.75, shadow=False)
    text(s, 0.8, 5.8, 3.7, 0.65, "IN THE PROMPT = a request.", 14, TAGC["IN THE PROMPT"], bold=True, anchor="m", autofit=False)
    text(s, 4.5, 5.8, 3.8, 0.65, "IN CODE = a rule.", 14, TAGC["IN CODE"], bold=True, anchor="m", autofit=False)
    card(s, 8.75, 2.3, 3.95, 4.2, fill=CHAR)
    text(s, 8.95, 2.42, 3.55, 0.32, "AI AGENT SECURITY LAB", 12, ACC, bold=True, align="c", autofit=False)
    qr(s, SEC_LAB, 9.83, 2.88, 1.8, dark=True)
    t = text(s, 8.95, 4.86, 3.55, 0.36, "Open the lab", 14, "7FB8B6", bold=True, align="c", autofit=False)
    t.click_action.hyperlink.address = SEC_LAB
    text(s, 8.95, 5.25, 3.55, 1.15, "Demo mode works without a key. Live mode runs Claude Haiku 5.5 with your own Anthropic key, kept in your browser tab.",
         11.5, SOFT, align="c", minpt=9)
    tip(D, s, "Trainer demo: Lab 1 and Lab 2 live in class (about 3 minutes). Labs 3-5 after class. Meridian is fictitious; attack only systems you own.", y=6.6)
    s.notes_slide.notes_text_frame.text = (
        "AI Agent Security Lab: " + SEC_LAB + " (source: github.com/alfredang/AICoaching, role-play-simulator/security). Five labs: 1 prompt injection "
        "(instructions hidden in an email the triage agent reads), 2 jailbreak (role-play, test mode, fake authority, step-by-step pressure on a refund agent "
        "with a S$200 limit and a secret staff code), 3 data leakage (masking NRIC, phone, email and unit before an outside AI call), 4 shadow AI (sort six "
        "situations), 5 bias and blame (paired cases that differ only in client tier). Each defence is tagged IN THE PROMPT, IN CODE, PROCESS or POLICY: show that the model "
        "can be fooled with only the prompt defence on, and that the code checks still hold. Without an API key the lab runs a scripted demo; with a key it "
        "calls Anthropic Claude Haiku 5.5 from the browser (the key stays in session storage).")
    return s
