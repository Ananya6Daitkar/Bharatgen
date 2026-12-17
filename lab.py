"""Deterministic counterfactuals; no model calls or automatic remedy selection."""
from engine import replay

def simulate(data):
    if data.get('approved') is not True:
        raise ValueError('A reviewer must approve semantic equivalence before simulation')
    mapping = data.get('mapping')
    if not isinstance(mapping, list) or len(mapping) != 4 or any(type(x) is not int for x in mapping) or sorted(mapping) != list(range(4)):
        raise ValueError('Mapping must be a permutation of 0,1,2,3')
    ka, kb = data.get('key_a'), data.get('key_b')
    if any(type(k) is not int or k not in range(4) for k in (ka,kb)):
        raise ValueError('Keys must be integers from 0 to 3')
    def scenario(name, rows, caveat):
        return {'name':name,'rows':rows,'unequal_pairs':sum(r['different'] for r in rows),'caveat':caveat}
    original = replay(mapping,ka,kb)
    # A is explicitly an assumed reference, not a solved answer.
    corrected = replay(mapping,ka,mapping[ka])
    dropped = [dict(r,credit_a=0,credit_b=0,different=False) for r in original]
    bonus = [dict(r,credit_a=1,credit_b=1,different=False) for r in original]
    scenarios = [scenario('Current keys',original,'Conditional on reviewer-approved equivalence.'),scenario('Re-key B to approved A meaning',corrected,'Assumes A key is academically correct. Requires separately keyed versions.'),scenario('Exclude item',dropped,'Removes one available mark; changes the scoring denominator.'),scenario('Award everyone one mark',bonus,'Removes discrimination on this item; authority approval required.')]
    return {'synthetic_exhaustive_pairs':True,'mapping':mapping,'reference_key_a':ka,'proposed_key_b':mapping[ka],'scenarios':scenarios,'warning':'Four possible equivalent choices, not four real candidates. No remedy is automatically recommended.'}
