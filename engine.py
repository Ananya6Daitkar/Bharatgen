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

def _map_between(pair_maps, source, target):
    """Return a source-position -> target-position map from a pair map."""
    if source==target:return list(range(4))
    i,j=sorted((source,target));mapping=pair_maps[(i,j)]
    if source==i:return mapping
    inverse=[None]*4
    for left,right in enumerate(mapping):inverse[right]=left
    return inverse

def cycle_consistency(pair_maps, languages):
    """Find option identities that disagree around each language triangle.

    This is a structural review signal only. It cannot establish translation
    correctness: any edge can be wrong, ambiguous, or contextually non-equivalent.
    """
    issues=[]
    for i,j,k in itertools.combinations(range(len(languages)),3):
        ij=_map_between(pair_maps,i,j);jk=_map_between(pair_maps,j,k);ik=_map_between(pair_maps,i,k)
        for option in range(4):
            via=jk[ij[option]]
            direct=ik[option]
            if via!=direct:
                issues.append({'languages':[languages[i],languages[j],languages[k],languages[i]],
                  'source_option':option,'via_intermediate':via,'direct':direct,
                  'path':f'{languages[i]} {"ABCD"[option]} → {languages[j]} {"ABCD"[ij[option]]} → {languages[k]} {"ABCD"[via]}',
                  'direct_path':f'{languages[i]} {"ABCD"[option]} → {languages[k]} {"ABCD"[direct]}',
                  'severity':'review'})
    return issues

def validate_mesh(versions):
    if not isinstance(versions,list) or not 3<=len(versions)<=23:
        raise ValueError('Version Mesh needs 3 to 23 language versions')
    clean=[];languages=set()
    for v in versions:
        if not isinstance(v,dict) or not isinstance(v.get('language'),str) or not v['language'].strip() or not isinstance(v.get('stem'),str) or not v['stem'].strip() or not isinstance(v.get('choices'),list) or len(v['choices'])!=4 or any(not isinstance(x,str) or not x.strip() for x in v['choices']):
            raise ValueError('Each version needs a language, a stem and four nonempty choices')
        language=v['language'].strip()
        if language.casefold() in languages:raise ValueError('Each version must use a distinct language label')
        languages.add(language.casefold())
        key=v.get('key')
        if key is not None and (type(key) is not int or key not in range(4)):raise ValueError('Keys must be A–D positions or omitted')
        clean.append({'language':language,'stem':v['stem'].strip(),'choices':[x.strip() for x in v['choices']],'key':key})
    return clean

def analyse_mesh(versions,vectors,margin=.03,minimum=.55):
    """Compare 3–23 four-choice language editions as a key-blind graph.

    `vectors` contains five vectors per version: four options then its stem.
    The model is only asked for embeddings; all graph logic is deterministic.
    """
    versions=validate_mesh(versions)
    languages=[v['language'] for v in versions]
    if len(vectors)!=5*len(versions):raise ValueError('Expected four option vectors and one stem vector per language version')
    vv=[unit(v) for v in vectors]
    if len({len(v) for v in vv})!=1:raise ValueError('Embedding dimensions differ')
    pairs=[];pair_maps={};pair_stem_scores={};review_edges=set()
    dot=lambda a,b:sum(x*y for x,y in zip(a,b))
    for i,j in itertools.combinations(range(len(versions)),2):
        start_i=i*5;start_j=j*5
        result=align(vv[start_i:start_i+4],vv[start_j:start_j+4],margin)
        pair_maps[(i,j)]=result['best']['mapping']
        stem_score=dot(vv[start_i+4],vv[start_j+4]);pair_stem_scores[(i,j)]=stem_score
        reasons=[]
        if len(result['alternatives'])>1:reasons.append('Near-best option assignments disagree; mapping is ambiguous under the provisional margin.')
        if result['best']['weakest']<minimum:reasons.append('At least one proposed option pair is below the provisional similarity floor.')
        if stem_score<minimum:reasons.append('Stem similarity is below the provisional floor; this is a review cue, not an equivalence verdict.')
        if reasons:review_edges.add((i,j))
        pairs.append({'left':languages[i],'right':languages[j],'matrix':result['matrix'],'mapping':result['best']['mapping'],'score':result['best']['score'],'weakest':result['best']['weakest'],'gap':result['gap'],'alternatives':[p['mapping'] for p in result['alternatives']],'stem_similarity':stem_score,'review_reasons':reasons})
    cycles=cycle_consistency(pair_maps,languages)
    keys=[v.get('key') for v in versions]
    key_result=None
    if all(k is not None for k in keys):
        canonical=[keys[0]]
        for i in range(1,len(versions)):canonical.append(_map_between(pair_maps,i,0)[keys[i]])
        key_result={'canonical_positions':canonical,'all_agree':len(set(canonical))==1,'scope':'Conditional on the top pairwise embeddings; review any ambiguous edge or cycle before interpreting.'}
    return {'languages':languages,'pair_count':len(pairs),'pairs':pairs,'cycle_issues':cycles,
      'cycle_issue_count':len(cycles),'review_edge_count':len(review_edges),
      'key_consistency':key_result,'status':'Review required' if cycles or review_edges or (key_result and not key_result['all_agree']) else 'No graph inconsistency surfaced; human review still required',
      'method':'Pairwise one-to-one option assignment, then triangle-cycle consistency check. Pair assignments are provisional and key-blind.',
      'limits':['A cycle mismatch localizes disagreement among pairwise proposals; it does not identify which language edge is wrong.','Cycle checks use each pair’s top assignment; near-best alternatives are surfaced separately and are not propagated through the graph.','No cycle mismatch does not prove equivalent meaning, equal difficulty, or a correct answer key.','Similarity thresholds are provisional and uncalibrated.']}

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
