"""Check every refreshed figure's immutable origin and explicit data lineage.

This validates data bindings, not the separate qualitative visual review.
"""
import ast
import hashlib
import json
import re
import sys
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]

def sha(raw):return hashlib.sha256(raw).hexdigest()
def load(path):return json.loads((ROOT/path).read_bytes())
def spec_hash(row):return sha(json.dumps(row,sort_keys=True,ensure_ascii=False).encode())

def main():
    review=load('evidence/visual-refresh/independent-data-review.json')
    specs_raw=(ROOT/'evidence/visual-refresh/specs.json').read_bytes()
    assert sha(specs_raw)==review['specs_sha256'],'Figure specifications changed after independent data review'
    specs={r['id']:r for r in json.loads(specs_raw)['pairs']}
    records={r['id']:r for r in review['records']}
    preservation=load('evidence/checkpoint07-preservation.json')
    assert review['baseline_archive_sha256']==preservation['baseline_archive_sha256']
    origins={r['id']:r for r in preservation['paired_origins']}
    manifest={r['id']:r for r in load('course-manifest.json')['nodes'] if r.get('pair')}
    assert len(specs)==len(records)==538 and set(specs)==set(records)==set(origins)==set(manifest)
    generated=load('evidence/visual-refresh/authored-generation.json')
    authored={r['id']:r for r in generated['records']}
    native_data=load('evidence/visual-refresh/native-runs.json')
    native={r['id']:r for r in native_data['native_writers']}
    assert len(authored)==generated['count']==457 and len(native)==81
    assert set(authored).isdisjoint(native) and set(authored)|set(native)==set(specs)
    spacing=load('evidence/visual-refresh/label-spacing.json')
    assert len(spacing)==24,'Unexpected set of presentation-only label overrides'
    for identity,entry in spacing.items():
        assert identity in authored and specs[identity]['kind']=='flow'
        assert entry['original']==specs[identity]['labels']
        assert len(entry['original'])==len(entry['display'])
        assert all(re.sub(r'\s+','',a)==re.sub(r'\s+','',b) for a,b in zip(entry['original'],entry['display'])),('Display override changed a source token or numeral',identity)
    semantic=load('evidence/visual-refresh/semantic-display.json')
    assert set(semantic)=={'20.6','40.1.1','40.3','4.4.3'},'Semantic display changes require individual independent review'
    correction=semantic['20.6']
    assert correction['original']==specs['20.6']['labels']
    assert correction['display'][:2]==correction['original'][:2]
    assert correction['display'][2]=='Exact entity F1: 0.0; token accuracy: 0.75'
    assert correction['source']==manifest['20.6']['path']
    assert correction['source_code_sha256']==manifest['20.6']['pair']['code_sha256']
    observed=next(r for r in load('evidence/lesson-runs.json') if r['node']=='20.6')
    assert correction['actual_stdout']==observed['output']=='0 1 1\n0.0 0.0 0.0\n0.75'
    # Independent worked-case interpretation: exact span+type match is absent,
    # whereas B-PER and the two outside-token labels are correct (3 of4).
    gold={(0,8,'PER')};predicted={(0,3,'PER')}
    assert len(gold&predicted)==0 and len(predicted-gold)==len(gold-predicted)==1
    assert sum(a==b for a,b in zip(['B-PER','I-PER','O','O'],['B-PER','O','O','O']))/4==.75
    sys.path.insert(0,str(ROOT))
    import cleaning
    training=cleaning.read_rows(ROOT/'data/cleaning/train-orders.csv')
    raw=next(row for row in training if row['order_id']=='A003')
    assert raw['items']=='' and int(not raw['items'])==1
    missing=semantic['40.1.1']
    assert missing['original']==specs['40.1.1']['cells']
    assert missing['cells']==['A003 raw item count: blank / not recorded','Missing flag: 1']
    assert missing['actual_case']==dict(raw_items='',missing_flag=1)
    contract=cleaning.fit(training)
    cleaned,_=cleaning.apply(cleaning.read_rows(ROOT/'data/cleaning/evaluation-orders.csv'),contract)
    cleaned={row['order_id']:row for row in cleaned}
    actual=dict(B001_items=cleaned['B001']['items'],B001_high=cleaned['B001']['high'],B002_items=cleaned['B002']['items'])
    high=semantic['40.3']
    assert high['original']==specs['40.3']['cells']
    assert high['cells']==['B001 item count: 100','B001 high-count flag: True','B002 filled item count: 4']
    assert high['actual_case']==actual==dict(B001_items=100,B001_high=True,B002_items=4)
    assert cleaned['B001']['high'] is True and type(cleaned['B001']['items']) is int
    dimensions=semantic['4.4.3']
    assert dimensions['original']==specs['4.4.3']['labels']
    assert dimensions['display'][:2]==dimensions['original'][:2]
    assert dimensions['display'][2]=='10 bins in each of 6 dimensions: 10^6 = 1,000,000 cells'
    assert dimensions['source']==manifest['4.4.3']['path']
    assert dimensions['source_code_sha256']==manifest['4.4.3']['pair']['code_sha256']
    observed=next(r for r in load('evidence/lesson-runs.json') if r['node']=='4.4.3')
    assert dimensions['actual_stdout']==observed['output']
    assert 10**6==1000000 and '6 1000000' in observed['output'].splitlines()
    count=0
    for identity,row in specs.items():
        review=records[identity];origin=origins[identity];node=manifest[identity]
        assert spec_hash(row)==review['spec_sha256'],('Figure data changed after review',identity)
        assert row['checkpoint06_sha256']==origin['baseline_image_sha256']==review['baseline_image_sha256']
        assert row['checkpoint06_code_sha256']==origin['baseline_code_sha256']==review['baseline_code_sha256']
        assert row['current_code_sha256']==node['pair']['code_sha256']==review['current_code_sha256']
        assert (row['page'],row['image'])==(node['path'],node['pair']['image'])
        if identity in native:
            item=native[identity]
            assert item['image']==row['image'] and item['baseline_reproduced_png_sha256']==origin['baseline_image_sha256']
            assert sha((ROOT/item['script']).read_bytes())==item['after_source']
            assert sha((ROOT/row['image']).read_bytes())==item['new_png_sha256'],('Native figure changed',identity)
        else:
            item=authored[identity]
            assert item['image']==row['image'] and item['baseline_sha256']==origin['baseline_image_sha256']
            assert sha((ROOT/row['image']).read_bytes())==item['image_sha256'],('Authored figure changed',identity)
            meaning=item['meaning']
            keys={'unit-grid':['names','values','unit'],'flow':['labels'],'input-output':['input_name','input_repr','observed_output'],'comparison-cells':['cells','caption'],'bars':['names','values','unit'],'number-line':['values','limits','unit','caption'],'packing-rule':['xs','ys','xunit','yunit','xlimits','ylimits']}[row['kind']]
            for key in keys:
                observed='rendered_labels' if key=='labels' else 'minute_squares' if row['kind']=='unit-grid' and key=='values' else key
                expected=semantic[identity]['display'] if key=='labels' and identity in semantic else semantic[identity][key] if identity in semantic and key in semantic[identity] and key in {'cells','caption'} else spacing[identity]['display'] if key=='labels' and identity in spacing else row[key]
                assert meaning[observed]==expected,('Renderer data receipt differs from reviewed source',identity,key)
        if row['kind']=='input-output':
            cases=load(row['source_record']);case=next(r for r in cases if r['id']==identity)
            source=(ROOT/row['source_script']).read_bytes()
            assert case['script']==row['source_script'] and sha(source)==case['sha256']==review['source_sha256']
            assert repr(case['cases'][0]['input'])==row['input_repr'] and case['cases'][0]['observed']==row['observed_output']
            assignments=[n for n in ast.parse(source.decode('utf-8-sig')).body if isinstance(n,ast.Assign)]
            assert any(isinstance(n.targets[0],ast.Name) and n.targets[0].id==row['input_name'] and ast.literal_eval(n.value)==case['cases'][0]['input'] for n in assignments)
            count+=1
    assert count==158
    print(json.dumps(dict(status='passed',immutable_pair_origins=538,authored_render_data_bindings=457,native_source_image_bindings=81,independent_source_data_reviews=538,exact_case0_bindings=count,whitespace_only_display_overrides=len(spacing),individually_reviewed_semantic_corrections=len(semantic),scope='Figure source/data fidelity; graphical readability and learner effectiveness are separate evidence'),indent=2))

if __name__=='__main__':main()
