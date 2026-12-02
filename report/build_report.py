"""Build the updated two-column scientific paper from checked saved results."""
from pathlib import Path
import hashlib,json
from docx import Document
from docx.shared import Inches,Pt,RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.section import WD_SECTION_START
from docx.enum.table import WD_TABLE_ALIGNMENT,WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.opc.constants import RELATIONSHIP_TYPE as RT
REPO=Path(__file__).resolve().parents[1];OUT=REPO/'report';content=json.loads((OUT/'content.json').read_text())
for rel,expected in content['expected_inputs'].items():
 if hashlib.sha256((REPO/rel).read_bytes()).hexdigest()!=expected:raise ValueError('Results changed; review manuscript before rebuilding: '+rel)
old=json.loads((REPO/'rag_evaluation/accuracy_completeness_summary.json').read_text());local=json.loads((REPO/'completion_experiment/summary.json').read_text());data=json.loads((REPO/'experiments/data_validation.json').read_text());code=json.loads((REPO/'completion_experiment/replication/audit.json').read_text())['datasets'];rouge=json.loads((REPO/'completion_experiment/rouge.json').read_text())['summary'];search=json.loads((REPO/'completion_experiment/search.json').read_text())['summary']
labels={'inventors_college':'Inventors: college','inventors_childhood_cz':'Inventors: childhood CZ','atlas_county_covariates':'Atlas: county covariates','atlas_county_outcomes':'Atlas: county outcomes','life_national_mortality':'National mortality','life_county_expectancy':'County life expectancy','race_national_statistics':'Race: national statistics','race_cz_income':'Race: CZ income','college_access_mobility':'College access/mobility','college_characteristics':'College characteristics'}
label_order=['supported','partial','omitted','incorrect','ambiguous'];conditions=['csv','paper','codebook','codebook_nosem'];short={'csv':'CSV','paper':'Paper','codebook':'Paper + codebook','codebook_nosem':'Codebook, no guesses'}
def code_label(d):
 s=code[d]['status']
 return 'D' if s in ['related_downstream_analysis_only','selected_table_consumed_not_constructed'] else 'A' if s=='not_acquired' else 'C'
sub=local['paired_comparisons']['codebook_nosem -> codebook_code']['counts']
tables={
'datasets':(['Dataset','Rows','Cols','Code'],[[labels[d['dataset_id']],f"{d['rows']:,}",str(d['columns']),code_label(d['dataset_id'])] for d in data],[1.94,.63,.39,.40],'Table 1. Ten-table collection. C: construction/assembly; D: downstream only; A: code not acquired.'),
'original':(['Target outcome','CSV','Paper'],[[k.capitalize()]+[str(old['counts'][c].get(k,0)) for c in ['csv','paper']] for k in label_order]+[['Total','120','120']],[1.76,.80,.80],'Table 2. Original AutoDDG experiment: 120 target opportunities per condition across three repeats.'),
'local':(['Local condition','S','P','O','I','A'],[[short[c]]+[str(local['counts'][c].get(k,0)) for k in label_order] for c in conditions],[1.46,.38,.38,.38,.38,.38],'Table 3. Local experiment: 40 targets per condition. S: supported; P: partial; O: omitted; I: incorrect; A: ambiguous.'),
'code':(['Six-table condition','S','P','O','I','A'],[[name]+[str(sub[c].get(k,0)) for k in label_order] for c,name in [('codebook_nosem','Codebook, no guesses'),('codebook_code','Same + static code')]],[1.46,.38,.38,.38,.38,.38],'Table 4. Static-code ablation on the same six tables: 24 target opportunities per condition.'),
'secondary':(['Local condition','H@1','R1 F1','RL F1'],[[short[c],f"{next(x for x in search if x['mode']=='description_only' and x['condition']==c)['hit_at_1']:.3f}",f"{rouge[c]['rouge1_f1']:.3f}",f"{rouge[c]['rougeL_f1']:.3f}"] for c in conditions],[1.46,.60,.65,.65],'Table 5. Local discovery and reference similarity.')}
doc=Document();first=doc.sections[0];first.page_width=Inches(8.5);first.page_height=Inches(11);first.left_margin=first.right_margin=Inches(.75);first.top_margin=first.bottom_margin=Inches(.65);first.footer_distance=Inches(.30)
for st in doc.styles:
 if st.type in [1,2]:
  st.font.name='Times New Roman';st.font.color.rgb=RGBColor(0,0,0);fonts=st.element.get_or_add_rPr().find(qn('w:rFonts'))
  if fonts is not None:
   for k in list(fonts.attrib):
    if 'Theme' in k or 'theme' in k:fonts.attrib.pop(k,None)
   for k in ['ascii','hAnsi','cs','eastAsia']:fonts.set(qn('w:'+k),'Times New Roman')
