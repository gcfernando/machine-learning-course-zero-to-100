"""Decode an upstream permitted speech test fixture entirely offline after setup."""
from pathlib import Path
from importlib.metadata import version
from time import perf_counter
import hashlib,json,os,re,sys
import numpy as np
from scipy.signal import resample_poly
from pocketsphinx import Decoder,get_model_path
ROOT=Path(__file__).resolve().parent

def words(text):return re.sub(r'[^a-z0-9 ]',' ',text.lower()).split()

def aligned_wer(reference,hypothesis):
    r=words(reference);h=words(hypothesis)
    if not r:raise ValueError('empty reference needs a separate declared metric policy')
    table=[list(range(len(h)+1))]
    for i,word in enumerate(r,1):
        row=[i]
        for j,candidate in enumerate(h,1):row.append(min(table[i-1][j]+1,row[-1]+1,table[i-1][j-1]+(word!=candidate)))
        table.append(row)
    i,j=len(r),len(h);ops=[];counts=dict(substitution=0,deletion=0,insertion=0)
    while i or j:
        if i and j and table[i][j]==table[i-1][j-1]+(r[i-1]!=h[j-1]):
            operation='match' if r[i-1]==h[j-1] else 'substitution'
            if operation!='match':counts[operation]+=1
            ops.append(dict(operation=operation,reference=r[i-1],hypothesis=h[j-1]));i-=1;j-=1
        elif i and table[i][j]==table[i-1][j]+1:
            counts['deletion']+=1;ops.append(dict(operation='deletion',reference=r[i-1],hypothesis=None));i-=1
        else:
            counts['insertion']+=1;ops.append(dict(operation='insertion',reference=None,hypothesis=h[j-1]));j-=1
    assert sum(counts.values())==table[-1][-1]
    return dict(reference_words=r,hypothesis_words=h,edits=counts,reference_count=len(r),wer=table[-1][-1]/len(r),alignment=list(reversed(ops)))

def decode(payload):
    if not payload or len(payload)%2:raise ValueError('need nonempty signed16-bit PCM byte pairs')
    model=Decoder(samprate=16000,logfn=os.devnull)
    begin=perf_counter();model.start_utt();model.process_raw(payload,False,True);model.end_utt();hyp=model.hyp()
    return (hyp.hypstr if hyp else ''),perf_counter()-begin

def main():
    output=ROOT/'asr-evidence';source=json.loads((output/'source.json').read_text(encoding='utf-8'));raw=(output/'goforward.raw').read_bytes()
    assert hashlib.sha256(raw).hexdigest()==source['audio_sha256']
    samples=np.frombuffer(raw,dtype='<i2').astype(float)
    rng=np.random.default_rng(3701)
    variants={'original':raw,'half_gain':np.clip(np.round(samples*.5),-32768,32767).astype('<i2').tobytes(),'noise_std300':np.clip(np.round(samples+rng.normal(0,300,len(samples))),-32768,32767).astype('<i2').tobytes()}
    # Properly resample to8kHz andback to16kHz before using the16kHz decoder.
    down=resample_poly(samples,1,2);up=resample_poly(down,2,1)[:len(samples)]
    variants['resampled_8k_back16k']=np.clip(np.round(up),-32768,32767).astype('<i2').tobytes()
    runs={}
    for name,payload in variants.items():
        transcript,seconds=decode(payload);runs[name]=dict(transcript=transcript,decode_seconds=seconds,**aligned_wer(source['reference'],transcript))
    # Independent edit fixtures separate scoring correctness from recognizer quality.
    for hypothesis,expected in [('go forward meters',.25),('go forward five meters',.25),('go forward ten big meters',.25)]:assert aligned_wer(source['reference'],hypothesis)['wer']==expected
    try:aligned_wer('', 'words')
    except ValueError:empty_rejected=True
    else:raise AssertionError('empty reference accepted')
    for bad in [b'',b'1']:
        try:decode(bad)
        except ValueError:pass
        else:raise AssertionError('invalid PCM accepted')
    model_root=Path(get_model_path());fingerprints={p.relative_to(model_root).as_posix():hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(model_root.rglob('*')) if p.is_file()}
    report=dict(environment=dict(python=sys.version,versions={p:version(p) for p in ['pocketsphinx','numpy','scipy']}),source=source,samples=len(samples),sample_rate=16000,duration_seconds=len(samples)/16000,reference_origin='upstream test fixture transcript;not provided as a constrained grammar to decoder',recognition='PocketSphinx default bundled US English acoustic andlanguage models',normalization='lowercase;non-ASCII-letter/digit punctuation replaced by spaces;whitespace split',alignment_ties='diagonal substitution/match before deletion before insertion',seed=3701,runs=runs,empty_reference_rejected=empty_rejected,invalid_pcm_rejected=True,model_file_sha256=fingerprints,source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    (output/'report.json').write_text(json.dumps(report,indent=2),encoding='utf-8');print(json.dumps({k:v for k,v in report.items() if k!='model_file_sha256'},indent=2))

if __name__=='__main__':main()
