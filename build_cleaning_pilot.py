ÃƒÂ¯Ã‚Â»Ã‚Â¿from pathlib import Path
import json
import hashlib
import subprocess
import sys
import textwrap
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

ROOT = Path(__file__).parent
DATA = ROOT / 'data' / 'cleaning'
DATA.mkdir(parents=True, exist_ok=True)
for name, content in {
    'train-orders.csv': 'order_id,service,items\nA001, standard ,2\nA002,EXPRESS,4\nA002,EXPRESS,4\nA003,STD,\nA004,standard,40\nA005,express,four\nA006,express,4\n',
    'evaluation-orders.csv': 'order_id,service,items\nB001,STANDARD,100\nB002,Drone,\nB003,EXPRESS,-1\n',
    'stock-train.csv': 'stock_id,warehouse,quantity\nS1,north,3\nS2,south,5\nS2,south,5\nS3,north,9\nS4,south,\nS5,north,many\n',
    'stock-later.csv': 'stock_id,warehouse,quantity\nT1,west,99\nT2,north,\n',
    'import-records.csv': 'id,source,date,amount,region\n00123,eu-v1,02/03/2026,"1,25",NA\n00124,eu-v1,05/03/2026,,SE\n00125,unknown,02/03/2026,"1,25",SE\n00126,eu-v1,31/02/2026,"2,00",SE\n'
}.items():
    (DATA / name).write_text(content, encoding='utf-8')

