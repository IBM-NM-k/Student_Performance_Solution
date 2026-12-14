"""report.py - builds the one-page PDF report from summary.json."""
import json
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image, Table, TableStyle

S = json.load(open("summary.json"))
I, L = S["insights"], S["cleaning_log"]
dep, sub, net = I["dept_means"], I["subject_means"], I["internet_means"]
best, worst_dep = list(dep)[0], list(dep)[-1]
weak, strong = list(sub)[0], list(sub)[-1]

ss = getSampleStyleSheet()
h1 = ParagraphStyle("h1", parent=ss["Title"], fontSize=17, spaceAfter=2)
sub_s = ParagraphStyle("sub", parent=ss["Normal"], fontSize=9, textColor=colors.grey, alignment=1)
h2 = ParagraphStyle("h2", parent=ss["Heading2"], fontSize=11, spaceBefore=6, spaceAfter=2)
body = ParagraphStyle("b", parent=ss["Normal"], fontSize=9, leading=12)

doc = SimpleDocTemplate("Student_Performance_Report.pdf", pagesize=A4,
                        leftMargin=1.6*cm, rightMargin=1.6*cm, topMargin=1.3*cm, bottomMargin=1.2*cm)
el = [Paragraph("Student Performance Analyzer - Report", h1),
      Paragraph("500 students after cleaning | 5 departments | 5 subjects | exams 3-14 Nov 2025", sub_s),
      Paragraph("Data cleaning summary", h2),
      Paragraph(f"Removed {L['duplicates_removed']} duplicate rows (510 to {L['rows_after']}); fixed Gender text "
                f"(male/FEMALE to Male/Female); filled missing values with the median (marks, attendance, study hours) "
                f"or 'Unknown' (Gender, Parental Education); replaced {L['study_hours_outliers']} impossible study-hour "
                f"values (above {L['study_hours_bounds'][1]} h or negative) using the IQR rule; capped {L['statistics_outliers']} extreme "
                f"Statistics marks to {L['statistics_bounds'][0]:.0f}-{L['statistics_bounds'][1]:.0f}; converted Exam_Date to datetime.", body),
      Paragraph("Five insights", h2)]

ins = [
 f"<b>1. Study time and attendance both drive marks.</b> Study hours vs Average has a strong positive correlation "
 f"(r = {I['study_corr']}); attendance vs Average is moderate (r = {I['attendance_corr']}). Students below 70% attendance "
 f"average {I['low_att_avg']}, while those at 85% or above average {I['high_att_avg']}.",
 f"<b>2. Best department: {best}.</b> Mechanical ({dep[best]}) and ECE ({dep['ECE']}) lead, while "
 f"{worst_dep} is lowest ({dep[worst_dep]}). The gap is only about {dep[best]-dep[worst_dep]:.1f} marks, so department is a minor factor.",
 f"<b>3. Weakest subject: {weak}.</b> Average {sub[weak]}, followed by {list(sub)[1]} ({sub[list(sub)[1]]}). "
 f"The strongest is {strong} ({sub[strong]}). Extra support in Statistics and Math would help most.",
 f"<b>4. Internet access helps.</b> Students with internet average {net['Yes']} vs {net['No']} without "
 f"(a gap of {net['Yes']-net['No']:.1f} marks), so access to online resources matters.",
 f"<b>5. {I['at_risk_count']} students ({I['at_risk_pct']}%) are at risk</b> (average below 40 or attendance below 65%). "
 f"Only {I['low_avg']} fail on average, but {I['low_att']} have low attendance, so attendance is the main early-warning signal. "
 f"Overall {I['pass_pct']}% pass every subject (40+ in all five).",
]
for t in ins:
    el.append(Paragraph(t, body)); el.append(Spacer(1, 3))
el += [Paragraph("Dashboard", h2), Image("dashboard.png", width=17.6*cm, height=17.6*cm*1300/2340)]
el += [Spacer(1, 4), Paragraph(
    f"<b>Recommendation:</b> run attendance alerts below 65%, encourage at least 15 study hours a week, "
    f"and add extra Statistics and Math sessions. Caveat: the data shows association, not proof of cause.", body)]
doc.build(el)
