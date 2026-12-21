"""Build the editable RECOVER-X presentation using only Python's standard library."""
from pathlib import Path
from xml.sax.saxutils import escape
from zipfile import ZipFile, ZIP_DEFLATED

OUT = Path(__file__).with_name("RECOVER-X_Internal_Hackathon.pptx")
EMU = 914400
NS = 'xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main"'
R = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
PK = "http://schemas.openxmlformats.org/package/2006/relationships"
NAVY, DARK, WHITE, TEAL, INK, MUTED, PALE, LINE, AMBER = "10243B", "18344F", "FFFFFF", "008D88", "152C43", "52687B", "EAF4F4", "D5E0E8", "A65B00"
def u(n): return str(round(n * EMU))
def fill(c): return f'<a:solidFill><a:srgbClr val="{c}"/></a:solidFill>'
def esc(s): return escape(str(s), {'"': '&quot;'})
class Slide:
    def __init__(self, title, section, index, source, dark=False):
        self.items = []
        self.dark = dark
        self.bg = NAVY if dark else WHITE
        self.rect(0, 0, 13.333333, .09, TEAL)
        self.txt(.55, .24, 8, .25, "RECOVER-X  /  UVCE MARVEL", 12, TEAL if not dark else "54DDD1", bold=True)
        self.txt(9.1, .24, 3.65, .25, section.upper(), 11, "B8CBD9" if dark else MUTED, align="r")
        if title: self.txt(.55, .72, 12.1, .65, title, 32, WHITE if dark else INK, bold=True)
        self.rect(.55, 7.04, 12.2, .012, "38536B" if dark else LINE)
        self.txt(.55, 7.12, 11.4, .22, source, 9, "B8CBD9" if dark else MUTED)
        self.txt(12.03, 7.1, .72, .25, f"{index:02d} / 12", 10, "B8CBD9" if dark else MUTED, align="r")
    def shape(self, x,y,w,h, geom, color, border=None, dash=False):
        i=len(self.items)+2
        line = f'<a:ln w="12700">{fill(border)}' + ('<a:prstDash val="dash"/>' if dash else '') + '</a:ln>' if border else '<a:ln><a:noFill/></a:ln>'
        f = fill(color) if color else '<a:noFill/>'
        self.items.append(f'<p:sp><p:nvSpPr><p:cNvPr id="{i}" name="Shape {i}"/><p:cNvSpPr/><p:nvPr/></p:nvSpPr><p:spPr><a:xfrm><a:off x="{u(x)}" y="{u(y)}"/><a:ext cx="{u(w)}" cy="{u(h)}"/></a:xfrm><a:prstGeom prst="{geom}"><a:avLst/></a:prstGeom>{f}{line}</p:spPr></p:sp>')
    def rect(self,x,y,w,h,c,border=None,dash=False): self.shape(x,y,w,h,"rect",c,border,dash)
    def txt(self,x,y,w,h,s,size=18,color=INK,bold=False,align="l"):
        i=len(self.items)+2
        paragraphs=[]
        for line in str(s).split("\n"):
            paragraphs.append(f'<a:p><a:pPr algn="{align}"/><a:r><a:rPr lang="en-US" sz="{int(size*100)}" b="{int(bold)}">{fill(color)}<a:latin typeface="Arial"/></a:rPr><a:t>{esc(line)}</a:t></a:r><a:endParaRPr lang="en-US" sz="{int(size*100)}"/></a:p>')
        self.items.append(f'<p:sp><p:nvSpPr><p:cNvPr id="{i}" name="Text {i}"/><p:cNvSpPr txBox="1"/><p:nvPr/></p:nvSpPr><p:spPr><a:xfrm><a:off x="{u(x)}" y="{u(y)}"/><a:ext cx="{u(w)}" cy="{u(h)}"/></a:xfrm><a:prstGeom prst="rect"><a:avLst/></a:prstGeom><a:noFill/><a:ln><a:noFill/></a:ln></p:spPr><p:txBody><a:bodyPr wrap="square" lIns="0" tIns="0" rIns="0" bIns="0" anchor="t"/><a:lstStyle/>{"".join(paragraphs)}</p:txBody></p:sp>')
    def placeholder(self,x,y,w,h,label):
        self.rect(x,y,w,h,"F4F7F9",LINE,True)
        self.txt(x+.22,y+h/2-.28,w-.44,.65,label,16,MUTED,align="ctr")
    def node(self,x,y,w,h,label,sub=""):
        self.rect(x,y,w,h,DARK)
        self.txt(x+.13,y+.16,w-.26,.4,label,18,WHITE,True, "ctr")
        if sub: self.txt(x+.13,y+.62,w-.26,h-.65,sub,13,"B8CBD9",align="ctr")
    def arrow(self,x,y,w=.35): self.shape(x,y,w,.18,"rightArrow",TEAL)
    def xml(self):
        return f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><p:sld {NS}><p:cSld><p:bg><p:bgPr>{fill(self.bg)}<a:effectLst/></p:bgPr></p:bg><p:spTree><p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr><p:grpSpPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="0" cy="0"/><a:chOff x="0" y="0"/><a:chExt cx="0" cy="0"/></a:xfrm></p:grpSpPr>{"".join(self.items)}</p:spTree></p:cSld><p:clrMapOvr><a:masterClrMapping/></p:clrMapOvr></p:sld>'