# Each record contains distinct hand-worked inputs, code, output, and transfer.
units = [
('40.1','Read the raw order files','Count the records before changing them. A row is one order report. The first line names the columns. Seven training rows and three later rows give ten reports. The repeated A002 still counts as a raw report.',"import csv\nwith open('data/cleaning/train-orders.csv', newline='') as stream:\n    rows = list(csv.DictReader(stream))\nprint(len(rows))",'7',[7,3],['Training reports','Later reports'],'A separate file has one header and six data lines. How many records does it contain? Explain why the header does not count.','6 records. The header names fields.','A file has one header and four data lines.','4 records.'),
('40.1.1','See what each row represents','Follow A003. Its service says STD and its final field is blank. Blank means no count was recorded. Counting zero items would be a different observation. Keep raw copies so each decision can be checked.',"import csv\nwith open('data/cleaning/train-orders.csv', newline='') as stream:\n    rows = list(csv.DictReader(stream))\nrow = rows[3]\nprint(row['order_id'], repr(row['items']))","A003 ''",[0,1],['A003 recorded count absent','A003 missing flag'],'An order X1 has an empty final field. Write what is known and what is missing. Should it become zero immediately?','X1 exists, its count is missing. Keep it missing until the approved replacement step.','X2 has a recorded count of 0. Is it missing?','No. Zero is a permitted recorded count.'),
('40.2','Clean the training file','Account for every report. Keep five usable orders, record one exact duplicate and quarantine one invalid count. Quarantine means putting a row aside for investigation. Five plus one plus one equals seven.',"print(5 + 1 + 1)",'7',[5,1,1],['Clean orders','Exact duplicate','Invalid count'],'A batch has 8 reports, 1 exact duplicate and 2 invalid reports. Calculate the accepted count and explain where the other reports went.','5 accepted. 1 duplicate and 2 quarantined account for all 8.','A batch has 9 reports, 2 duplicates and 1 invalid.','6 accepted, 2 duplicates, 1 quarantined.'),
('40.2.1','Agree on rules for text counts and duplicates','Strip surrounding spaces and lowercase service names. STD means standard in this fixture. A002 repeats exactly and keeps its first copy. A006 has a separate ID and stays. Conflicting records with one ID require investigation. Valid counts above 20 receive a flag and stay. four and negative counts need review.',"service = ' STD '.strip().lower()\naliases = {'std': 'standard'}\nprint(aliases.get(service, service))",'standard',[4,40],['A002 items retained','A004 items retained and flagged'],'Two reports for Q1 have counts 3 and 8. Decide whether you may silently keep the first. Explain the required review record.','Quarantine both conflicting Q1 reports and preserve raw values. An exact duplicate requires identical fields.','Q2 and Q3 both have count 8. May one be removed as a duplicate?','Keep both separate IDs.'),
('40.2.2','Learn a replacement for a blank count','Recorded accepted training counts are 2, 4, 40, 4. Sorting gives 2, 4, 4, 40. The two middle counts are 4 and 4. Add them to get 8 then divide by two to get 4. This middle value is the median. Fill A003 with 4 and retain a filled flag. Later records cannot change this training choice.',"from statistics import median\ncounts = [2, 4, 40, 4]\nprint(sorted(counts))\nprint(median(counts))",'[2, 4, 4, 40]\n4.0',[2,4,4,40],['First','Middle left','Middle right','Last'],'Training recorded counts are 2, 6, 8. A later count is 100. Find the training replacement and fill a later blank. Explain which rows you used.','Replacement 6. The later blank becomes 6. Only the three training counts contribute.','Training counts are 3, 7, 9. Later count is 200. Fill a later blank.','Replacement 7, unaffected by 200.'),
('40.3','Use the same rules on later orders','B001 records 100 items. Keep it and flag its size for source review. B002 has a blank count and service Drone. Fill its count with 4, encode its service as unknown, and preserve Drone in the audit. B003 has negative one and goes to quarantine. Two accepted plus one quarantined equals three.',"replacement = 4\nlater = [100, None]\nfilled = [replacement if count is None else count for count in later]\nprint(filled)",'[100, 4]',[100,4],['B001 items high flag','B002 filled items'],'A later batch has count 80 and one blank. Training replacement is 6. Show both cleaned counts and name the high-count flag.','80 and 6. 80 stays with a high flag because it exceeds 20.','Training replacement 7, later counts 90 and blank.','90 and 7, with 90 flagged.'),
('40.3.1','Apply the saved contract without fitting again','A contract is a stored agreement about how input becomes output. Save replacement 4 with aliases and the flag limit. Applying it reads those settings. Learning it again on later records would change the experiment. Keep service missing distinct from unfamiliar.',"contract = {'replacement': 4, 'review_above': 20}\nprint(contract['replacement'])\nprint(100 > contract['review_above'])",'4\nTrue',[4,100],['Stored replacement','Later B001 count'],'Stored replacement is 5. A new service Moon arrives with blank count. State output count, service category and audit content.','Count 5, category unknown, raw spelling Moon preserved in service_unknown audit.','Blank service and blank count arrive with stored replacement 6.','Count 6, service missing, raw blanks retained in audit.'),
('40.3.2','Run and check one complete cleaning job','Run fit on the training file first and apply on the later file second using the commands below. A003 becomes standard with count 4 and filled True. Repeated A002 appears once in clean output and once in duplicate audit. B002 becomes unknown with count 4 and its raw Drone spelling in audit. Review output includes warnings for accepted rows, so audit length alone is not quarantine count.',"from cleaning import read_rows, fit, apply\nrows = read_rows('data/cleaning/train-orders.csv')\ncontract = fit(rows)\nclean, audit = apply(rows, contract)\nprint(len(clean), [r['reason'] for r in audit])","5 ['duplicate', 'invalid_count']",[7,5,1,1],['Raw','Accepted','Duplicate','Quarantined'],'Run the documented commands. Then run apply on a nonexistent file. Read the error, restore the correct path and rerun. Identify the expected summary for the later file.','Expected later summary raw=3 clean=2 duplicate=0 quarantined=1 replacement=4. Missing path yields Cleaning stopped with a file error. Correcting path recovers.','Change header items to quantity in a copied input. Diagnose then restore the required header.','Required header is order_id,service,items. Restore it and rerun.'),
('40.3.3','Check what an importer changes','An ID is text even when it contains digits. Preserve 00123 and NA literally. eu-v1 means day first and decimal comma. 02/03/2026 becomes 2026-03-02. 1,25 becomes 1.25. An empty amount stays missing. Unknown format and impossible 31 February go to review. A comma inside quotes belongs to one field.',"import csv\nwith open('data/cleaning/import-records.csv', newline='') as stream:\n    rows = list(csv.DictReader(stream))\nprint(rows[0]['id'], rows[0]['amount'], rows[0]['region'])",'00123 1,25 NA',[4,2,2],['Raw imports','Accepted','Review'],'A declared us-v1 source uses month-first dates and decimal points. Convert ID 0007, date 03/04/2026, amount 2.50 and region NA. Explain how the declared format determines the date.','ID 0007 preserved, date 2026-03-04, amount 2.50, region NA. us-v1 makes 03 the month.','us-v1 record 0008 has 12/31/2026 and amount blank.','Preserve 0008, convert date 2026-12-31, keep amount missing.'),
('40.4','Try one without copying the walkthrough','Transfer means using an idea in a changed situation. Read stock-train.csv and stock-later.csv. A stock row has stock_id, warehouse and quantity. The stock files supply new quantities. Determine their replacement yourself. Try the task before opening its answer. The walkthrough code handles order headers, so design a deliberate stock adapter or write a new stock cleaner.',"counts = [2, 4, 8]\nprint(sorted(counts)[1])",'4',[2,4,8],['Practice count 1','Practice count 2','Practice count 3'],'Clean both supplied stock files. Account for all reports. Preserve the separate similar records, new warehouse and valid later quantity 99. Prove the later file cannot change the stored replacement.','Training has 6 reports, 4 accepted, 1 duplicate S2, 1 invalid S5. Replacement 5 fills S4. Later T1 west 99 stays with a high flag and warehouse unknown audit. T2 becomes 5. Training replacement stays 5.','Use training quantities 2, 7, 11, one blank, one exact duplicate and one invalid text. Later contains a new warehouse and quantity 88.','Replacement 7. Four accepted training records, one duplicate, one invalid. Later 88 retained with flag. Later blank becomes 7.'),
('40.4.1','Clean new stock records','One stock item can share a quantity with another and still be a separate record. Keep the identity when deciding duplicates. Write your own outputs including quantity_filled, high flag and original warehouse spelling. For a separate worked example, an approved count of 35 is above a review limit of 20. A flag asks for investigation. The original observation stays available.',"replacement = 4\nlater = {'stock_id': 'DEMO', 'warehouse': 'south', 'quantity': 35}\nprint(later['quantity'] > 20, replacement)",'True 4',[4,35],['Practice replacement','Practice later quantity'],'Submit a table with all accepted stock IDs, quantities and flags, a review table with reasons, and the saved replacement. Explain why T1 remains.','Accepted S1=3, S2=5, S3=9, S4=5 filled. Duplicate S2 and invalid S5=many in audit. T1=99 high, west unknown. T2=5 filled. 99 is a permitted quantity and needs source review.','Retry on these raw rows (stock_id, warehouse, quantity): (R1,north,2), (R2,north,7), (R3,north,11), (R4,north,blank), (R2,north,7), (R5,north,bad). Later rows are (U1,west,88), (U2,north,blank). The known warehouses are north and south.','R1=2 R2=7 R3=11 R4=7 filled, duplicate R2, invalid R5. U1=88 high with warehouse unknown and raw west preserved in the service_unknown audit. U2=7 filled with warehouse north. Replacement stays 7.')
]

