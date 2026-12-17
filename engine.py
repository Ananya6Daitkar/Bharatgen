"""Model-independent bilingual alignment and credit replay."""
import itertools, math, re, unicodedata

def normalized(s):
    return unicodedata.normalize('NFC',s).strip()

def validate(q):
    for name in ('id','stem_a','stem_b','lang_a','lang_b','mode'):
        if not isinstance(q.get(name),str) or not q[name].strip(): raise ValueError(f'Missing {name}')
    if q['lang_a']==q['lang_b']: raise ValueError('Choose two distinct languages')
    for name in ('a','b'):
        if not isinstance(q.get(name),list) or len(q[name])!=4 or any(not isinstance(x,str) or not x.strip() for x in q[name]): raise ValueError('Each language needs four nonempty choices')
    if q['mode'] not in ('shared','separate'): raise ValueError('Unknown key mode')
    for name in ('key_a','key_b'):
        if type(q.get(name)) is not int or q[name] not in range(4): raise ValueError('Keys must be positions A–D')
    if q['mode']=='shared' and q['key_a']!=q['key_b']: raise ValueError('Shared sheets need identical keys')

def unit(v):
    if not isinstance(v,list) or not v or any(type(x) not in (int,float) or not math.isfinite(x) for x in v): raise ValueError('Invalid embedding vector')
    n=math.hypot(*v)
    if not math.isfinite(n) or n<=0: raise ValueError('Zero embedding vector')
    return [x/n for x in v]

def align(left,right,margin=.03):
    # Keys are deliberately absent from this function.
    if len(left)!=4 or len(right)!=4: raise ValueError('Expected four vectors per language')
    vectors=[unit(v) for v in left+right]
    if len({len(v) for v in vectors})!=1: raise ValueError('Embedding dimensions differ')
    matrix=[[sum(x*y for x,y in zip(a,b)) for b in vectors[4:]] for a in vectors[:4]]
    ranked=sorted([{'mapping':list(p),'score':sum(matrix[i][p[i]] for i in range(4))/4,'weakest':min(matrix[i][p[i]] for i in range(4))} for p in itertools.permutations(range(4))],key=lambda x:x['score'],reverse=True)
    return {'matrix':matrix,'best':ranked[0], 'alternatives':[p for p in ranked if ranked[0]['score']-p['score']<=margin], 'gap':ranked[0]['score']-ranked[1]['score']}

def replay(mapping,ka,kb):
    if sorted(mapping)!=list(range(4)): raise ValueError('Confirm a one-to-one mapping of all four choices')
    return [{'a':i,'b':j,'credit_a':int(i==ka),'credit_b':int(j==kb),'different':(i==ka)!=(j==kb)} for i,j in enumerate(mapping)]

def regression(previous, current):
    """Compare deterministic review indicators across a declared revision pair.

    This compares recorded evidence only; it does not establish that a paper is safe.
    """
    old=set(previous.get('flags',[])); new=set(current.get('flags',[]))
    old_conflicts={(x['a'],x['b']) for x in previous.get('replay',[]) if x.get('different')}
    new_conflicts={(x['a'],x['b']) for x in current.get('replay',[]) if x.get('different')}
    return {
      'resolved_flags':sorted(old-new),
      'persistent_flags':sorted(old&new),
      'new_flags':sorted(new-old),
      'resolved_credit_differences':[{'a':a,'b':b} for a,b in sorted(old_conflicts-new_conflicts)],
      'persistent_credit_differences':[{'a':a,'b':b} for a,b in sorted(old_conflicts&new_conflicts)],
      'new_credit_differences':[{'a':a,'b':b} for a,b in sorted(new_conflicts-old_conflicts)],
      'scope':'Recorded indicators and conditional key replay only; human bilingual review remains required.'
    }

def flags(q):
    f=[]
    for side in ('a','b'):
        if len(set(normalized(s).casefold() for s in q[side]))<4:f.append(f'Duplicate choice in language {side.upper()}')
    texts=[q['stem_a'],q['stem_b']]+q['a']+q['b']
    if any(re.search(r'\b(not|except|irrelevant|incorrect|least|most|none|both)\b|नहीं|असत्य|विसंगत|दोनों|उपर्युक्त',s,re.I) for s in texts):f.append('Negation, qualifier or referenced choices require bilingual review')
    nums=lambda s: re.findall(r'[-+]?\d+(?:[.,]\d+)?',unicodedata.normalize('NFKC',s).translate(str.maketrans('०१२३४५६७८९','0123456789')))
    if sorted(nums(q['stem_a']))!=sorted(nums(q['stem_b'])):f.append('Question quantities differ')
    if not q.get('stems_confirmed'):f.append('Confirm that both question stems ask the same question')
    return f