normal=doc.styles['Normal'];normal.font.size=Pt(10.5);normal.paragraph_format.line_spacing=1;normal.paragraph_format.space_after=Pt(4);normal.paragraph_format.alignment=WD_ALIGN_PARAGRAPH.JUSTIFY;normal.paragraph_format.widow_control=True
for name,size in [('Title',17),('Heading 1',11),('Heading 2',10.5)]:
 st=doc.styles[name];st.font.size=Pt(size);st.font.bold=True;st.paragraph_format.space_before=Pt(8 if name!='Title' else 0);st.paragraph_format.space_after=Pt(4);st.paragraph_format.keep_with_next=True;st.paragraph_format.alignment=WD_ALIGN_PARAGRAPH.CENTER if name=='Title' else WD_ALIGN_PARAGRAPH.LEFT
for border in list(doc.styles.element.iter(qn('w:pBdr'))):border.getparent().remove(border)
doc.core_properties.author='';doc.core_properties.last_modified_by='';doc.core_properties.title=content['title'];doc.core_properties.subject='Scientific report on source-grounded dataset descriptions'
t=doc.add_paragraph(content['title'].replace('Papers, Codebooks,','Papers,\nCodebooks,'),style='Title');t.paragraph_format.space_after=Pt(5)
p=doc.add_paragraph(content['team']);p.alignment=WD_ALIGN_PARAGRAPH.CENTER;p.paragraph_format.space_after=Pt(5)
body=doc.add_section(WD_SECTION_START.CONTINUOUS);cols=body._sectPr.find(qn('w:cols'));cols.set(qn('w:num'),'2');cols.set(qn('w:space'),'403');cols.set(qn('w:equalWidth'),'1')
md=['# '+content['title'],'',content['team'],'']
def paragraph(text,prefix=None,small=False):
 p=doc.add_paragraph();p.paragraph_format.widow_control=True
 if prefix:p.add_run(prefix+' ').bold=True
 p.add_run(text)
 if small:
  for r in p.runs:r.font.size=Pt(9.5)
 return p
def caption(text,before=True):
 p=doc.add_paragraph(text);p.alignment=WD_ALIGN_PARAGRAPH.CENTER;p.paragraph_format.keep_with_next=before;p.paragraph_format.space_before=Pt(5);p.paragraph_format.space_after=Pt(3)
 for r in p.runs:r.font.size=Pt(9);r.italic=True
 return p
def table(name):
 headers,rows,widths,cap=tables[name];caption(cap);t=doc.add_table(rows=1,cols=len(headers));t.autofit=False;t.alignment=WD_TABLE_ALIGNMENT.CENTER
 w=t._tbl.tblPr.find(qn('w:tblW'));w.set(qn('w:type'),'dxa');w.set(qn('w:w'),str(round(sum(widths)*1440)))
 for i,width in enumerate(widths):t.columns[i].width=Inches(width)
 for row_index,(row,values) in enumerate(zip([t.rows[0]]+[t.add_row() for _ in rows],[headers]+rows)):
  row._tr.get_or_add_trPr().append(OxmlElement('w:cantSplit'))
  for i,(cell,text) in enumerate(zip(row.cells,values)):
   cell.width=Inches(widths[i]);cell.vertical_alignment=WD_CELL_VERTICAL_ALIGNMENT.CENTER;props=cell._tc.get_or_add_tcPr();m=OxmlElement('w:tcMar')
   for side,val in [('top',45),('bottom',45),('left',55),('right',55)]:
    x=OxmlElement('w:'+side);x.set(qn('w:w'),str(val));x.set(qn('w:type'),'dxa');m.append(x)
   props.append(m);p=cell.paragraphs[0];p.paragraph_format.keep_with_next=row_index<len(rows);p.paragraph_format.space_after=Pt(0);p.paragraph_format.line_spacing=1;p.alignment=WD_ALIGN_PARAGRAPH.LEFT if i==0 else WD_ALIGN_PARAGRAPH.CENTER;r=p.add_run(text);r.font.size=Pt(9)
 for cell in t.rows[0].cells:
  shade=OxmlElement('w:shd');shade.set(qn('w:fill'),'EEEEEE');cell._tc.get_or_add_tcPr().append(shade)
  for r in cell.paragraphs[0].runs:r.bold=True
 t.rows[0]._tr.get_or_add_trPr().append(OxmlElement('w:tblHeader'))
 borders=OxmlElement('w:tblBorders')
 for edge in ['top','bottom','insideH']:
  x=OxmlElement('w:'+edge);x.set(qn('w:val'),'single');x.set(qn('w:sz'),'4');x.set(qn('w:color'),'000000');borders.append(x)
 t._tbl.tblPr.append(borders);p=doc.add_paragraph();p.paragraph_format.space_after=Pt(1);p.paragraph_format.line_spacing=Pt(2)
 md.extend(['*'+cap+'*','', '| '+' | '.join(headers)+' |','| '+' | '.join(['---']*len(headers))+' |']);md.extend('| '+' | '.join(row)+' |' for row in rows);md.append('')
