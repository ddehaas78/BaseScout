#!/usr/bin/env python3
"""Build js/06d-jigsaw264.js: the pieces 26.4 changed, the only ones kept apart from js/06d-jigsawdata.js (26.3).

    python3 i18n/jigsaw_new.py <06d-jigsawdata.js as jigsaw.py builds it with DATA = '26.4-data'>
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
def load(p):
    s = open(p, encoding='utf-8').read().splitlines()[1]
    return json.loads(s[s.index('{'):s.rindex('}') + 1])

old, new = load(os.path.join(HERE, '..', 'js', '06d-jigsawdata.js')), load(sys.argv[1])
assert old['names'] == new['names'] and old['pools'] == new['pools'] and old['starts'] == new['starts'], 'more than pieces changed'
diff = {i: b for i, (a, b) in enumerate(zip(old['temps'], new['temps'])) if a != b}
open(os.path.join(HERE, '..', 'js', '06d-jigsaw264.js'), 'w', encoding='utf-8').write(
    '// pieces changed in Java 26.4, by their number in JIG.temps (built by i18n/jigsaw_new.py; do not edit)\n'
    'const JIG_264 = ' + json.dumps(diff, separators=(',', ':')) + ';\n')
print(len(diff), 'pieces')
