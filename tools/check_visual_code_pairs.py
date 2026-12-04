"""Audit all manifest PNG/code pairs and retain explicit semantic-review limits.

Image statistics are readability proxies, never an OCR or learning-outcome proof.
"""
from collections import Counter,defaultdict
import hashlib,json,re,sys
from html.parser import HTMLParser
from pathlib import Path
import markdown
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from course_markers import units
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/"evidence/visual-code"

class Images(HTMLParser):
    def __init__(self):super().__init__();self.images=[]
    def handle_starttag(self,tag,attrs):
        if tag=="img":self.images.append(dict(attrs))

def main():
    (ROOT/"evidence"/"checkpoint08").mkdir(exist_ok=True)
    manifest=json.loads((ROOT/"course-manifest.json").read_text(encoding="utf-8-sig"))
    pairs=[n for n in manifest["nodes"] if n.get("pair")]
    assert len(pairs)==538
    runs=json.loads((ROOT/"evidence/lesson-runs.json").read_text());assert len({r["node"] for r in runs})==len(runs)
    runs={r["node"]:r for r in runs}
    image_owners=defaultdict(list);pixel_owners=defaultdict(list);example_owners=defaultdict(list);fixture_owners=defaultdict(list)
    records=[];page_units={};feature_data={row["path"]:row for row in json.loads((ROOT/"evidence/accessibility/feature-figure-text-refresh.json").read_text())}
    pilot_data={row["image"]:row for row in json.loads((OUT/"pilot-figure-specs.json").read_text())}
    for node in pairs:
        identity=node["id"];page=ROOT/node["path"]
        if node["path"] not in page_units:
            entries=list(units(page.read_text(encoding="utf-8-sig")));assert len(entries)==len({u.node for u in entries}),page
            page_units[node["path"]]={u.node:u for u in entries}
        unit=page_units[node["path"]][identity];assert unit.role==node["role"]
        image_path=node["pair"]["image"];path=ROOT/image_path
        display_path=node["pair"]["display_image"];display_target=ROOT/display_path
        assert display_target.is_file() and display_path=="assets/figures/"+image_path,(identity,"published figure is missing")
        parser=Images();parser.feed(markdown.markdown(unit.markdown,extensions=["fenced_code","tables"]))
        matches=[im for im in parser.images if (page.parent/im["src"].split("#")[0]).resolve()==display_target.resolve()]
        assert len(matches)==1,(identity,"image is not uniquely linked inside owning ID",matches)
        alt=matches[0].get("alt","");assert alt.strip(),(identity,"empty alternative")
        image_owners[image_path].append(identity);example_owners[node["pair"]["example_id"]].append(identity);fixture_owners[node["pair"]["fixture_id"]].append(identity)
        with Image.open(path) as im:
            assert im.format=="PNG",(identity,im.format)
            im.load();rgba=im.convert("RGBA");background=Image.new("RGBA",im.size,"white");background.alpha_composite(rgba);rgb=background.convert("RGB")
            width,height=rgb.size;array=np.asarray(rgb);gray=np.asarray(rgb.convert("L"));contrast=float(gray.std());spread=int(gray.max())-int(gray.min())
            background_pixel=np.array(rgb.getpixel((0,0)));ink=float(np.mean(np.max(np.abs(array.astype(int)-background_pixel),axis=2)>25))
            assert width>=480 and height>=160,(identity,"insufficient image dimensions",rgb.size)
            assert spread>=40 and contrast>=5 and ink>=.01,(identity,"blank or nearly blank visual",spread,contrast,ink)
            pixel_hash=hashlib.sha256(str(rgb.size).encode()+rgb.tobytes()).hexdigest();pixel_owners[pixel_hash].append(identity)
        code=re.search(r"^```python\s*\n(.*?)\n```",unit.markdown,re.M|re.S);assert code,identity
        code_hash=hashlib.sha256(code[1].encode()).hexdigest();observed=runs[identity]
        assert code_hash==node["pair"]["code_sha256"]==observed["source_sha256"],(identity,"stale code/output evidence")
        assert observed["status"] in {"matched output","expected failure and recovery matched"},identity
        if observed["status"]=="matched output":assert observed["output"]==observed["expected"],(identity,"observed output mismatch")
        else:assert "TypeError" in observed["stderr"] and observed["recovery_output"]=="total parcels 12",identity
        output=observed.get("recovery_output") or observed["output"]
        compact=lambda s:re.sub(r"\s+","",s)
        output_overlap=bool(output) and all(compact(line) in compact(alt) for line in output.splitlines() if line.strip())
        label_data=None
        if image_path in feature_data:
            source=feature_data[image_path];assert source["source"]==node["path"]
            label_data=dict(kind="available figure refresh labels",labels=source["labels"],source="evidence/accessibility/feature-figure-text-refresh.json")
            checked=re.sub(r"^\s*[\u2014\u2192:]\s*", "", source["labels"][-1].split("Checked result",1)[-1])
            label_data["checked_result_equals_observed"]=compact(checked)==compact(output)
            label_data["checked_result_matches_observed_line"]=any(compact(checked)==compact(line) for line in output.splitlines())
            assert label_data["checked_result_matches_observed_line"],(identity,"figure checked-result labels disagree with case output",checked,output)
        elif image_path in pilot_data:
            source=pilot_data[image_path];assert source["id"]==identity and source["page"]==node["path"] and source["inline_code_sha256"]==code_hash
            label_data=dict(kind="reviewed reproducible beginner labels",labels=source["labels"],source="evidence/visual-code/pilot-figure-specs.json",case_relation="manually reviewed in the visual sample")
        records.append(dict(id=identity,role=node["role"],page=node["path"],image=image_path,display_image=display_path,display_sha256=hashlib.sha256(display_target.read_bytes()).hexdigest(),image_sha256=hashlib.sha256(path.read_bytes()).hexdigest(),pixel_sha256=pixel_hash,width=width,height=height,gray_stddev=contrast,luminance_range=spread,non_background_fraction=ink,alternative=alt,code_sha256=code_hash,observed_run_status=observed["status"],observed_output=output,complete_output_literal_in_alternative=output_overlap,available_label_data=label_data,structural_verdict="passed",semantic_limit="PNG statistics and label overlap cannot prove text readability or mathematical semantics; see stratified agent visual review"))
    for name,owners in [("image paths",image_owners),("pixel images",pixel_owners),("example IDs",example_owners)]:
        assert not any(len(v)>1 for v in owners.values()),(name,{k:v for k,v in owners.items() if len(v)>1})
    sample_ids=["2.1","8.1","16.4","24.1","35.1","40.4","1.2.5","4.4.1","13.1.1","21.3.1","30.2.1","37.2.1","21.2","32.1","32.1.1","32.2","32.2.1","32.3","32.3.1"]+[r["id"] for r in records if r["role"] in {"subtopic","subsection"}]
    assert len(sample_ids)==len(set(sample_ids)) and set(sample_ids)<={r["id"] for r in records}
    sample_path=OUT/"sample-reviewed.json"
    reviewed={row["id"]:row for row in json.loads(sample_path.read_text())["units"]}
    assert set(reviewed)==set(sample_ids),"Visual review must cover the declared role-stratified sample"
    full_record=json.loads((OUT/"full-reviewed.json").read_bytes())
    full_reviewed={row["id"]:row for row in full_record["units"]}
    assert len(full_record["units"])==538 and set(full_reviewed)=={r["id"] for r in records},"Full visual review must cover all 538 pairs"
    # The checkpoint06 review remains historical evidence for its original
    # raster hashes. Redesigned rasters require fresh current inspection;
    # unchanged calculations alone cannot renew a graphical judgment.
    preservation=json.loads((ROOT/'evidence/checkpoint07-preservation.json').read_bytes())
    origins={row['id']:row for row in preservation['paired_origins']}
    for path,expected in preservation['historical_visual_review_sha256'].items():
        assert hashlib.sha256((ROOT/path).read_bytes()).hexdigest()==expected,('Historical visual review changed',path)
    fresh_record=json.loads((ROOT/'evidence/visual-refresh/current-reviewed.json').read_bytes())
    fresh={row['id']:row for row in fresh_record['units']}
    assert len(fresh_record['units'])==538 and set(fresh)=={r['id'] for r in records},'Current graphical review must cover all538 pairs'
    for path,expected in fresh_record['source_review_sha256'].items():
        assert hashlib.sha256((ROOT/path).read_bytes()).hexdigest()==expected,('Current graphical review provenance changed',path)
    for rec in records:
        full=full_reviewed[rec['id']];origin=origins[rec['id']]
        assert (full['page'],full['image'])==(rec['page'],rec['image']),(rec['id'],'historical visual ownership changed')
        assert full['status']=='passed within stated worked-case scope',(rec['id'],'historical visual judgment incomplete')
        assert (full['image_sha256'],full['code_sha256'],full['observed_output'])==(origin['baseline_image_sha256'],origin['baseline_code_sha256'],rec['observed_output']),(rec['id'],'historical review no longer matches immutable06 evidence')
        current=fresh[rec['id']]
        assert current['status']=='passed within stated worked-case scope',(rec['id'],'current visual judgment incomplete')
        assert (current['page'],current['image'],current['image_sha256'],current['code_sha256'],current['observed_output'])==(rec['page'],rec['image'],rec['image_sha256'],rec['code_sha256'],rec['observed_output']),(rec['id'],'current visual review stale')
        assert current['review_source'] in fresh_record['source_review_sha256']
        rec['full_agent_visual_review']=current
        rec['historical_checkpoint06_visual_review']=full
        review=reviewed.get(rec['id'])
        if review:
            assert review['image_sha256']==origin['baseline_image_sha256'] and review['code_sha256']==origin['baseline_code_sha256'],(rec['id'],'historical sample review no longer matches immutable06')
        rec['agent_visual_review']=current
        rec['historical_role_stratified_sample']=review
    by_id={r["id"]:r for r in records};font=ImageFont.truetype("DejaVuSans.ttf",19) if sys.platform!="win32" else ImageFont.truetype("arial.ttf",19)
    for batch in range(0,len(sample_ids),6):
        chosen=sample_ids[batch:batch+6];sheet=Image.new("RGB",(2200,1200),"white");draw=ImageDraw.Draw(sheet)
        for index,identity in enumerate(chosen):
            rec=by_id[identity];x=(index%2)*1100;y=(index//2)*400
            draw.text((x+12,y+5),identity+" | "+rec["role"],fill="black",font=font)
            with Image.open(ROOT/rec["image"]) as im:
                im=im.convert("RGB");im.thumbnail((1080,350));sheet.paste(im,(x+10,y+35))
        sheet.save(ROOT/"evidence"/"checkpoint08"/f"source-sample-{batch//6+1}.png")
    summary=dict(pairs=len(records),roles=dict(Counter(r["role"] for r in records)),minimum_dimensions=[min(r["width"] for r in records),min(r["height"] for r in records)],unique_image_paths=len(image_owners),unique_pixel_images=len(pixel_owners),unique_example_ids=len(example_owners),unique_fixture_ids=len(fixture_owners),shared_fixture_families={k:v for k,v in fixture_owners.items() if len(v)>1},code_hash_and_observed_evidence_matches=len(records),complete_output_literal_in_alternative=sum(r["complete_output_literal_in_alternative"] for r in records),available_label_records=sum(r["available_label_data"] is not None for r in records),feature_label_exact_output_matches=sum(bool(r["available_label_data"] and r["available_label_data"].get("checked_result_equals_observed")) for r in records),feature_label_matching_output_line=sum(bool(r["available_label_data"] and r["available_label_data"].get("checked_result_matches_observed_line")) for r in records),visual_sample_ids=sample_ids,agent_visual_review_count=len(full_reviewed),prior_visual_sample_count=len(reviewed),not_individually_visually_inspected=len(records)-len(full_reviewed),automated_readability_scope="Actual PNG decoding, size, luminance spread, contrast and non-background content; no OCR or proof of arbitrary text/plot semantics")
    (ROOT/"evidence"/"checkpoint08"/"source-pairs.json").write_text(json.dumps(dict(summary=summary,pairs=records),indent=2)+"\n",encoding="utf-8")
    print(json.dumps(summary,indent=2))
if __name__=="__main__":main()