slides=[]
def add(title,section,source,dark=False):
    s=Slide(title,section,len(slides)+1,source,dark); slides.append(s); return s
def point(s,y,head,body,x=.65,w=6.0):
    s.rect(x,y+.06,.045,.42,TEAL)
    s.txt(x+.18,y,w-.18,.36,head,19,INK,True)
    s.txt(x+.18,y+.42,w-.18,.75,body,16,MUTED)

s=add("", "Internal selection 2027","UVCE MARVEL  /  IN-SPACe CanSat 2027  /  Preliminary concept",True)
s.txt(.7,1.55,11.5,1.0,"RECOVER-X",54,WHITE,True)
s.txt(.72,2.72,10.7,1.25,"Autonomous Dual-Stage CanSat\nDescent & Recovery System",30,WHITE)
s.rect(.72,4.55,3.0,.055,"54DDD1")
s.txt(.72,4.85,10,.7,"Engineering concept  /  Internal hackathon review",19,"B8CBD9")
s=add("Problem Statement","01  /  Requirements","Source: Official Problem Statement, pp. 1–2")
point(s,1.65,"Envelope and mass","Outer structure ≤ 150 mm diameter × 400 mm height. Recovery mechanisms ≤ 300 g.")
point(s,3.02,"Descent profile","Launch at 1000 ± 100 m AGL. Primary: 15–25 m/s. Secondary: 1–3 m/s.")
point(s,4.39,"Deployment and loads","Secondary deploys at 600 ± 10 m AGL. Structure must withstand 15 G launch and 30 G shock.")
s.rect(7.3,1.65,5.35,4.9,NAVY)
s.txt(7.65,2.05,4.65,.45,"Safety constraint",21,WHITE,True)
s.txt(7.65,2.75,4.6,1.6,"Primary deploys immediately after rocket ejection. Hazardous chemical and pyrotechnic deployment are prohibited.",20,WHITE)
s.txt(7.65,5.36,4.5,.8,"Scope: descent subsystem and ground station UI.",16,"B8CBD9")
s=add("Proposed Solution","02  /  Concept","Source: Official Problem Statement, pp. 1–2; Engineering Report, pp. 2–4")
s.txt(.65,1.55,11.8,.5,"Two independent descent stages with a non-pyrotechnic secondary release.",20,MUTED)
for x,label,sub in [( .7,"01  Ejection","Primary parachute deploys immediately"),(4.85,"02  Primary","Target 15–25 m/s until the release window"),(9.0,"03  Secondary","Target 1–3 m/s to landing")]:
    s.node(x,2.55,3.55,1.65,label,sub)
s.arrow(4.34,3.25,.4); s.arrow(8.49,3.25,.4)
s.rect(.7,5.05,11.85,1.18,PALE)
s.txt(.95,5.27,11.3,.75,"Concept only. Final mass, packing and opening loads remain to be verified.",18,INK)
s=add("Overall System Architecture","03  /  Interfaces","Source: Engineering Report, pp. 3–4, 7–8")
for x,w,l,sub in [(.75,3.0,"Sensors","Barometer + IMU"),(4.45,3.0,"Controller","State estimation"),(9.0,3.55,"Release","Mechanical latch")]:
    s.node(x,2.05,w,1.5,l,sub)
