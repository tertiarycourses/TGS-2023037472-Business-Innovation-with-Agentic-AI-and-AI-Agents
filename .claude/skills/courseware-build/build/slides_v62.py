"""v62 (owner, 28 Nov 2026): after the AI Coaching poll, the job-redesign video series 'From Programmer to Manager of
10 AI Agents' (Tertiary Courses YouTube playlist, owner's screenshot) and the role shift from doer to Work Owner,
backed by three dated quotes. Facts checked 28 Nov 2026:
- Playlist https://www.youtube.com/playlist?list=PLPdI2fYP86Pg (7 Shorts; ids and titles read from YouTube oEmbed).
- Benioff: Salesforce Q4 FY2025 earnings call, 26 Feb 2025 (CRN, MarketWatch, TechRadar).
- Huang: CES 2025 keynote, 6 Jan 2025 (Fortune via Yahoo Finance: "IT will become the HR of AI agents").
- Microsoft 2025 Work Trend Index, 23 Apr 2025, section 'Every employee becomes an agent boss'.
"""
import os
from ccdeck import (header, card, text, icon, circle, box, footer, tip, picture,
                    ACC, TEAL, CHAR, PANEL, WHITE, INK, MUTED, SOFT, SERIF)
import ccdeck as K
import slides_v53 as N

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.normpath(os.path.join(HERE, "..", "..", "..", ".."))
def asset(*p): return os.path.join(REPO, "courseware", "assets", *p)

PLAYLIST = "https://www.youtube.com/playlist?list=PLPdI2fYP86Pg"
EPISODES = [   # (title as published, before " | "; YouTube Short id)
    ("The Programmer Who Stopped Writing Code", "zRjSqhBaucw"),
    ("Project Behind Schedule!", "PLXbI72FX-Y"),
    ("Leading the AI Transformation!", "QT90juG5Gxs"),
    ("Promoted to Manager of AI Agents!", "q3kciLYX7bk"),
    ("Is It True? Programmer Now Manages AI Agents", "jnRtf9zXYik"),
    ("One Programmer, Ten AI Agents!", "YyrjV_FAfJo"),
    ("AI Transformation Success!", "z5-33-dSYtc"),
]
def short_url(vid): return f"https://www.youtube.com/shorts/{vid}"

WORK_OWNER_QUOTES = [   # (who, role, quote, when, source url)
    ("Marc Benioff", "Chair and CEO, Salesforce",
     "We’re the last generation of CEOs to only manage humans. … Every CEO going forward is going to manage humans and agents together.",
     "Earnings call, 26 Feb 2025",
     "https://www.crn.com/news/ai/2025/salesforce-q4-2025-earnings-ceo-benioff-dismisses-saas-danger-from-agentic-ai"),
    ("Jensen Huang", "Founder and CEO, NVIDIA",
     "In a lot of ways, the IT department of every company is going to be the HR department of AI agents in the future.",
     "CES keynote, 6 Jan 2025",
     "https://finance.yahoo.com/news/nvidia-jensen-huang-says-over-133641233.html"),
    ("Microsoft", "2025 Work Trend Index",
     "As agents increasingly join the workforce, we’ll see the rise of the agent boss: someone who builds, delegates to, and manages agents to amplify their impact.",
     "Report, 23 Apr 2025",
     "https://www.microsoft.com/en-us/worklab/work-trend-index/2025-the-year-the-frontier-firm-is-born"),
]


def video_series(D):
    """The owner's playlist screenshot (click = play all) beside Episodes 1 and 4 embedded as click-to-play Shorts
    (wsq-slides rule: videos play in PowerPoint; the screenshot is the owner's playlist overview, not a stand-in for a video)."""
    from pptx_online_video import add_online_video
    s = D.new(); header(D, s, "Topic 3 · A · Job redesign · Watch", "One Programmer, Ten AI Agents: The Shift in Seven Shorts",
                        "AI starts writing his code, his project slips, then he leads the change and ends up managing ten agents. Watch the role move.")
    picture(s, asset("screenshots", "job-redesign-playlist.jpg"), 0.6, 2.4, maxw=6.2, maxh=3.72)
    pic = s.shapes[-1]
    pic.click_action.hyperlink.address = PLAYLIST
    pic._element.nvPicPr.cNvPr.set("descr", "YouTube playlist From Programmer to Manager of 10 AI Agents, seven episodes, by Tertiary Courses")
    N.button(s, 0.6, 6.32, 2.65, 0.44, "▶  Play all seven", url=PLAYLIST, size=13)
    text(s, 3.4, 6.32, 3.4, 0.44, "Click the playlist or the button for all seven episodes.", 11.5, MUTED, anchor="m", minpt=9.5)
    for j, n in enumerate((1, 4)):
        title, vid = EPISODES[n - 1]
        x = 7.2 + j * 2.85
        text(s, x - 0.25, 2.3, 2.5, 0.6, f"Ep {n} · {title.rstrip('!')}", 12, INK, bold=True, font=SERIF, align="c", anchor="b", minpt=9.5)
        add_online_video(s, short_url(vid), x, 2.98, 2.0, 3.55, poster=asset("video", f"programmer-ep{n}-poster-play.jpg"),
                         name=f"Ep {n}: {title} (YouTube Short)")
    footer(D, s)
    s.notes_slide.notes_text_frame.text = (
        "Owner's job-redesign series (v62). Click Enable Content on PowerPoint's yellow bar if the videos show only a poster. "
        "Play Episode 1 (he stops writing code) and Episode 4 (promoted to manager of AI agents), about two minutes, or Play all if time allows. "
        "Ask: which of his tasks moved to the agents, and what did he keep? (He keeps the goal, the plan, the checks and the sign-off.) "
        f"Playlist: {PLAYLIST} (Tertiary Courses, 7 Shorts). Episodes: "
        + "; ".join(f"Ep {i + 1} {t} {short_url(v)}" for i, (t, v) in enumerate(EPISODES))
        + ". The story is fiction made for this course; the people are not real employees.")
    return s