paragraph(content['abstract'],prefix='Abstract:',small=True);md.extend(['## Abstract','',content['abstract'],'']);paragraph(content['keywords'],prefix='Keywords:',small=True);md.extend(['**Keywords:** '+content['keywords'],''])
for section in content['sections']:
 doc.add_paragraph(section['heading'],style='Heading 1');md.extend(['## '+section['heading'],''])
 for b in section['blocks']:
  if 'p' in b:paragraph(b['p']);md.extend([b['p'],''])
  elif 'subheading' in b:doc.add_paragraph(b['subheading'],style='Heading 2');md.extend(['### '+b['subheading'],''])
  elif 'table' in b:table(b['table'])
  elif 'figure' in b:
   p=doc.add_paragraph();p.paragraph_format.keep_with_next=True;p.alignment=WD_ALIGN_PARAGRAPH.CENTER;p.add_run().add_picture(str(OUT/'figures/local_targets.png'),width=Inches(3.30));cap='Figure 1. Local source-target results on ten known tables. The codebook conditions include paper context; “No semantics” removes the saved semantic guesses. Remaining label categories appear in Table 3.';caption(cap,before=False);md.extend(['![Local target results](figures/local_targets.png)','',cap,''])
doc.add_paragraph('References',style='Heading 1');md.extend(['## References',''])
for b in content['references']:
 p=doc.add_paragraph();p.paragraph_format.keep_together=True;p.paragraph_format.space_after=Pt(3);p.paragraph_format.left_indent=Inches(.16);p.paragraph_format.first_line_indent=Inches(-.16);p.alignment=WD_ALIGN_PARAGRAPH.LEFT;p.add_run(f"[{b['ref']}] ").font.size=Pt(9)
 rel=p.part.relate_to(b['url'],RT.HYPERLINK,is_external=True);h=OxmlElement('w:hyperlink');h.set(qn('r:id'),rel);run=OxmlElement('w:r');pr=OxmlElement('w:rPr')
 for tag,val in [('color','000000'),('sz','18'),('u','none')]:x=OxmlElement('w:'+tag);x.set(qn('w:val'),val);pr.append(x)
 fonts=OxmlElement('w:rFonts');fonts.set(qn('w:ascii'),'Times New Roman');fonts.set(qn('w:hAnsi'),'Times New Roman');pr.append(fonts);run.append(pr);tx=OxmlElement('w:t');tx.text=b['text'];run.append(tx);h.append(run);p._p.append(h);md.extend([f"[{b['ref']}] [{b['text']}]({b['url']})",''])
end=doc.add_section(WD_SECTION_START.CONTINUOUS);end._sectPr.find(qn('w:cols')).set(qn('w:num'),'1')
footer=first.footer.paragraphs[0];footer.alignment=WD_ALIGN_PARAGRAPH.CENTER;field=OxmlElement('w:fldSimple');field.set(qn('w:instr'),'PAGE');rr=OxmlElement('w:r');pr=OxmlElement('w:rPr');sz=OxmlElement('w:sz');sz.set(qn('w:val'),'18');pr.append(sz);rr.append(pr);tx=OxmlElement('w:t');tx.text='1';rr.append(tx);field.append(rr);footer._p.append(field)
# Enforce black text, including native hyperlink/theme defaults.
for root in [doc.styles.element,doc.element,first.footer._element]:
 for color in root.iter(qn('w:color')):color.attrib.clear();color.set(qn('w:val'),'000000')
p=OUT/'Dataset_Description_Project_Report.docx';doc.save(p);(OUT/'PROJECT_REPORT.md').write_text('\n'.join(md)+'\n');print(p)
