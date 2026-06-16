import pandas as pd
import scipy.stats as stats
from docx import Document
from docx.shared import Pt

xls = pd.ExcelFile('file2.xlsx')
df = pd.read_excel(xls, sheet_name=0)
indep = ['2. Gender:', '3. What is your professional status?']
dep = [
    'Q1. Have you heard of e-cigarettes or vaping?',
    'Q2. Are you aware that vaping is used as an alternative to traditional smoking?',
    'Q3. Do you know that e-cigarettes contain nicotine and/or harmful chemicals?',
    'Q4. Are you aware of any studies linking vaping to oral health effects?',
    'Q5. Have you ever received formal education or training on vaping and its effects on oral health?',
    'Please indicate how much you agree or disagree with the following statements about the clinical and harmful effects of vaping on oral health. [Vaping is less harmful than traditional smoking.]',
    'Please indicate your level of agreement with the following statements about the responsibilities of dental professionals and the regulation of vaping. [Dental professionals should routinely ask patients about vaping.]',
    'Please indicate how frequently you perform or observe the following practices related to vaping in your clinical setting. [How often do you ask your patients about e-cigarette use during history taking?]'
]

rows = []
for x in indep:
    for y in dep:
        sub = df[[x, y]].dropna()
        ct = pd.crosstab(sub[x], sub[y])
        chi2, p, dof, exp = stats.chi2_contingency(ct, correction=False)
        rows.append({'Independent': x, 'Dependent': y, 'N': int(ct.sum().sum()), 'Chi2': round(chi2, 3), 'df': int(dof), 'p': round(p, 4)})

doc = Document()
doc.add_heading('Chi-Square Test Results', level=1)
doc.add_paragraph('This report confirms chi-square test results for the survey data in file2.xlsx, using Result-Enamelist(1) as a formatting reference.')

for x in indep:
    doc.add_heading(f'Independent variable: {x}', level=2)
    table = doc.add_table(rows=1, cols=6)
    hdr_cells = table.rows[0].cells
    hdr_cells[0].text = 'Dependent variable'
    hdr_cells[1].text = 'N'
    hdr_cells[2].text = 'Chi2'
    hdr_cells[3].text = 'df'
    hdr_cells[4].text = 'p'
    hdr_cells[5].text = 'Significant'
    for r in rows:
        if r['Independent'] != x:
            continue
        row_cells = table.add_row().cells
        row_cells[0].text = r['Dependent']
        row_cells[1].text = str(r['N'])
        row_cells[2].text = f"{r['Chi2']:.3f}"
        row_cells[3].text = str(r['df'])
        row_cells[4].text = f"{r['p']:.4f}"
        row_cells[5].text = 'Yes' if r['p'] < 0.05 else 'No'
    for row in table.rows:
        for cell in row.cells:
            for paragraph in cell.paragraphs:
                for run in paragraph.runs:
                    run.font.name = 'Calibri'
                    run.font.size = Pt(10)
    doc.add_paragraph('')

summary = doc.add_paragraph('Summary of significant associations:')
for r in rows:
    if r['p'] < 0.05:
        summary.add_run(f"\n- {r['Independent']} vs {r['Dependent']}: Chi2={r['Chi2']}, df={r['df']}, p={r['p']}")

report_name = 'Result-Enamelist-chi-square.docx'
doc.save(report_name)
print(report_name)
