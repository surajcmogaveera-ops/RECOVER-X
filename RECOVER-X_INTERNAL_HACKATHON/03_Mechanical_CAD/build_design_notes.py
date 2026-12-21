"""Create the concept notes PDF using the FreeCAD Python environment."""
from pathlib import Path
import textwrap
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.patches import Rectangle
from PIL import Image

ROOT = Path(__file__).resolve().parent
NAVY, INK, MUTED, TEAL, LIGHT = "#10243b", "#18344f", "#52687b", "#008d88", "#edf3f7"
plt.rcParams.update({"font.family":"DejaVu Sans", "pdf.fonttype":42})

def page(title, number):
    fig=plt.figure(figsize=(8.27,11.69), facecolor="white")
    fig.add_artist(Rectangle((0,.91),1,.09,transform=fig.transFigure,color=NAVY,clip_on=False))
    fig.add_artist(Rectangle((0,.905),1,.005,transform=fig.transFigure,color=TEAL,clip_on=False))
    fig.text(.07,.956,"RECOVER-X  /  UVCE MARVEL",color="white",size=13,weight="bold",va="center")
    fig.text(.07,.866,title,color=INK,size=22,weight="bold",va="top")
    fig.text(.07,.035,"Conceptual CAD  |  Internal design review",color=MUTED,size=9)
    fig.text(.93,.035,str(number),color=MUTED,size=9,ha="right")
    return fig

def paragraph(fig, y, heading, body, width=87):
    fig.text(.07,y,heading,color=TEAL,size=12,weight="bold",va="top")
    lines=textwrap.wrap(body,width=width)
    fig.text(.07,y-.027,"\n".join(lines),color=INK,size=10.2,linespacing=1.4,va="top")
    return y-.04-len(lines)*.018

with PdfPages(ROOT/"Mechanical_Design_Notes.pdf") as pdf:
    fig=page("Mechanical design notes",1)
    fig.text(.07,.823,"Dual-parachute packaging concept  /  Revision 1",color=MUTED,size=11)
    im=Image.open(ROOT/"Isometric_View.png")
    im=im.crop((550,30,1040,1170))
    ax=fig.add_axes([.07,.38,.30,.41])
    ax.imshow(im); ax.axis("off")
    fig.text(.42,.785,"Design envelope",color=TEAL,size=13,weight="bold",va="top")
    fig.text(.42,.745,"150 mm maximum outer diameter\n400 mm maximum outer height\n300 g recovery mechanism limit",color=INK,size=11,linespacing=1.5,va="top")
    fig.text(.42,.62,"\n".join(textwrap.wrap("The model uses the maximum envelope as a reference. The mass of the recovery mechanisms has not been measured.",46)),color=MUTED,size=10,linespacing=1.4,va="top")
    fig.text(.42,.50,"View conventions",color=TEAL,size=13,weight="bold",va="top")
    fig.text(.42,.46,"\n".join(textwrap.wrap("The shell is transparent in assembly views. The longitudinal cutaway removes half of the shell for visibility. The exploded view uses displaced links.",46)),color=MUTED,size=10,linespacing=1.4,va="top")
    paragraph(fig,.34,"Packaging concept","The upper bay represents the primary parachute volume. The middle bay represents the secondary volume. Two partitions separate these volumes from each other and from the lower electronics region. The electronics and sensor blocks are space placeholders.")
    paragraph(fig,.19,"Source","Official Problem Statement, pp. 1–2, provides the envelope and recovery mass limit. All internal dimensions shown are concept assumptions.")
    pdf.savefig(fig); plt.close(fig)
    fig=page("Assumptions and limitations",2)
    y=.82
    y=paragraph(fig,y,"Assumed geometry","Shell wall 2 mm, partition thickness 3 mm, end covers 2 mm and partition radial clearance 0.5 mm are visual assumptions. Pack volumes are 108 mm diameter cylinders. Primary height is 132 mm and secondary height is 122 mm. All placements and enclosure sizes are provisional.")
    y=paragraph(fig,y-.015,"Non-functional placeholders","Actuator and retention blocks represent reserved space only. They contain no working release geometry or deployment instructions. The pack volumes do not represent measured fabric packing or verified canopy size.")
    y=paragraph(fig,y-.015,"Engineering status","No material, wall thickness, structural strength, mass compliance or manufacturing process has been validated. The model does not demonstrate 15 G launch or 30 G shock capability. No physical prototype or test evidence is represented.")
    y=paragraph(fig,y-.015,"Editing the model","Open the FCStd file in FreeCAD. Edit the Concept dimensions spreadsheet for the envelope and assumed shell and partition thicknesses. Individual primitive dimensions and placements remain editable in the model tree. Recheck fit and interference after changes.")
    y=paragraph(fig,y-.015,"View files","Isometric, front and top views show the assembly. The sectional view cuts the shell only. The exploded view uses the hidden Exploded view links group. The labeled component diagram uses a color key for the cutaway.")
    pdf.savefig(fig); plt.close(fig)
print(ROOT/"Mechanical_Design_Notes.pdf")