s.arrow(3.96,2.7,.32); s.arrow(7.75,2.7,.65)
s.rect(5.91,3.55,.07,.65,TEAL)
s.node(4.45,4.2,3.0,1.5,"Ground station","Telemetry display")
s.txt(7.8,4.25,4.5,1.4,"Proposed telemetry link carries state and health. Link and release hardware remain open.",17,MUTED)
s=add("Mechanical Design","04  /  Packaging","Source: Engineering Report, p. 6; Official Problem Statement, pp. 1–2")
point(s,1.7,"Envelope","Separate primary and secondary pack bays within the outer structure.",w=5.6)
point(s,3.12,"Load path","Concept: transfer canopy loads through a bulkhead and structural rails.",w=5.6)
point(s,4.54,"Exterior","Round edges and recess fasteners. Enclose electronics and provide pressure access.",w=5.6)
s.placeholder(6.65,1.7,5.95,4.55,"CAD placeholder\nSection view / exploded assembly")
s=add("Parachute Design and Calculations","05  /  Sizing","Source: Engineering Report, pp. 4–5; Gap Analysis, p. 2")
s.txt(.65,1.55,11.9,.5,"Steady descent estimate     A = 2mg / (ρ Cᴅ v²)",21,INK,True)
s.txt(.65,2.15,11.8,.45,"Illustrative assumptions: m = 1.00 kg, ρ = 1.10 kg/m³, Cᴅ = 0.80.",16,MUTED)
for x,l,v,sub in [(.7,"Primary","0.099 m²","15 m/s"),(4.75,"Secondary","2.48 m²","3 m/s"),(8.8,"Speed ratio²","25","15 / 3 m/s")]:
    s.rect(x,2.95,3.7,1.62,PALE)
    s.txt(x+.18,3.10,3.3,.35,l,15,MUTED,True)
    s.txt(x+.18,3.48,3.3,.5,v,25,INK,True)
    s.txt(x+.18,4.05,3.3,.35,sub,15,MUTED)
s.txt(.7,5.0,11.9,.65,"Open conflict: earlier 0.45 m² primary area implies ~7 m/s under these assumptions.",18,AMBER,True)
s.txt(.7,5.82,11.8,.75,"The gap report uses 0.75 kg and varying density. Confirm mass and drag coefficient. The ratio is not a measured opening shock.",16,MUTED)
s=add("Deployment and Release Mechanism","06  /  Concept","Source: Engineering Report, pp. 6–7; Gap Analysis, p. 1")
point(s,1.7,"Primary stage","Immediate deployment after rocket ejection is required.",w=5.7)
point(s,3.02,"Secondary stage","Candidate mechanical latch and servo release at the altitude window.",w=5.7)
point(s,4.34,"Load management","Consider a shock cord and controlled inflation. Validate transient loads.",w=5.7)
s.placeholder(6.65,1.7,5.95,4.55,"Release schematic placeholder\nLatch / load path / pack separation")
s=add("Electronics Architecture","07  /  Sensing","Source: Engineering Report, p. 7; Gap Analysis, p. 1")
for x,w,l,sub in [(.7,2.8,"BMP280","Candidate barometer"),(4.15,2.8,"ESP32","Candidate controller"),(7.6,2.8,"Servo","Candidate actuator")]:
    s.node(x,2.0,w,1.45,l,sub)
s.arrow(3.65,2.62,.35); s.arrow(7.1,2.62,.35)
s.txt(.75,4.05,6.0,.55,"Sensor selection remains open",19,INK,True)
s.txt(.75,4.65,5.9,1.3,"MPU6050 ±16 g range may clip at shock. Evaluate a high-g sensor if shock measurement is required.",17,MUTED)
s.placeholder(7.35,3.92,5.25,2.55,"Circuit schematic placeholder\nPower rails / interfaces / protection")
s=add("Autonomous Flight Algorithm","08  /  State logic","Source: Engineering Report, pp. 4, 8; Gap Analysis, p. 3")
for x,l,sub in [(.65,"Idle","Set ground reference"),(3.18,"Ascent","Track flight state"),(5.71,"Primary","Monitor AGL"),(8.24,"Secondary","Observe descent"),(10.77,"Landed","Log / beacon")]:
    s.node(x,2.25,2.0,1.32,l,sub)
