# -*- coding: utf-8 -*-
"""v14.1 second deepening pass: merges topics_deep_a/b into topics_data.TOPICS."""
import topics_deep_a as A, topics_deep_b as B
PROFILES=A.PROFILES
DEEP=dict(A.DEEP); DEEP.update(B.DEEP)
