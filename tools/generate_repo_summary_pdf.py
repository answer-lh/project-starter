from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.pdfgen import canvas


ROOT = Path(r"C:\Users\lihao\Documents\New project")
OUTPUT = ROOT / "output" / "pdf" / "repo_app_summary.pdf"


TITLE = "App Summary"
SUBTITLE = "Single-page summary based strictly on repository evidence"

SECTIONS = [
    (
        "What it is",
        [
            "Not found in repo. The workspace contains Git metadata only and no application source or docs.",
            "Evidence: .git/config, .git/HEAD, .git/hooks/*.sample; no tracked commits and no app files present.",
        ],
    ),
    (
        "Who it's for",
        [
            "Not found in repo. No user, customer, or persona description is present.",
        ],
    ),
    (
        "What it does",
        [
            "Initialize a Git repository structure.",
            "Store repository configuration in .git/config.",
            "Track the current branch reference in .git/HEAD.",
            "Provide sample Git hook scripts in .git/hooks/*.sample.",
            "Provide ignore patterns for Git internals in .git/info/exclude.",
            "Reserve object and ref storage directories under .git/objects and .git/refs.",
        ],
    ),
    (
        "How it works",
        [
            "App architecture: Not found in repo.",
            "Observed components: Git metadata directory, hook samples, refs, and object storage.",
            "Services: Not found in repo.",
            "Data flow: Git would read config and HEAD, then store objects/refs under .git, but no app-level flow exists here.",
        ],
    ),
    (
        "How to run",
        [
            "Not found in repo. No source files, README, package manifest, build script, or entrypoint were found.",
            "Observed state: `git status` reports `No commits yet on master`.",
        ],
    ),
]

EVIDENCE = [
    r"C:\Users\lihao\Documents\New project\.git\config",
    r"C:\Users\lihao\Documents\New project\.git\HEAD",
    r"C:\Users\lihao\Documents\New project\.git\hooks\pre-commit.sample",
]


def draw_wrapped_text(pdf: canvas.Canvas, text: str, x: float, y: float, width: float, font: str, size: int, leading: float):
    pdf.setFont(font, size)
    words = text.split()
    line = ""
    used_height = 0
    for word in words:
        candidate = word if not line else f"{line} {word}"
        if pdf.stringWidth(candidate, font, size) <= width:
            line = candidate
            continue
        pdf.drawString(x, y - used_height, line)
        used_height += leading
        line = word
    if line:
        pdf.drawString(x, y - used_height, line)
        used_height += leading
    return used_height


def main():
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)

    pdf = canvas.Canvas(str(OUTPUT), pagesize=A4)
    width, height = A4

    margin = 14 * mm
    content_width = width - (2 * margin)
    y = height - margin

    pdf.setTitle("Repository App Summary")

    pdf.setFillColor(colors.HexColor("#0f172a"))
    pdf.setFont("Helvetica-Bold", 20)
    pdf.drawString(margin, y, TITLE)
    y -= 7 * mm

    pdf.setFillColor(colors.HexColor("#475569"))
    pdf.setFont("Helvetica", 9)
    pdf.drawString(margin, y, SUBTITLE)
    y -= 8 * mm

    pdf.setStrokeColor(colors.HexColor("#cbd5e1"))
    pdf.line(margin, y, width - margin, y)
    y -= 6 * mm

    for heading, bullets in SECTIONS:
        pdf.setFillColor(colors.HexColor("#0f172a"))
        pdf.setFont("Helvetica-Bold", 11)
        pdf.drawString(margin, y, heading)
        y -= 5 * mm

        pdf.setFillColor(colors.black)
        for bullet in bullets:
            bullet_x = margin + 3 * mm
            text_x = margin + 7 * mm
            pdf.setFont("Helvetica", 8.5)
            pdf.drawString(bullet_x, y, "-")
            used = draw_wrapped_text(
                pdf,
                bullet,
                text_x,
                y,
                content_width - 7 * mm,
                "Helvetica",
                8.5,
                10,
            )
            y -= used + 1
        y -= 3 * mm

    pdf.setStrokeColor(colors.HexColor("#e2e8f0"))
    pdf.line(margin, 20 * mm, width - margin, 20 * mm)
    pdf.setFillColor(colors.HexColor("#475569"))
    pdf.setFont("Helvetica", 7.5)
    evidence_text = "Evidence: " + " | ".join(EVIDENCE)
    draw_wrapped_text(pdf, evidence_text, margin, 16 * mm, content_width, "Helvetica", 7.5, 9)

    pdf.save()


if __name__ == "__main__":
    main()
