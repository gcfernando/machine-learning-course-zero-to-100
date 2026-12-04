"""Verify registered Markdown reader cues and exact preservation of their prior body."""
import hashlib
import json
from functools import lru_cache
from pathlib import Path
import posixpath
import re
from urllib.parse import unquote, urlsplit

ROOT=Path(__file__).resolve().parents[1]


@lru_cache(maxsize=1)
def figure_sources():
    receipt=ROOT/'evidence/checkpoint08-figures.json'
    return {row['display']:row['source'] for row in json.loads(receipt.read_bytes())['figures']} if receipt.exists() else {}


def restore_figure_links(raw,page):
    """Restore only declared display PNG paths before comparing original text."""
    replacements={}
    for match in re.finditer(rb'\]\(([^\s)]+)\)',raw):
        href=match[1].decode('utf-8');url=urlsplit(href)
        if url.scheme or url.netloc:continue
        destination=posixpath.normpath(posixpath.join(posixpath.dirname(page),unquote(url.path)))
        source=figure_sources().get(destination)
        if source:
            restored=posixpath.relpath(source,posixpath.dirname(page) or '.')
            if url.fragment:restored+='#'+url.fragment
            replacements[match[1]]=restored.encode('utf-8')
    return re.sub(rb'(?<=\]\()([^\s)]+)(?=\))',lambda m:replacements.get(m[0],m[0]),raw)


def original_body(raw,wrapper,expected_hash,page=None):
    if page:raw=restore_figure_links(raw,page)
    newline=b'\r\n' if b'\r\n' in raw else b'\n'
    expected=wrapper.replace('\n',newline.decode()).encode('utf-8')
    assert raw.count(expected)==1,'Registered reader cue is missing or repeated'
    assert raw.count(b'<!-- reader-cue:')==1 and raw.count(b'<!-- /reader-cue -->')==1
    start=raw.index(expected);end=start+len(expected)
    heading=re.search(rb'(?m)^(?:\xef\xbb\xbf)?# [^\r\n]*(?:\r?\n|$)',raw)
    assert heading and heading.end()<=start and not raw[heading.end():start].strip(),'Reader cue must follow H1'
    for left in range(3):
        for right in range(3):
            left_bytes=newline*left;right_bytes=newline*right
            if left and raw[start-len(left_bytes):start]!=left_bytes:continue
            if right and raw[end:end+len(right_bytes)]!=right_bytes:continue
            restored=raw[:start-len(left_bytes)]+raw[end+len(right_bytes):]
            if hashlib.sha256(restored).hexdigest()==expected_hash:return restored
            if not restored.startswith(b'\xef\xbb\xbf') and hashlib.sha256(b'\xef\xbb\xbf'+restored).hexdigest()==expected_hash:return b'\xef\xbb\xbf'+restored
            receipt_path=ROOT/'evidence/markdown-style/footer-return-corrections.json'
            if receipt_path.is_file():
                edits=[row for row in json.loads(receipt_path.read_bytes())['files'].values() if row['before_body_sha256']==expected_hash]
                assert len(edits)<=1,'Ambiguous footer restoration'
                for edit in edits:
                    if hashlib.sha256(restored).hexdigest()!=edit['after_body_sha256']:continue
                    candidate=restored
                    for change in reversed(edit['replacements']):
                        before=change['before'].encode('utf-8');after=change['after'].encode('utf-8')
                        assert candidate.count(after)==1,'Declared footer correction is missing or repeated'
                        assert re.fullmatch(rb'\[[^]\r\n]+\]\([^)\r\n]+\)\r?\n',before),'Footer correction must change a link-only row'
                        assert re.fullmatch(rb'\[[^]\r\n]+\]\([^)\r\n]+\)\r?\n',after),'Footer correction must remain a link-only row'
                        candidate=candidate.replace(after,before,1)
                    assert hashlib.sha256(candidate).hexdigest()==expected_hash,'Footer reversal did not restore original bytes'
                    return candidate
    raise AssertionError('Deleting the declared cue does not recover the reviewed original body')


def main():
    evidence=ROOT/'evidence/markdown-style'
    cues=json.loads((evidence/'reader-cues.json').read_bytes())['wrappers']
    coverage=json.loads((evidence/'coverage.json').read_bytes())
    assert len(coverage['records'])==coverage['changed_files']
    assert len({r['path'] for r in coverage['records']})==len(coverage['records'])
    for row in coverage['records']:
        raw=(ROOT/row['path']).read_bytes()
        assert hashlib.sha256(raw).hexdigest()==row['after_sha256'],('Styled file changed',row['path'])
        cue=row.get('cue_literal',cues[row['category']])
        primary=re.findall(r'\*\*\[([^]]+)\]\(([^)]+)\)\*\*',cue)
        assert len(primary)==1,('Reader cue must have one primary control',row['path'])
        assert (row['primary_action']['label'],row['primary_action']['href'])==primary[0],('Reader cue primary receipt differs',row['path'])
        original_body(raw,cue,row['before_sha256'],row['path'])
    print('PASS',len(coverage['records']),'exact reader cues and independently restored original bodies')


if __name__=='__main__':main()
