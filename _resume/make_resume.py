import sys
from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_RIGHT
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Table,
                                TableStyle, HRFlowable, ListFlowable, ListItem)

OUT = sys.argv[1]

NAVY = colors.HexColor("#1e3a5f")
BLUE = colors.HexColor("#2f6db5")
GREY = colors.HexColor("#6b7280")
TEXT = colors.HexColor("#1f2937")
RULE = colors.HexColor("#c7d2e0")

base = dict(fontName="Helvetica", fontSize=9.6, leading=13, textColor=TEXT)
name = ParagraphStyle("name", fontName="Helvetica-Bold", fontSize=24, leading=28, textColor=NAVY)
role = ParagraphStyle("role", fontName="Helvetica-Bold", fontSize=12.5, leading=17, textColor=BLUE)
contact = ParagraphStyle("contact", fontName="Helvetica", fontSize=8.8, leading=12, textColor=GREY)
h2 = ParagraphStyle("h2", fontName="Helvetica-Bold", fontSize=11, leading=14, textColor=NAVY, spaceBefore=10)
body = ParagraphStyle("body", alignment=TA_LEFT, **base)
job = ParagraphStyle("job", fontName="Helvetica-Bold", fontSize=10.2, leading=13.5, textColor=TEXT)
dates = ParagraphStyle("dates", fontName="Helvetica-Oblique", fontSize=9, leading=13.5, textColor=GREY, alignment=TA_RIGHT)
sub = ParagraphStyle("sub", fontName="Helvetica-Bold", fontSize=9.2, leading=12.5, textColor=BLUE)
bullet = ParagraphStyle("bullet", **base)

W = letter[0] - 1.4 * inch - 12  # frame has 6pt padding each side


def section(title):
    return [Paragraph(title.upper(), h2),
            HRFlowable(width="100%", thickness=0.8, color=RULE, spaceBefore=2, spaceAfter=6)]


def header_row(left, right):
    t = Table([[Paragraph(left, job), Paragraph(right, dates)]], colWidths=[W * 0.72, W * 0.28])
    t.setStyle(TableStyle([("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 0),
                           ("TOPPADDING", (0, 0), (-1, -1), 0), ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
                           ("VALIGN", (0, 0), (-1, -1), "TOP")]))
    return t


def bullets(items):
    return ListFlowable([ListItem(Paragraph(i, bullet), leftIndent=12, value="•") for i in items],
                        bulletType="bullet", start="•", leftIndent=12, bulletFontSize=8,
                        bulletColor=BLUE, spaceBefore=2, spaceAfter=7)


story = [
    Paragraph("IVAN LARININ", name),
    Paragraph("Tools Programmer / Technical Artist (Unreal C++)", role),
    Paragraph("Montreal, QC&nbsp;&nbsp;|&nbsp;&nbsp;ilarin75@gmail.com&nbsp;&nbsp;|&nbsp;&nbsp;"
              '<link href="https://veltrynox.github.io" color="#2f6db5">veltrynox.github.io</link>&nbsp;&nbsp;|&nbsp;&nbsp;'
              '<link href="https://github.com/Veltrynox" color="#2f6db5">github.com/Veltrynox</link>&nbsp;&nbsp;|&nbsp;&nbsp;'
              '<link href="https://www.linkedin.com/in/ivan-larinin-7b935367/" color="#2f6db5">linkedin.com/in/ivan-larinin-7b935367</link>',
              contact),
    Spacer(1, 4),
    HRFlowable(width="100%", thickness=1.6, color=BLUE, spaceBefore=4, spaceAfter=2),
]

story += section("Summary")
story.append(Paragraph(
    "Tools &amp; Technical Artist who builds Unreal Engine C++ tools, shaders and procedural systems. "
    "Film VFX at <b>DNEG</b> on <b><i>Dune: Part One</i></b> and <b><i>Dune: Part Three</i></b>. "
    "Shipped two games solo, including a VR title on the <b>Meta Horizon Store</b> built in UE5 C++.", body))

story += section("Experience")

story.append(header_row("Independent Game &amp; Tools Developer", "2021 – Present"))
story.append(Paragraph("Solo&nbsp;&nbsp;|&nbsp;&nbsp;Montreal, QC", sub))
story.append(bullets([
    "<b>Carve-o-Lantern</b> (Meta Horizon Store, UE5 C++). Shipped solo, from prototype to store release. "
    "The pumpkin is a signed distance field carved with 25 tools and remeshed asynchronously; "
    "a 150k-triangle pumpkin rebuilds in 17–29 ms on Quest.",
    "<b>Star Bazaar</b> (Godot 4, playable in browser). Solo design, code and release of a space trading strategy game.",
    "<b>Quest System plugin</b> (UE5 C++, Slate). Visual quest graph editor inside the Unreal editor; "
    "a world subsystem runs the graph as a multi-root DAG and saves quest state to JSON.",
]))

story.append(header_row("Senior Technical FX &amp; Pipeline Specialist", "2019 – 2021&nbsp;&nbsp;·&nbsp;&nbsp;2025 – 2026"))
story.append(Paragraph("DNEG&nbsp;&nbsp;|&nbsp;&nbsp;Credits: <i>Dune: Part One</i>, <i>Dune: Part Three</i>", sub))
story.append(bullets([
    "On <i>Dune: Part One</i>, wrote a custom C++ / OpenCL sand dune simulation node. It moves sand with a "
    "cellular-automata mass transfer algorithm instead of a heavy grain solver, keeping large landscapes fast to simulate.",
    "Built procedural simulation systems for large-scale environment effects, and data exchange and ingestion "
    "pipelines between procedural DCC packages and the production rendering pipeline.",
]))

story += section("Selected Graphics &amp; Tools Work")
story.append(bullets([
    "<b>Ocean shader</b> (compute shader, HLSL). Moved Gerstner wave math from the vertex shader to a compute shader, "
    "so simulation cost no longer depends on mesh density; distance-based tessellation and underwater split view.",
    "<b>Caustics projector shader</b> (HLSL, URP). Depth reconstruction, box-bounds clipping, wave normal distortion, chromatic aberration.",
    "<b>Scatter Brush editor tool</b> (C#). Paints prefabs onto terrain in the Scene View with normal alignment, hotkeys and full Undo.",
]))

story += section("Skills")
skills = [
    ("Unreal Engine 5", "C++, Slate, Blueprint, Subsystems, editor plugins"),
    ("Graphics", "HLSL, compute shaders, SDFs, GPU instancing, tessellation"),
    ("Languages", "C++, C#, HLSL, Python, OpenCL, GDScript, JavaScript"),
    ("Also", "Unity, Godot, Houdini, Git, Perforce, web-based tools"),
]
t = Table([[Paragraph(f"<b>{k}</b>", body), Paragraph(v, body)] for k, v in skills],
          colWidths=[W * 0.2, W * 0.8])
t.setStyle(TableStyle([("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 0),
                       ("TOPPADDING", (0, 0), (-1, -1), 1), ("BOTTOMPADDING", (0, 0), (-1, -1), 1)]))
story.append(t)

doc = SimpleDocTemplate(OUT, pagesize=letter, leftMargin=0.7 * inch, rightMargin=0.7 * inch,
                        topMargin=0.6 * inch, bottomMargin=0.6 * inch,
                        title="Ivan Larinin - Resume", author="Ivan Larinin",
                        subject="Tools Programmer / Technical Artist (Unreal C++)")
doc.build(story)
print("ok")