for x in [2.75,5.28,7.81,10.34]: s.arrow(x,2.82,.32)
s.rect(.7,4.25,11.9,1.98,PALE)
s.txt(.95,4.48,11.4,.45,"Proposed safeguards",19,INK,True)
s.txt(.95,5.02,11.3,1.0,"Filter pressure-derived altitude and confirm descent near 600 m AGL. Flag stale or invalid readings. Verify trigger latency and the ±10 m window in simulation and bench tests.",17,MUTED)
s=add("Ground Station Dashboard","09  /  Operator view","Source: Engineering Report, p. 8; Gap Analysis, p. 2")
point(s,1.7,"Flight monitoring","Proposed view of altitude, vertical speed and current state.",w=5.7)
point(s,3.05,"Recovery support","Show last valid position when location data is available.",w=5.7)
point(s,4.4,"Data provenance","Label simulated, recorded and live data clearly.",w=5.7)
s.placeholder(6.65,1.7,5.95,4.55,"Dashboard screenshot placeholder\nNo working dashboard yet")
s=add("Validation, Safety and Risk Analysis","10  /  Verification","Source: Engineering Report, pp. 9–10; Gap Analysis, pp. 1–2")
for y,head,body in [(1.65,"Opening shock","Review transient load model and cord response. Measure under approved test conditions."),(2.85,"Packing and deployment","Check bay fit, line separation and latch operation. Record mass on a calibrated scale."),(4.05,"Altitude accuracy","Assess static pressure error and filtering delay. Verify sensor range and fault handling.")]:
    point(s,y,head,body,w=7.15)
s.rect(8.55,1.7,4.05,4.65,NAVY)
s.txt(8.85,2.05,3.45,.5,"Evidence status",20,WHITE,True)
s.txt(8.85,2.75,3.4,1.35,"Analysis: preliminary\nBench tests: pending\nFlight qualification: pending",15,"B8CBD9")
s.placeholder(8.85,4.35,3.45,1.65,"Simulation plot\nplaceholder")
s=add("Conclusion and Future Development","11  /  Next steps","Source: Official Problem Statement, pp. 1–2; Engineering Report, p. 11",True)
s.txt(.7,1.65,11.7,.8,"The dual-stage concept remains at preliminary design maturity.",24,WHITE,True)
for y,n,t in [(2.75,"01","Confirm mass, canopy sizing and sensor selection."),(3.65,"02","Produce CAD, circuit schematic and release drawings."),(4.55,"03","Implement firmware and dashboard, then run labeled simulations."),(5.45,"04","Plan supervised tests and record verification evidence.")]:
    s.txt(.75,y,.65,.4,n,17,"54DDD1",True); s.txt(1.5,y,10.7,.65,t,19,WHITE)

def rels(entries):
    return '<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="'+PK+'">' + ''.join(f'<Relationship Id="{i}" Type="{R}/{t}" Target="{target}"/>' for i,t,target in entries) + '</Relationships>'
