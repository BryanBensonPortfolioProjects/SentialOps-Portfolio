from pathlib import Path
import csv, math, textwrap
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor, white
from reportlab.lib.utils import ImageReader
from reportlab.lib.pagesizes import letter
from reportlab.platypus import Table,TableStyle,Paragraph
from reportlab.lib.styles import ParagraphStyle
from pypdf import PdfReader,PdfWriter

D=Path(__file__).parent
baseline=[4,6,5,3,7,4,5,6,5,5,4,6,5,7,3,6,4,5,5,5]
post=[2,1,3,2,1,2,3,1,2,3,2,2,1,3,2,2,1,2,3,2]
assert sum(baseline)==100 and sum(post)==40,(sum(baseline),sum(post))
cats=["Missing final scan","Wrong label","Duplicate label","Damaged label","Wrong staging lane"]
before=[50,25,12,8,5]; after=[10,14,7,5,4]
assert sum(before)==sum(baseline) and sum(after)==sum(post)
with (D/"daily-inspection-data.csv").open("w",newline="") as f:
 w=csv.writer(f); w.writerow(["scenario","phase","workday","orders_inspected","orders_with_one_classified_defect"]); 
 for name,arr in [("baseline",baseline),("illustrative_followup",post)]:
  w.writerows([["FICTIONAL DEMONSTRATION",name,i,100,k] for i,k in enumerate(arr,1)])
with (D/"defect-categories.csv").open("w",newline="") as f:
 w=csv.writer(f); w.writerow(["scenario","defect_category","baseline_count","illustrative_followup_count"]);w.writerows([["FICTIONAL DEMONSTRATION",x,b,a] for x,b,a in zip(cats,before,after)])
rate1=sum(baseline)/2000; rate2=sum(post)/2000; rel=(rate1-rate2)/rate1; ucl=rate1+3*math.sqrt(rate1*(1-rate1)/100); lcl=max(0,rate1-3*math.sqrt(rate1*(1-rate1)/100))
assert round(rel,4)==0.6 and round((sum(baseline)-sum(post))*85)==5100
print("Validated: baseline",rate1,"post",rate2,"reduction",rel,"UCL",ucl)
NAVY="#102435"; TEAL="#087F84"; BLUE="#2875A6"; ORANGE="#C06D14"; GRAY="#52616B"; GRID="#DCE5EA"
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":11,"axes.spines.top":False,"axes.spines.right":False,"axes.labelcolor":NAVY,"xtick.color":NAVY,"ytick.color":NAVY,"axes.titlecolor":NAVY,"text.color":NAVY})
def save(fig,name,subtitle):
 fig.text(.015,.015,"ILLUSTRATIVE PORTFOLIO SIMULATION | Fictional inputs; independently calculated, not VeriResolve output.",fontsize=9,c=GRAY)
 fig.text(.015,.055,subtitle,fontsize=10,c=GRAY)
 fig.savefig(D/name,dpi=160,bbox_inches="tight",facecolor="white");plt.close(fig)