def crash_evidence(q, stem_vectors=None):
    evidence=[]
    neg=lambda t: bool(re.search(r'\b(not|except|never|incorrect)\b|नहीं|नही|मत|नसले|नसलेले',t,re.I))
    if neg(q['stem_a']) != neg(q['stem_b']):
        evidence.append({'kind':'negation','severity':'review','detail':'Known negation marker appears in only one stem; lexical coverage is limited.'})
    units=lambda t: sorted(re.findall(r'(?<![A-Za-z])(mm|cm|km|mg|kg|ml|mL|°C|°F|%)(?![A-Za-z])',t))
    if units(q['stem_a']) != units(q['stem_b']):
        evidence.append({'kind':'units','severity':'review','detail':'Recognized unit symbols differ across stems; equivalence needs review.'})
    for side in ('a','b'):
        stem=normalized(q['stem_'+side]).casefold()
        hits=[i for i,t in enumerate(q[side]) if len(normalized(t))>=4 and normalized(t).casefold() in stem]
        if hits: evidence.append({'kind':'literal_overlap','side':side,'options':hits,'severity':'review','detail':'Option text occurs in the stem; possible cue, not proof of answer leakage.'})
    if stem_vectors is not None:
        vv=[unit(v) for v in stem_vectors]
        if len(vv)!=10 or len({len(v) for v in vv})!=1: raise ValueError('Expected ten consistent stem/option vectors')
        dot=lambda a,b:sum(x*y for x,y in zip(a,b))
        evidence.append({'kind':'semantic_cue_scores','severity':'informational','stem_similarity':dot(vv[8],vv[9]),'a':[dot(vv[8],v) for v in vv[:4]],'b':[dot(vv[9],v) for v in vv[4:8]],'detail':'Uncalibrated stem/option cosine scores. Topic similarity does not establish answer leakage.'})
    return evidence

def analyse(q,vectors,margin=.03,minimum=.55):
    validate(q)
    result=align(vectors[:4],vectors[4:8],margin)
    result['crash_evidence']=crash_evidence(q,vectors if len(vectors)==10 else None)
    checks=flags(q)
    checks.extend(e['detail'] for e in result['crash_evidence'] if e['severity']=='review')
    if any(p['weakest']<minimum for p in result['alternatives']):checks.append('At least one proposed pair has weak similarity')
    # A parity witness is conditional on each proposed mapping. Keep every
    # near-best mapping visible so reviewers can see when uncertainty changes
    # the scoring conclusion; never collapse this into a fairness verdict.
    for p in result['alternatives']:
        p['credit_differences']=[r for r in replay(p['mapping'],q['key_a'],q['key_b']) if r['different']]
    outcomes=[bool(p['credit_differences']) for p in result['alternatives']]
    result['parity_evidence']={
        'mapping_is_key_blind':True,
        'best_mapping_credit_pairs':len(replay(result['best']['mapping'],q['key_a'],q['key_b']))-sum(r['different'] for r in replay(result['best']['mapping'],q['key_a'],q['key_b'])),
        'best_mapping_credit_differences':[r for r in replay(result['best']['mapping'],q['key_a'],q['key_b']) if r['different']],
        'alternative_outcomes':sorted(set(outcomes)),
        'conditional_only':True,
    }
    if checks:state='Needs bilingual review'
    elif len(set(outcomes))>1:state='Priority review'
    elif all(outcomes):state='Possible scoring conflict'
    elif len(outcomes)>1:state='Unresolved wording'
    elif q['mode']=='shared' and result['best']['mapping']!=list(range(4)):state='Layout difference'
    else:state='No conflict detected'
    result.update(status=state,flags=checks,replay=replay(result['best']['mapping'],q['key_a'],q['key_b']),review_required=True,thresholds={'margin':margin,'minimum':minimum,'calibrated':False})
    return result