def work_owner(D):
    """Doer -> Work Owner: what the agents take and what the person keeps."""
    s = D.new(); header(D, s, "Topic 3 · A · Job redesign · Work Owner", "Stop Doing the Work. Start Owning It.",
                        "Agents take the tasks. You keep the outcome, the standard and the final call. That is the Work Owner.")
    cols = [("BEFORE · THE DOER", "user", WHITE, [
                ("Does every task alone", "Writes each line of code, each report, each reply."),
                ("Measured on output", "Hours worked and tickets closed."),
                ("Waits for the next task", "Someone else decides what good looks like.")]),
            ("AFTER · THE WORK OWNER", "target", CHAR, [
                ("Sets the goal and the bar", "Defines done, the deadline and the quality standard."),
                ("Splits the work across agents", "Ten agents draft, test and report; the owner reviews."),
                ("Signs off and answers for it", "Approves release, fixes the process, owns the result.")])]
    for i, (lab, ic, fill, rows_) in enumerate(cols):
        x = 0.6 + i * 6.25; dk = fill == CHAR
        card(s, x, 2.4, 5.85, 3.75, fill=fill)
        icon(s, ic, x + 0.3, 2.6, 0.55)
        text(s, x + 1.0, 2.66, 4.6, 0.42, lab, 15, ACC if not dk else "F2B49B", bold=True, autofit=False)
        for j, (t, d) in enumerate(rows_):
            y = 3.35 + j * 0.92
            text(s, x + 0.35, y, 5.2, 0.4, t, 18, WHITE if dk else INK, bold=True, font=SERIF, minpt=13)
            text(s, x + 0.35, y + 0.4, 5.2, 0.45, d, 13.5, SOFT if dk else MUTED, minpt=10)
    K.box(s, 6.47, 4.05, 0.22, 0.5, fill=ACC, shape=K.MSO_SHAPE.CHEVRON)
    tip(D, s, "Write yours: “I own ___. Agents do ___. I check ___ before it ships.” A Work Owner is the DRI of their own work.", y=6.35, label="TRY")
    s.notes_slide.notes_text_frame.text = (
        "Work Owner (owner's term, v62): the person who owns an outcome while agents do the tasks. Link back to the DRI in Part A: "
        "one named person per outcome, however many agents do the work. The programmer in the series did not lose his job; it moved up from "
        "doing to owning. Ask two or three learners to read out their 'I own / agents do / I check' line for their own role. "
        "Same idea as the six coaching profiles: each person ends up owning a decision the agent cannot make.")
    return s


def work_owner_quotes(D):
    """Three dated quotes that back the shift: every manager and every employee will manage agents."""
    s = D.new(dark=True)
    circle(s, 11.2, -1.6, 3.6, ACC)
    text(s, 0.62, 0.43, 10.0, 0.33, "TOPIC 3 · A · JOB REDESIGN · WORK OWNER", 14, ACC, bold=True, autofit=False)
    text(s, 0.62, 0.83, 10.3, 0.6, "The Leaders Agree: Everyone Will Manage Agents", 32, WHITE, bold=True, font=SERIF, autofit=False)
    notes = ["Read one quote, then ask: who in your company already manages an agent, and who will be first to manage ten?"]
    for i, (who, role, q, when, url) in enumerate(WORK_OWNER_QUOTES):
        x = 0.6 + i * 4.1
        card(s, x, 2.15, 3.9, 4.25, fill=PANEL, shadow=False)
        text(s, x + 0.25, 2.2, 1.0, 0.9, "“", 60, ACC, bold=True, font=SERIF, autofit=False)
        text(s, x + 0.3, 2.95, 3.35, 2.35, q, 17, WHITE, font=SERIF, minpt=12, lh=1.08)
        box(s, x + 0.3, 5.42, 0.6, 0.05, fill=ACC)
        text(s, x + 0.3, 5.55, 3.4, 0.36, who, 17, "F2A383", bold=True, autofit=False)
        t = text(s, x + 0.3, 5.9, 3.4, 0.4, f"{role} · {when}", 11.5, "E8E5DE", minpt=9.5)
        t.click_action.hyperlink.address = url
        notes.append(f"{who} ({role}), {when}: {url}")
    text(s, 0.6, 6.55, 12.1, 0.3, "Click a source line to open it. Wording checked 28 Nov 2026: Benioff (CRN), Huang (Fortune on Yahoo Finance), Microsoft (Work Trend Index). Benioff's two sentences are joined with an ellipsis.", 10, K.DIM, autofit=False)
    footer(D, s)
    s.notes_slide.notes_text_frame.text = "\n".join(notes)
    return s