fig,ax=plt.subplots(figsize=(10,5)); fig.subplots_adjust(bottom=.25,top=.84,right=.87)
x=np.arange(5); bars=ax.bar(x,before,color=[TEAL,BLUE,BLUE,BLUE,BLUE],width=.66);ax.bar_label(bars,padding=3);ax.set_xticks(x,["Missing final\nscan","Wrong label","Duplicate label","Damaged label","Wrong staging\nlane"]);ax.set_ylim(0,58);ax.set_ylabel("Defective orders");ax.grid(axis="y",alpha=.22);ax.set_axisbelow(True)
a=ax.twinx();a.plot(x,np.cumsum(before)/sum(before)*100,color=ORANGE,marker="o",lw=2.5);a.set_ylim(0,112);a.set_ylabel("Cumulative share (%)",color=ORANGE);a.axhline(80,color=ORANGE,ls="--",alpha=.6);a.spines["right"].set_visible(True)
for i,v in enumerate(np.cumsum(before)):a.annotate(f"{v}%",(i,v),xytext=(0,7),textcoords="offset points",ha="center",color=ORANGE)
fig.suptitle("Pareto analysis | Baseline defect categories",x=.1,ha="left",fontweight="bold",fontsize=17)
save(fig,"pareto.png","The two leading categories account for 75% of the 100 fictional baseline defects.")
fig,ax=plt.subplots(figsize=(10,4.9));fig.subplots_adjust(bottom=.22,top=.84);days=np.arange(1,41);ax.plot(days[:20],np.array(baseline)/100*100,"o-",color=BLUE,label="Baseline");ax.plot(days[20:],np.array(post)/100*100,"o-",color=TEAL,label="Illustrative follow-up");ax.axhline(rate1*100,color=NAVY,ls="--",label="Baseline center = 5.0%");ax.axhline(ucl*100,color=ORANGE,ls=":",lw=2,label=f"Baseline UCL = {ucl*100:.2f}%");ax.axhline(0,color=ORANGE,ls=":",lw=1);ax.axvline(20.5,color=GRAY,ls="--");ax.set_ylim(-.3,13);ax.set_xlim(.5,40.5);ax.set_xlabel("Workday (100 orders inspected per day)");ax.set_ylabel("Defective orders (%)");ax.grid(axis="y",alpha=.2);ax.legend(ncol=2,loc="upper right",fontsize=9);fig.suptitle("p-chart | Inspection defect proportion",x=.1,ha="left",fontsize=17,fontweight="bold")
save(fig,"p-chart.png","Baseline limits held fixed for comparison. A synthetic improvement pattern is not proof of process stability.")
fig,ax=plt.subplots(figsize=(10,5.3));ax.set_xlim(0,12);ax.set_ylim(0,7);ax.axis("off");ax.annotate("",xy=(10.3,3.5),xytext=(.7,3.5),arrowprops=dict(arrowstyle="-|>",lw=2.5,color=TEAL));ax.text(10.5,3.5,"Missing final\nscan",va="center",fontsize=14,weight="bold")
branches=[(2.6,5.8,4.1,"People","Training not consistent"),(5.5,5.8,7,"Method","No mandatory scan gate"),(8.4,5.8,9.9,"Equipment","Read failures / downtime"),(2.6,1.2,4.1,"Measurement","No exception tracking"),(5.5,1.2,7,"Environment","Peak dispatch pressure"),(8.4,1.2,9.9,"Materials","Damaged / unreadable labels")]
for x,y,t,h,b in branches:
 ax.plot([x,t],[y,3.5],color=BLUE,lw=1.7);ax.text(x-.1,y+(.35 if y>3.5 else -.45),h,ha="center",weight="bold",fontsize=12);ax.text(x-.1,y+(.03 if y>3.5 else -.77),b,ha="center",fontsize=9,color=GRAY)
fig.suptitle("Fishbone / Ishikawa | Candidate causes",x=.08,ha="left",fontsize=17,fontweight="bold");fig.subplots_adjust(bottom=.15)
save(fig,"fishbone.png","All branches are hypotheses for review, not validated root causes.")
fig,ax=plt.subplots(figsize=(11,4.7));ax.axis("off");ax.set_xlim(0,12);ax.set_ylim(0,5.8)
stages=["Pick","Pack","Print label","Final scan","Stage"];bt=[45,75,30,20,40];at=[45,75,30,30,40];bw=[120,90,60,30];aw=[120,90,60,10]
for row,yy,ts,ws in [("Baseline",3.9,bt,bw),("Proposed",1.6,at,aw)]:
 ax.text(.1,yy+.85,row,weight="bold",fontsize=12)
 for i,(st,t) in enumerate(zip(stages,ts)):
  x=.15+i*2.35
  ax.add_patch(FancyBboxPatch((x,yy-.35),1.82,.92,boxstyle="round,pad=.08",facecolor="#E7F3F3",edgecolor=TEAL))
  ax.text(x+.91,yy+.1,st,ha="center",va="center",weight="bold");ax.text(x+.91,yy-.15,f"{t}s",ha="center",fontsize=10,color=GRAY)
  if i<4: ax.annotate("",xy=(x+2.29,yy+.12),xytext=(x+1.88,yy+.12),arrowprops=dict(arrowstyle="->",color=GRAY));ax.text(x+2.1,yy-.62,f"{ws[i]}s wait",ha="center",fontsize=8,color=GRAY)
 ax.text(11.8,yy-.95,f"Processing {sum(ts)}s | Wait {sum(ws)}s | Total {sum(ts)+sum(ws)}s",ha="right",fontsize=10,weight="bold")
