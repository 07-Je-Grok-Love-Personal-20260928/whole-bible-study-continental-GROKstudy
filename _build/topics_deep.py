# -*- coding: utf-8 -*-
"""v14.2 deepening pass: merges v14.1 topics_deep_a/b + v14.2 expanded 40 profiles & deep dives."""
import topics_deep_a as A, topics_deep_b as B
from topics_v142_prof_a import PROFILES_A
from topics_v142_prof_b import PROFILES_B
from topics_v142_contrast import CONTRAST_14, DEEP_COMFORT
from topics_v142_more import DEEP_MORE, PEOPLE_TIMELINE_MER

PROFILES = A.PROFILES
PROFILES_V142 = PROFILES_A + PROFILES_B
DEEP = {}
for src in (A.DEEP, B.DEEP):
    for k, v in src.items():
        DEEP[k] = dict(v)

# Append contrast 14 deep cards
DEEP.setdefault('contrast', {})['contrast_14'] = CONTRAST_14

# Append comfort & wisdom deep cards and stories
for k, target_key in [('suffering', 'deep'), ('wisdom', 'deep')]:
    d = DEEP.setdefault(k, {})
    d[target_key] = list(d.get(target_key) or []) + list(DEEP_COMFORT[k])
for k in ('suffering', 'wisdom'):
    d = DEEP.setdefault(k, {})
    d['deep_stories'] = list(d.get('deep_stories') or []) + list(DEEP_COMFORT[k + '_stories'])

# Append more deep cards and stories
for k, v in DEEP_MORE.items():
    d = DEEP.setdefault(k, {})
    if v.get('extra_deep'):
        d['deep'] = list(d.get('deep') or []) + list(v['extra_deep'])
    if v.get('extra_stories'):
        d['deep_stories'] = list(d.get('deep_stories') or []) + list(v['extra_stories'])

# People timeline visual
DEEP.setdefault('people', {})['people_timeline_mer'] = PEOPLE_TIMELINE_MER
