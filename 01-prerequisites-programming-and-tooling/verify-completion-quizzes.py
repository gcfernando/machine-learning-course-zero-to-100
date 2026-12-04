import json,os,subprocess,sys,hashlib
from pathlib import Path
C=Path(__file__).resolve().parent
R=C.parent
env=dict(os.environ)
cases=[
("1.1.2","01-python-for-machine-learning/examples/1.1.2.py",{"[1, 2, 3, 4], dtype":"[2, 4, 6], dtype"},"24 12"),
("1.1.2","01-python-for-machine-learning/examples/1.1.2.py",{"[1, 2, 3, 4], dtype":"[3, 5], dtype"},"16 8"),
("1.2.4","02-core-scientific-libraries/examples/1.2.4.py",{"[3.0, 5.0, 7.0]":"[4.0, 7.0, 10.0]"},"[13.0]"),
("1.2.4","02-core-scientific-libraries/examples/1.2.4.py",{"[3.0, 5.0, 7.0]":"[6.0, 10.0, 14.0]","predict([[4.0]])":"predict([[5.0]])"},"[22.0]"),
("1.2.5","02-core-scientific-libraries/examples/1.2.5.py",{"arange(6":"arange(8","reshape(2, 3)":"reshape(2, 4)","[10, 20, 30]":"[10, 20, 30, 40]"},"int64 64"),
("1.2.5","02-core-scientific-libraries/examples/1.2.5.py",{"reshape(2, 3)":"reshape(3, 2)","[10, 20, 30]":"[10, 20]"},"int64 48"),
("1.3.1","03-supporting-tools/examples/1.3.1.py",{"[2, 4, 6]":"[1, 3, 8]"},"[1, 3, 8] 12"),
("1.3.1","03-supporting-tools/examples/1.3.1.py",{"[2, 4, 6]":"[0, 5]"},"[0, 5] 5"),
("1.3.4","03-supporting-tools/examples/1.3.4.py",{"np.arange(6, dtype=np.float32).reshape(2, 3)":"np.array([[1, 2], [3, 4]], dtype=np.float32)","np.ones((3, 4)":"np.ones((2, 1)","2 * 3 * 4":"2 * 2 * 1"},"[[3.0], [7.0]]"),
("1.3.4","03-supporting-tools/examples/1.3.4.py",{"np.arange(6, dtype=np.float32).reshape(2, 3)":"np.array([[2, 5, 1]], dtype=np.float32)","np.ones((3, 4)":"np.ones((3, 1)","2 * 3 * 4":"1 * 3 * 1"},"[[8.0]]"),
("array","02-core-scientific-libraries/examples/array_extensions.py",{"[[2, 3], [4, 5]]":"[[1, 4], [4, 5]]"},"[9.0, 14.0]"),
("array","02-core-scientific-libraries/examples/array_extensions.py",{"[[2, 3], [4, 5]]":"[[3, 2], [4, 5]]"},"[7.0, 14.0]"),
("table","02-core-scientific-libraries/examples/table_extensions.py",{"[2, None, 4]":"[2, None, 7]","[2, 0, 4]":"[2, 0, 7]"},"'A': 9.0"),
("table","02-core-scientific-libraries/examples/table_extensions.py",{"[2, None, 4]":"[1, None, 3]","[2, 0, 4]":"[1, 0, 3]"},"'A': 4.0"),
("sql","03-supporting-tools/examples/sql_extensions.py",{'("A",2,4)':'("A",2,5)'},"('A', 2, 'north', 7)"),
("sql","03-supporting-tools/examples/sql_extensions.py",{'("A",1,2),("A",2,4)':'("A",1,3),("A",2,6)'},"('A', 2, 'north', 9)"),
]
records=[]
for node,path,changes,expected in cases:
 code=(C/path).read_text(encoding="utf-8")
 for old,new in changes.items():
  assert old in code,(node,old)
  code=code.replace(old,new)
 result=subprocess.run([sys.executable,"-c",code],cwd=R,capture_output=True,text=True,env=env,timeout=60)
 assert result.returncode==0 and expected in result.stdout,(node,result.stdout,result.stderr[-700:])
 records.append(dict(node=node,changes=changes,expected_substring=expected,output=result.stdout,status="passed",code_sha256=hashlib.sha256(code.encode()).hexdigest()))
# Check the actual mock receiver for schema failures through its public function.
code=(C/"03-supporting-tools/examples/1-3-5.py").read_text(encoding="utf-8")
extra="""
bad = ['{}', '[null]', '[{"id":"a","parcels":true}]', '[{"id":"a","parcels":-1}]', '[{"id":"a","parcels":2},{"id":"a","parcels":3}]']
for value in bad:
    try:
        mock_api(value)
    except ValueError:
        pass
    else:
        raise AssertionError(value)
print("five invalid exchanges rejected")
"""
result=subprocess.run([sys.executable,"-c",code+extra],cwd=R,capture_output=True,text=True,env=env)
assert result.returncode==0 and "five invalid" in result.stdout
records.append(dict(node="1.3.5",output=result.stdout,status="passed"))
(C/"completion-quizzes.json").write_text(json.dumps(records,indent=2),encoding="utf-8")
print("PASS",len(records),"changed-input, retry and receiver tests")