chapter = ROOT / '40-clean-your-first-dataset'
chapter.mkdir(exist_ok=True)
chapter.joinpath('README.md').write_text('<!-- node-id: 40; role: chapter -->\n# Clean your first dataset\n\n[Home](../README.md)\n\nPrerequisites are the first Python run, reading a row and keeping later evaluation records separate. Allow two hours. You will account for every report, save a training replacement, and reuse it on stock data.\n\n' + '\n'.join(f'- [{title}]({int(nid.split(".")[1]):02d}-{title.lower().replace(" ", "-")}/README.md)' for nid,title,*rest in units if len(nid.split('.'))==2) + '\n\nComplete the stock quiz and explain where every row went before proceeding.\n',encoding='utf-8')
nodes=[]
paths={}
for unit in units:
    nid,title,*_ = unit
    parts=nid.split('.')
    if len(parts)==2:
        paths[nid]=chapter / (f'{int(parts[1]):02d}-' + title.lower().replace(' ','-')) / 'README.md'
    else:
        paths[nid]=paths['.'.join(parts[:2])].parent / (f'{int(parts[2]):02d}-'+title.lower().replace(' ','-')+'.md')
for index, unit in enumerate(units):
    nid,title,explanation,code,expected,values,labels,quiz,answer,retry,retry_answer=unit
    if nid in ['40.4', '40.4.1']:
        quiz += ' Read [stock training rows](../../data/cleaning/stock-train.csv) and [later rows](../../data/cleaning/stock-later.csv). Use whole nonnegative counts, north and south as known warehouses, and a high flag above 20. Store the training median before opening later rows. Keep original spellings in an audit. Blank quantities use the saved median.'
    path=paths[nid]
    path.parent.mkdir(parents=True,exist_ok=True)
    code_dir=ROOT/'examples'/'cleaning'
    code_dir.mkdir(parents=True,exist_ok=True)
    example=code_dir/f'{nid}.py'
    prefix = 'from pathlib import Path\nimport sys\nsys.path.insert(0,str(Path(__file__).resolve().parents[2]))\n' if 'from cleaning import' in code else ''
    example.write_text(prefix+code+'\n',encoding='utf-8')
    run=subprocess.run([sys.executable,str(example)],cwd=ROOT,text=True,capture_output=True,env={**__import__('os').environ,'PYTHONPATH':str(ROOT)})
    assert run.returncode==0,(nid,run.stderr)
    assert run.stdout.strip()==expected,(nid,run.stdout,expected)
    figure=path.parent/'figures'/f'{nid}.png'
    figure.parent.mkdir(exist_ok=True)
    fig,ax=plt.subplots(figsize=(7,3.8))
    ax.barh(labels,values,color='#245b78',edgecolor='black',hatch='//')
    for i,value in enumerate(values): ax.text(value,i,f' {value}',va='center')
    ax.set_xlabel('Item count' if max(values)>20 else 'Count (see row labels)')
    ax.set_title(title)
    ax.set_xlim(0,max(values)*1.3)
    fig.tight_layout()
    fig.savefig(figure,dpi=130)
    plt.close(fig)
    import os
    rel=lambda target: Path(os.path.relpath(target,path.parent)).as_posix()
    solution=path.parent/'solutions'/f'{nid}.md'
    solution.parent.mkdir(exist_ok=True)
    solution.write_text(f'# Worked answer for {nid}\n\n{answer}\n\nIf your answer differs, trace the raw identity and count before applying the rule.\n\n## Retry answer\n\n{retry_answer}\n',encoding='utf-8')
    retry_path=path.parent/'practice'/f'{nid}.md'
    retry_path.parent.mkdir(exist_ok=True)
    retry_path.write_text(f'# Retry for {nid}\n\n{retry}\n\nExplain the result, then check the [retry answer](../solutions/{nid}.md#retry-answer).\n',encoding='utf-8')
    role='topic' if len(nid.split('.'))==2 else 'section'
    nav='[Home]('+rel(ROOT/'README.md')+') Ãƒâ€šÃ‚Â· [Chapter]('+rel(chapter/'README.md')+')'
    if index: nav+=' Ãƒâ€šÃ‚Â· [Previous]('+rel(paths[units[index-1][0]])+')'
    if index+1<len(units): nav+=' Ãƒâ€šÃ‚Â· [Next]('+rel(paths[units[index+1][0]])+')'
    page=f'<!-- node-id: {nid}; role: {role} -->\n# {title}\n\n{nav}\n\nWhat decision should you make about these records?\n\n{explanation}\n\n![{title}. '+ '; '.join(f'{label} equals {value}' for label,value in zip(labels,values))+f'.](figures/{nid}.png)\n\nLook first at the row labels. Each bar starts at zero and ends at the printed count. The printed values supply a text equivalent.\n\n## Run the matching example\n\nWork in the repository folder containing cleaning.py. Python 3.12 is the tested runtime. This example uses the standard library. Save the example at the linked path or run the supplied file.\n\n```python\n{code}\n```\n\n```powershell\npython examples/cleaning/{nid}.py\n```\n\nExpected output\n\n```text\n{expected}\n```\n\nSquare brackets select a field or list position. Quotes mark text. print shows a value. Imports make named Python tools available. A with block closes the opened file when its indented lines finish. If Python cannot find a file, check that your working folder contains data/cleaning and rerun the exact command.\n\n<a id="quiz-{nid}"></a>\n## Practical quiz\n\n{quiz}\n\nAttempt this before opening the answer. Show the result and explain the decision in one sentence.\n\n<details><summary>Optional hint</summary>\n\nTrace each raw row once. Decide its status before calculating a replacement.\n\n</details>\n\n[Worked answer]('+rel(solution)+') Ãƒâ€šÃ‚Â· [Fresh retry]('+rel(retry_path)+')\n\nYou are ready when your output matches the required counts and you can explain which data determined the decision. Otherwise reread the worked example and try the fresh case.\n\nSources read for this lesson are Python csv, Python statistics and scikit-learn common pitfalls. [Research record]('+rel(ROOT/'docs'/'cleaning-sources.md')+').\n'
    if nid=='40.3.2':
        page+='\n## Complete job commands\n\n```powershell\npython cleaning.py fit data/cleaning/train-orders.csv --output outputs/train\npython cleaning.py apply data/cleaning/evaluation-orders.csv --output outputs/evaluation\npython check_cleaning.py\n```\n\nThe commands write outputs/train-clean.csv, outputs/train-review.csv, outputs/evaluation-clean.csv, outputs/evaluation-review.csv and outputs/cleaning-contract.json. Clean fields are order_id, normalized service, integer items, filled and high. True means the flag applies. Review rows keep raw fields and a reason.\n'
    if role=='topic':
        children=[(key,p) for key,p in paths.items() if key.startswith(nid+'.')]
        page+='\n## Sections\n\n'+'\n'.join(f'- [{key}]({rel(p)})' for key,p in children)+'\n'
    if nid in ['40.4', '40.4.1']:
        page += '\n## Check your independent stock attempt\n\nAfter writing your own accepted and review tables, run the supplied [stock program](../../stock.py) from the course folder. The first command learns from training only. The second applies that saved file. The third checks later outputs and confirms the saved replacement stayed unchanged.\n\n```powershell\npython stock.py fit data/cleaning/stock-train.csv --output outputs/stock-training\npython stock.py apply data/cleaning/stock-later.csv --output outputs/stock-later\npython stock.py check\n```\n\nOpen outputs/stock-training-clean.csv, outputs/stock-training-review.csv, outputs/stock-later-clean.csv and outputs/stock-later-review.csv in a text editor. Their header tells you which field is a quantity, filled flag, high flag or reason. The later review file preserves the original warehouse spelling. Compare your attempted tables with those files, then use the separate worked answer for exact expected rows. If the file cannot be found, return to the folder containing stock.py and repeat the command. If the header fails, restore stock_id,warehouse,quantity. Continue when your decision, reason and frozen-contract check agree.\n'
    path.write_text(page,encoding='utf-8')
    nodes.append({'id':nid,'role':role,'parent':'.'.join(nid.split('.')[:-1]),'path':path.relative_to(ROOT).as_posix(),'anchor':title.lower().replace(' ','-'),'objective':title,'prerequisites':['32.3.1'],'status':'core','estimated_minutes':10,'path_order':index+1,'pair':{'image':figure.relative_to(ROOT).as_posix(),'example_id':'clean-'+nid,'fixture_id':'cleaning-orders-v1','run_status':'passed','figure_review_status':'pending'},'quiz':{'id':'quiz-'+nid,'anchor':'quiz-'+nid,'solution_path':solution.relative_to(ROOT).as_posix(),'retry_path':retry_path.relative_to(ROOT).as_posix(),'verification_status':'pending'}})
(ROOT/'docs').mkdir(exist_ok=True)
(ROOT/'docs'/'cleaning-nodes.json').write_text(json.dumps(nodes,indent=2),encoding='utf-8')
print('Built and ran',len(nodes),'cleaning instructional pairs')