group='<p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr><p:grpSpPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="0" cy="0"/><a:chOff x="0" y="0"/><a:chExt cx="0" cy="0"/></a:xfrm></p:grpSpPr>'
clr='<p:clrMap accent1="accent1" accent2="accent2" accent3="accent3" accent4="accent4" accent5="accent5" accent6="accent6" bg1="lt1" bg2="lt2" folHlink="folHlink" hlink="hlink" tx1="dk1" tx2="dk2"/>'
theme_colors={"dk1":NAVY,"lt1":WHITE,"dk2":INK,"lt2":PALE,"accent1":TEAL,"accent2":DARK,"accent3":MUTED,"accent4":AMBER,"accent5":"54DDD1","accent6":LINE,"hlink":TEAL,"folHlink":MUTED}
theme=f'<a:theme xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" name="RECOVER-X"><a:themeElements><a:clrScheme name="RECOVER-X">' + ''.join(f'<a:{k}><a:srgbClr val="{v}"/></a:{k}>' for k,v in theme_colors.items()) + '</a:clrScheme><a:fontScheme name="Arial"><a:majorFont><a:latin typeface="Arial"/><a:ea typeface=""/><a:cs typeface=""/></a:majorFont><a:minorFont><a:latin typeface="Arial"/><a:ea typeface=""/><a:cs typeface=""/></a:minorFont></a:fontScheme><a:fmtScheme name="Standard"><a:fillStyleLst>' + fill(WHITE)*3 + '</a:fillStyleLst><a:lnStyleLst>' + ('<a:ln w="12700">'+fill(LINE)+'<a:prstDash val="solid"/></a:ln>')*3 + '</a:lnStyleLst><a:effectStyleLst>' + '<a:effectStyle><a:effectLst/></a:effectStyle>'*3 + '</a:effectStyleLst><a:bgFillStyleLst>' + fill(WHITE)*3 + '</a:bgFillStyleLst></a:fmtScheme></a:themeElements></a:theme>'
types=[('/ppt/presentation.xml','application/vnd.openxmlformats-officedocument.presentationml.presentation.main+xml'),('/ppt/slideMasters/slideMaster1.xml','application/vnd.openxmlformats-officedocument.presentationml.slideMaster+xml'),('/ppt/slideLayouts/slideLayout1.xml','application/vnd.openxmlformats-officedocument.presentationml.slideLayout+xml'),('/ppt/theme/theme1.xml','application/vnd.openxmlformats-officedocument.theme+xml')]
types += [(f'/ppt/slides/slide{i}.xml','application/vnd.openxmlformats-officedocument.presentationml.slide+xml') for i in range(1,13)]
ct='<?xml version="1.0" encoding="UTF-8"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/>' + ''.join(f'<Override PartName="{p}" ContentType="{t}"/>' for p,t in types) + '</Types>'
pres=f'<p:presentation {NS}><p:sldMasterIdLst><p:sldMasterId id="2147483648" r:id="rId1"/></p:sldMasterIdLst><p:sldIdLst>' + ''.join(f'<p:sldId id="{255+i}" r:id="rId{i+1}"/>' for i in range(1,13)) + '</p:sldIdLst><p:sldSz cx="12192000" cy="6858000" type="screen16x9"/><p:notesSz cx="6858000" cy="9144000"/></p:presentation>'
master=f'<p:sldMaster {NS}><p:cSld name="RECOVER-X"><p:spTree>{group}</p:spTree></p:cSld>{clr}<p:sldLayoutIdLst><p:sldLayoutId id="2147483649" r:id="rId1"/></p:sldLayoutIdLst><p:txStyles><p:titleStyle/><p:bodyStyle/><p:otherStyle/></p:txStyles></p:sldMaster>'
layout=f'<p:sldLayout {NS} type="blank" preserve="1"><p:cSld name="Blank"><p:spTree>{group}</p:spTree></p:cSld><p:clrMapOvr><a:masterClrMapping/></p:clrMapOvr></p:sldLayout>'
with ZipFile(OUT,"w",ZIP_DEFLATED) as z:
    for name,data in {'[Content_Types].xml':ct,'_rels/.rels':rels([('rId1','officeDocument','ppt/presentation.xml')]),'ppt/presentation.xml':pres,'ppt/_rels/presentation.xml.rels':rels([('rId1','slideMaster','slideMasters/slideMaster1.xml')]+[(f'rId{i+1}','slide',f'slides/slide{i}.xml') for i in range(1,13)]),'ppt/slideMasters/slideMaster1.xml':master,'ppt/slideMasters/_rels/slideMaster1.xml.rels':rels([('rId1','slideLayout','../slideLayouts/slideLayout1.xml'),('rId2','theme','../theme/theme1.xml')]),'ppt/slideLayouts/slideLayout1.xml':layout,'ppt/slideLayouts/_rels/slideLayout1.xml.rels':rels([('rId1','slideMaster','../slideMasters/slideMaster1.xml')]),'ppt/theme/theme1.xml':theme}.items():
        z.writestr(name,data)
    for i,s in enumerate(slides,1):
        z.writestr(f'ppt/slides/slide{i}.xml',s.xml())
        z.writestr(f'ppt/slides/_rels/slide{i}.xml.rels',rels([('rId1','slideLayout','../slideLayouts/slideLayout1.xml')]))
print(OUT)