fig.suptitle("Value stream map | Order dispatch workflow",x=.06,ha="left",fontsize=17,fontweight="bold");fig.subplots_adjust(bottom=.16)
save(fig,"value-stream.png","Illustrative timings; the added scan gate trades 10 seconds of processing for assumed queue reduction.")

# PDF casebook: explicit illustrative label on every page.
W,H=letter
c=canvas.Canvas(str(D/"Illustrative_Run_Casebook.pdf"),pagesize=letter)
c.setTitle("VeriResolve portfolio | Illustrative Lean Six Sigma casebook")
page=0
def head(title,sub):
 global page
 page+=1
 c.setFillColor(HexColor(NAVY));c.rect(0,H-116,W,116,fill=1,stroke=0)
 c.setFillColor(HexColor("#8EE2D9"));c.setFont("Helvetica-Bold",10);c.drawString(38,H-27,"ILLUSTRATIVE PORTFOLIO SIMULATION")
 c.setFillColor(white);c.setFont("Helvetica-Bold",21);c.drawString(38,H-57,title)
 c.setFont("Helvetica",10);c.drawString(38,H-76,sub)
 c.setFillColor(HexColor(GRAY));c.setFont("Helvetica",8);c.drawString(38,22,"Fictional data | Independently prepared example | Not generated by VeriResolve")
 c.drawRightString(W-38,22,f"{page:02}")
 return H-140
def label(t,y):c.setFillColor(HexColor(TEAL));c.setFont("Helvetica-Bold",13);c.drawString(38,y,t);return y-16
def para(t,y,size=10):
 p=Paragraph(t,ParagraphStyle("p",fontName="Helvetica",fontSize=size,leading=size+4,textColor=HexColor(NAVY)))
 _,h=p.wrap(W-76,700)
 p.drawOn(c,38,y-h);return y-h-10
def table(rows,widths,y,size=9):
 style=ParagraphStyle("tbl",fontName="Helvetica",fontSize=size,leading=size+3,textColor=HexColor(NAVY))
 hdr=ParagraphStyle("th",parent=style,fontName="Helvetica-Bold",textColor=white)
 data=[[Paragraph(str(v),hdr if i==0 else style) for v in row] for i,row in enumerate(rows)]
 t=Table(data,colWidths=widths,repeatRows=1)
 t.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,0),HexColor(NAVY)),("ROWBACKGROUNDS",(0,1),(-1,-1),[HexColor("#F0F6F6"),white]),("VALIGN",(0,0),(-1,-1),"TOP"),("LEFTPADDING",(0,0),(-1,-1),7),("RIGHTPADDING",(0,0),(-1,-1),7),("TOPPADDING",(0,0),(-1,-1),6),("BOTTOMPADDING",(0,0),(-1,-1),6)]))
 _,height=t.wrap(W-76,700);t.drawOn(c,38,y-height);return y-height-12
def img(file,y,maxh=330):
 r=ImageReader(str(D/file));w,h=r.getSize();ww=W-76; hh=ww*h/w
 if hh>maxh:hh=maxh;ww=hh*w/h
 c.drawImage(r,38+(W-76-ww)/2,y-hh,width=ww,height=hh,mask="auto");return y-hh-10
