#!/usr/bin/env python3
"""Regenerate the self-contained catalog after editing catalog.json."""
import json
from pathlib import Path
root=Path(__file__).resolve().parent
data=json.loads((root/'catalog.json').read_text(encoding='utf-8'))
compact=json.dumps(data,ensure_ascii=False,separators=(',',':')).replace('<','\\u003c')
template=(root/'template.html').read_text(encoding='utf-8')
assert template.count('__CATALOG_JSON__')==1
(root/'index.html').write_text(template.replace('__CATALOG_JSON__',compact),encoding='utf-8')
print('Built index.html:',len(data['rows']),'catalog records;',len(data['automations']),'automation examples')
