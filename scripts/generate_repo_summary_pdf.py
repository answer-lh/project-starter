from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.cidfonts import UnicodeCIDFont
from reportlab.platypus import ListFlowable, ListItem, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle


ROOT = Path(__file__).resolve().parents[1]
OUTPUT_DIR = ROOT / "output" / "pdf"
TMP_DIR = ROOT / "tmp" / "pdfs"
PDF_PATH = OUTPUT_DIR / "repo_app_summary.pdf"


def register_fonts():
    pdfmetrics.registerFont(UnicodeCIDFont("STSong-Light"))


def bullet_list(items, style, bullet_color):
    return ListFlowable(
        [
            ListItem(
                Paragraph(item, style),
                value="circle",
                bulletColor=bullet_color,
            )
            for item in items
        ],
        bulletType="bullet",
        start="circle",
        bulletFontName=style.fontName,
        bulletFontSize=7,
        leftIndent=14,
    )


def main():
    register_fonts()
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    TMP_DIR.mkdir(parents=True, exist_ok=True)

    doc = SimpleDocTemplate(
        str(PDF_PATH),
        pagesize=letter,
        leftMargin=0.52 * inch,
        rightMargin=0.52 * inch,
        topMargin=0.45 * inch,
        bottomMargin=0.4 * inch,
    )

    styles = getSampleStyleSheet()
    title = ParagraphStyle(
        "Title",
        parent=styles["Title"],
        fontName="Helvetica-Bold",
        fontSize=20,
        leading=22,
        textColor=colors.HexColor("#102A43"),
        alignment=TA_LEFT,
        spaceAfter=4,
    )
    kicker = ParagraphStyle(
        "Kicker",
        parent=styles["BodyText"],
        fontName="STSong-Light",
        fontSize=8.5,
        leading=10,
        textColor=colors.HexColor("#486581"),
        spaceAfter=10,
    )
    section_cn = ParagraphStyle(
        "SectionCn",
        parent=styles["BodyText"],
        fontName="STSong-Light",
        fontSize=11,
        leading=13,
        textColor=colors.HexColor("#0F172A"),
        spaceAfter=1,
    )
    section_en = ParagraphStyle(
        "SectionEn",
        parent=styles["BodyText"],
        fontName="Helvetica-Bold",
        fontSize=7.5,
        leading=9,
        textColor=colors.HexColor("#7C2D12"),
        spaceAfter=3,
    )
    body = ParagraphStyle(
        "Body",
        parent=styles["BodyText"],
        fontName="STSong-Light",
        fontSize=8.0,
        leading=9.8,
        textColor=colors.HexColor("#243B53"),
        spaceAfter=5,
    )
    bullet_style = ParagraphStyle(
        "Bullet",
        parent=body,
        fontSize=7.35,
        leading=8.8,
        leftIndent=0,
        spaceAfter=1.2,
    )
    evidence = ParagraphStyle(
        "Evidence",
        parent=styles["BodyText"],
        fontName="Helvetica",
        fontSize=6.8,
        leading=8.2,
        textColor=colors.HexColor("#52606D"),
        spaceAfter=0,
    )
    badge = ParagraphStyle(
        "Badge",
        parent=styles["BodyText"],
        fontName="Helvetica-Bold",
        fontSize=7.2,
        leading=8,
        textColor=colors.white,
        alignment=TA_LEFT,
    )

    what_it_is = (
        "\u4ed3\u5e93\u4e2d\u672a\u53d1\u73b0\u4efb\u4f55\u5e94\u7528\u6e90\u7801\u3001README \u6216\u9879\u76ee\u914d\u7f6e\u3002"
        "\u4ec5\u4f9d\u636e\u4ed3\u5e93\u8bc1\u636e\u5224\u65ad\uff0c\u8fd9\u4e2a\u5de5\u4f5c\u533a\u76ee\u524d\u66f4\u50cf\u4e00\u4e2a\u5c1a\u672a\u5f00\u59cb\u63d0\u4ea4\u5185\u5bb9\u7684 Git \u4ed3\u5e93\uff0c"
        "\u800c\u4e0d\u662f\u53ef\u8fd0\u884c\u7684\u5e94\u7528\u3002<br/>"
        "<font name='Helvetica'>No application code, README, or project files were found. "
        "Based strictly on repo evidence, this workspace currently looks like an uninitialized Git repository rather than a runnable app.</font>"
    )
    who_its_for = (
        "\u4e3b\u8981\u7528\u6237\u753b\u50cf\uff1a<b>Not found in repo.</b> "
        "\u4ed3\u5e93\u5185\u6ca1\u6709\u51fa\u73b0\u7528\u6237\u3001\u5ba2\u6237\u3001\u89d2\u8272\u6216\u4f7f\u7528\u573a\u666f\u8bf4\u660e\u3002<br/>"
        "<font name='Helvetica'>Primary user/persona: Not found in repo.</font>"
    )
    features = [
        "\u5b58\u5728 Git \u7248\u672c\u63a7\u5236\u9aa8\u67b6\uff0c\u8bc1\u636e\u6765\u81ea <font name='Helvetica'>.git/</font> \u76ee\u5f55\u3002"
        "<br/><font name='Helvetica'>Git repository scaffold exists via the .git metadata directory.</font>",
        "\u53ef\u4ee5\u770b\u5230\u4ed3\u5e93\u914d\u7f6e\u5165\u53e3 <font name='Helvetica'>.git/config</font>\u3002"
        "<br/><font name='Helvetica'>Repository configuration is stored in .git/config.</font>",
        "\u5f53\u524d\u5206\u652f\u6307\u9488\u7531 <font name='Helvetica'>.git/HEAD</font> \u4fdd\u5b58\u3002"
        "<br/><font name='Helvetica'>The current branch reference is stored in .git/HEAD.</font>",
        "\u63d0\u4f9b\u4e86\u4e00\u7ec4 Git hook \u793a\u4f8b\u811a\u672c\uff0c\u4f4d\u4e8e <font name='Helvetica'>.git/hooks/*.sample</font>\u3002"
        "<br/><font name='Helvetica'>Sample Git hook scripts are present under .git/hooks/*.sample.</font>",
        "\u672a\u53d1\u73b0\u4efb\u4f55\u4ea7\u54c1\u529f\u80fd\u6e90\u7801\u3001\u9875\u9762\u3001\u63a5\u53e3\u6216\u6d4b\u8bd5\u3002"
        "<br/><font name='Helvetica'>No product features, UI, APIs, or tests were found.</font>",
        "\u672a\u53d1\u73b0\u5b89\u88c5\u3001\u542f\u52a8\u3001\u6784\u5efa\u6216\u90e8\u7f72\u547d\u4ee4\u3002"
        "<br/><font name='Helvetica'>No install, start, build, or deploy commands were found.</font>",
    ]
    architecture = [
        "\u7ec4\u4ef6\uff1a<b>Not found in repo.</b> "
        "\u552f\u4e00\u53ef\u786e\u8ba4\u7684\u662f Git \u5143\u6570\u636e\u76ee\u5f55\u53ca\u5176\u6807\u51c6\u5b50\u76ee\u5f55\u3002"
        "<br/><font name='Helvetica'>Components: Not found in repo beyond standard Git metadata folders.</font>",
        "\u670d\u52a1\uff1a<b>Not found in repo.</b> "
        "\u6ca1\u6709\u5e94\u7528\u670d\u52a1\u3001\u7b2c\u4e09\u65b9\u4f9d\u8d56\u6216\u540e\u53f0\u8fdb\u7a0b\u5b9a\u4e49\u3002"
        "<br/><font name='Helvetica'>Services: Not found in repo.</font>",
        "\u6570\u636e\u6d41\uff1a<b>Not found in repo.</b> "
        "\u53ea\u80fd\u89c2\u5bdf\u5230 Git \u4f1a\u8bfb\u53d6\u914d\u7f6e\u548c HEAD\uff0c\u5e76\u628a\u5bf9\u8c61\u6216\u5f15\u7528\u5199\u5165 "
        "<font name='Helvetica'>.git/objects</font> \u4e0e <font name='Helvetica'>.git/refs</font>\u3002"
        "<br/><font name='Helvetica'>Data flow: only Git-level config, HEAD, objects, and refs are observable here.</font>",
        "\u8bc1\u636e\u57fa\u7840\uff1a\u5f53\u524d <font name='Helvetica'>git status</font> \u663e\u793a "
        "<font name='Helvetica'>No commits yet on master</font>\u3002"
        "<br/><font name='Helvetica'>Evidence basis: git status reports No commits yet on master.</font>",
    ]
    run_steps = [
        "\u6253\u5f00\u6216\u514b\u9686\u8fd9\u4e2a\u4ed3\u5e93\u3002"
        "<br/><font name='Helvetica'>Open or clone the repository.</font>",
        "\u6dfb\u52a0\u9879\u76ee\u6587\u4ef6\u5e76\u521b\u5efa\u9996\u6b21\u63d0\u4ea4\u3002"
        "<br/><font name='Helvetica'>Add project files and make the initial commit.</font>",
        "\u5e94\u7528\u7ea7\u542f\u52a8\u6b65\u9aa4\uff1a<b>Not found in repo.</b>"
        "<br/><font name='Helvetica'>App-specific setup/run steps: Not found in repo.</font>",
    ]

    hero_badge = Table(
        [[Paragraph("REPO EVIDENCE ONLY", badge)]],
        colWidths=[1.55 * inch],
        hAlign="LEFT",
    )
    hero_badge.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (0, 0), colors.HexColor("#D97706")),
                ("LEFTPADDING", (0, 0), (0, 0), 7),
                ("RIGHTPADDING", (0, 0), (0, 0), 7),
                ("TOPPADDING", (0, 0), (0, 0), 4),
                ("BOTTOMPADDING", (0, 0), (0, 0), 4),
                ("BOX", (0, 0), (0, 0), 0, colors.white),
            ]
        )
    )

    left_col = [
        Paragraph("\u5b83\u662f\u4ec0\u4e48", section_cn),
        Paragraph("WHAT IT IS", section_en),
        Paragraph(what_it_is, body),
        Spacer(1, 7),
        Paragraph("\u5b83\u9002\u5408\u8c01", section_cn),
        Paragraph("WHO IT'S FOR", section_en),
        Paragraph(who_its_for, body),
        Spacer(1, 8),
        Paragraph("\u5b83\u80fd\u505a\u4ec0\u4e48", section_cn),
        Paragraph("WHAT IT DOES", section_en),
        bullet_list(features, bullet_style, colors.HexColor("#D97706")),
    ]

    right_col = [
        Paragraph("\u5b83\u5982\u4f55\u5de5\u4f5c", section_cn),
        Paragraph("HOW IT WORKS", section_en),
        bullet_list(architecture, bullet_style, colors.HexColor("#0F766E")),
        Spacer(1, 8),
        Paragraph("\u5982\u4f55\u5f00\u59cb", section_cn),
        Paragraph("HOW TO RUN", section_en),
        bullet_list(run_steps, bullet_style, colors.HexColor("#0F766E")),
    ]

    content = Table(
        [[left_col, right_col]],
        colWidths=[3.47 * inch, 3.01 * inch],
        hAlign="LEFT",
    )
    content.setStyle(
        TableStyle(
            [
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("LEFTPADDING", (0, 0), (-1, -1), 12),
                ("RIGHTPADDING", (0, 0), (-1, -1), 12),
                ("TOPPADDING", (0, 0), (-1, -1), 12),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 10),
                ("BACKGROUND", (0, 0), (0, 0), colors.HexColor("#FFF7ED")),
                ("BACKGROUND", (1, 0), (1, 0), colors.HexColor("#F0FDFA")),
                ("LINEBEFORE", (1, 0), (1, 0), 0.8, colors.HexColor("#CFE7E3")),
                ("BOX", (0, 0), (-1, -1), 0.8, colors.HexColor("#D9E2EC")),
            ]
        )
    )

    story = [
        hero_badge,
        Spacer(1, 8),
        Paragraph("\u4ed3\u5e93\u5e94\u7528\u6458\u8981 / Repo App Summary", title),
        Paragraph(
            "\u5355\u9875\u4e2d\u82f1\u6df7\u6392\u7b80\u4ecb\uff0c\u4e25\u683c\u53ea\u6839\u636e\u4ed3\u5e93\u5185\u53ef\u89c1\u8bc1\u636e\u751f\u6210\u3002"
            "\u5f53\u524d\u4ed3\u5e93\u4ec5\u53d1\u73b0 Git \u5143\u6570\u636e\uff0c\u6ca1\u6709\u53d1\u73b0\u5e94\u7528\u4ee3\u7801\u6216\u6587\u6863\u3002 "
            "<font name='Helvetica'>A one-page bilingual summary generated strictly from repository evidence. "
            "Only Git metadata is present; no app code or docs were found.</font>",
            kicker,
        ),
        content,
        Spacer(1, 8),
        Paragraph(
            "Evidence checked: <font name='Helvetica'>C:\\Users\\lihao\\Documents\\New project\\.git\\config</font> | "
            "<font name='Helvetica'>C:\\Users\\lihao\\Documents\\New project\\.git\\HEAD</font> | "
            "<font name='Helvetica'>C:\\Users\\lihao\\Documents\\New project\\.git\\hooks\\pre-commit.sample</font> | "
            "<font name='Helvetica'>git status -&gt; No commits yet on master</font>",
            evidence,
        ),
    ]

    doc.build(story)
    print(PDF_PATH)


if __name__ == "__main__":
    main()