def end(y):
 assert y>40,(page,y)
 c.showPage()
y=head("01 | DMAIC project charter","Scenario VR-SIM-001 / Outbound scan verification")
y=label("Define: problem and target",y);y=para("A fictional warehouse records 100 defective orders across 2,000 inspected orders (5.0%). The objective is to reach 2.5% or less during a comparable 20-workday follow-up. Scope: outbound picking through staging release; no actual customer or partner is represented.",y)
y=table([["Field","Illustrative project definition"],["Sponsor / owner","Operations manager / continuous improvement lead (fictional roles)"],["CTQ","Proportion of inspected orders with exactly one classified defect"],["Baseline / target","5.0% / at most 2.5%; 50% relative reduction target"],["Business assumption","$85 rework cost per defective order; no actual cost evidence"],["Measure","100 orders per day, 20 days per phase; mutually exclusive defect codes"],["Deliverables","Pareto, p-chart, cause hypotheses, FMEA, VSM, SOP and control plan"]],[130,406],y)
y=label("SIPOC",y);y=table([["Supplier","Input","Process","Output","Customer"],["Picking team","Order, carton","Pick / pack","Packed order","Outbound team"],["Label system","Order ID, label","Print / scan","Match / exception","Dispatch team"],["Outbound team","Matched order","Stage / release","Verified staging record","Receiving customer"]],[102,93,111,115,115],y,8.7);y=para("Success criterion: a follow-up defect proportion at or below the target. An actual pilot must confirm representative sampling, measurement agreement and authorization before adopting the proposed control.",y);end(y)
y=head("02 | Measure and prioritize","Baseline check sheet and calculated Pareto")
y=table([["Defect category","Baseline","Follow-up"],*[[n,b,a] for n,b,a in zip(cats,before,after)],["Total",100,40]],[300,118,118],y);y=img("pareto.png",y,290);y=para("The leading categories account for 75 of 100 defects. A final-scan gate is therefore a candidate intervention; the category counts do not establish why defects occurred.",y);end(y)
y=head("03 | Analyze potential causes","Fishbone hypotheses and 5 Whys")
y=img("fishbone.png",y,260);y=table([["Why","Hypothesis / evidence required"],["1","Why was a carton released without a scan? A release step may allow bypass; review event logs."],["2","Why might bypass be possible? A gate may be optional; inspect workflow configuration."],["3","Why optional? Exception path may lack explicit approval; inspect exception handling."],["4","Why not required? Procedure may omit the confirmation; compare draft work instructions."],["5","Why not detected? Monitoring may not reconcile missing scans; compare order and scan records."]],[43,493],y,9);y=para("No hypothesis is established as a real cause; the evidence checks are proposed for a future authorized pilot.",y);end(y)
y=head("04 | Improve: map and assess risk","Value stream and FMEA")
y=img("value-stream.png",y,230);y=label("Illustrative failure-mode risk scores",y)
y=table([["Failure mode","S/O/D","RPN","Proposed control","Residual S/O/D","Residual RPN"],["Missing final scan","8/6/7",336,"Require match before release","8/3/2",48],["Wrong label","8/5/5",200,"Match order ID to label","8/3/2",48],["Duplicate label","7/4/5",140,"Flag repeated identifier","7/2/2",28],["Damaged label","5/3/4",60,"Reject unreadable code","5/2/2",20],["Wrong lane","6/3/5",90,"Confirm staging lane","6/2/3",36]],[101,52,44,145,88,106],y,8.5)
y=para("S = severity, O = occurrence and D = detection difficulty, each on an illustrative 1-10 ordinal scale; RPN = S x O x D. Residual ratings are proposed assumptions, not measured reductions. Prioritize risk using severity and context as well as RPN.",y);end(y)
y=head("05 | Control and effectiveness","Calculated follow-up plus control plan")
y=img("p-chart.png",y,280);y=table([["Control item","Target / method","Reaction / owner"],["Defect share","Daily sample of 100; target <=2.5% per comparable period","Review trend; investigate signals / quality lead"],["Final scan match","Required match before staging release (proposed)","Hold mismatches; supervisor review"],["Exception records","Record exception, time and disposition","Check unresolved exceptions / shift lead"],["Procedure training","Review draft and complete documented training","Review before authorized release / process owner"]],[127,210,199],y,9)
y=para(f"Baseline p-chart limits: center 5.00%, lower 0.00%, upper {ucl*100:.2f}%. The illustrative follow-up is 2.00%, a 60% relative reduction. Keep baseline limits fixed for comparison; the fictional pattern does not establish process capability or causal effectiveness.",y);end(y)
y=head("06 | Executive investigation report","Report VR-SIM-R01 / Fictional scenario only")
y=label("Results at a glance",y);y=table([["Metric","Baseline","Follow-up"],["Inspected orders","2,000","2,000"],["Defective orders","100","40"],["Defect proportion","5.00%","2.00%"],["Missing final scans","50","10"],["Relative reduction","-","60% (3 percentage points)"]],[270,133,133],y)
y=label("Findings, action and effectiveness",y);y=para("Finding SIM-F01: the fictional baseline exceeds the 2.5% target. Proposed corrective action SIM-CA01: require order-label verification before release, with an exception and review workflow. The fictional follow-up meets the target; this is a worked comparison, not independent evidence of a real corrective action.",y)
y=label("Illustrative financial impact",y);y=para("At an assumed $85 per defective order, baseline modeled rework cost is $8,500 and follow-up modeled rework cost is $3,400. The illustrative gross difference is $5,100 per 2,000 orders before implementation, monitoring or other costs. No amount is realized, verified or bankable.",y)
y=label("Decision and recommendations",y);y=para("For a real pilot: validate the measurement system, confirm causes in source records, obtain approval for the control, compare representative follow-up data, and independently review benefits and sustained results.",y);end(y)
y=head("07 | Sample SOP","SOP VR-SIM-SOP01 / Illustrative draft / Not approved")
y=table([["Document control","Status"],["Version","Draft 0.1 - fictional demonstration"],["Process owner","Outbound operations manager (fictional role)"],["Effective date / approver","Not assigned; requires authorized human approval"],["Linked example","VR-SIM-001 / SIM-F01 / SIM-CA01"]],[160,376],y)
y=label("Purpose and scope",y);y=para("Illustrate a proposed final order-label verification workflow for a fictional warehouse. No procedure may be used for operations until reviewed, validated and approved by the actual process owner.",y)
y=label("Proposed steps",y);y=para("1. Identify the order and carton against the authorized order record.<br/>2. Read the carton identifier and compare it with the expected order identifier.<br/>3. If the identifiers match, record the match and staging disposition.<br/>4. If a mismatch, unreadable label or duplicate is detected, hold the order in the designated exception process and notify the supervisor.<br/>5. Resolve and record the exception before release. No undocumented bypass is allowed in this proposed workflow.",y)
y=label("Records and approval",y);y=para("Record order identifier, verification result, exception disposition and reviewer. Actual equipment, system configuration, safety/PPE requirements, site-specific exception handling, authorization and retention requirements must be supplied by qualified personnel. Train personnel on the approved version and retain acknowledgements.",y)
y=label("Control and revision",y);y=para("Review inspection defect proportion against the project target; escalate adverse signals for investigation. Revision 0.1: illustrative draft created for portfolio demonstration only; not approved or effective.",y);end(y)
c.save()
reader=PdfReader(str(D/"Illustrative_Run_Casebook.pdf"));assert len(reader.pages)==7
for name,i in [("Illustrative_Executive_Report.pdf",5),("Illustrative_SOP_Draft.pdf",6),("Illustrative_DMAIC_Charter.pdf",0)]:
 writer=PdfWriter();writer.add_page(reader.pages[i]);writer.add_metadata({"/Title":name});writer.write(str(D/name))
print("PDFs and plots created")
