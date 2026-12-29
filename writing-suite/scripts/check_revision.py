"""Compare two local drafts for changes in quantities, qualifiers, citations, formulas and selected terms. This tool cannot verify facts or assess authorship."""
from argparse import ArgumentParser
from bisect import bisect_right
from collections import Counter
from difflib import SequenceMatcher
import json
from pathlib import Path
import re

UNITS = r'(?:个百分点|百分点|个基点|基点|万元|亿元|万|亿|元|厘米|毫米|千米|平方米|毫秒|小时|分钟|秒|天|年|月|日|公斤|千克|千瓦|米|例|组|次|人|项|份|名|°[CF]|[％%‰℃°]|(?:km/h|m/s|mm|cm|km|kg|mg|ng|μm|µm|ms|min|h|s|m|g|Hz|kHz|MHz|mL|L|K|W|N|Pa|kPa|MPa|eV|V|USD|CNY|bps|pp)(?:[²³]|\^[23])?(?![A-Za-z]))'
NUMBER = r'(?:[0-9]{1,3}(?:,[0-9]{3})+|[0-9]+)(?:\.[0-9]+)?|\.[0-9]+'
RULES = {
    'citation': r'\\(?:[a-zA-Z]*cite[a-zA-Z]*|eqref|ref|autoref|label|cref)\*?(?:\[[^\]\n]*\]){0,2}\{[^{}\n]+\}|\[(?:\d+(?:[\s,–-]+\d+)*|@[^\]\n]+)\]|\b10\.\d{4,9}/[-._;()/:A-Za-z0-9]+(?<![.;])',
    'formula': r'(?<!\\)\$\$[\s\S]{1,8192}?\$\$|\\\([\s\S]{1,4096}?\\\)|\\\[[\s\S]{1,8192}?\\\]|(?<![\\$])\$(?![\s$])[^\n$]{1,2048}?(?<!\s)\$(?![\d$])',
    'quantity': r'(?:(?:[<>≤≥≈=±][ \t]*)?[+−-]?|[¥￥$€£])(?:'+NUMBER+r')(?:[eE][+−-]?\d+)?(?:[ \t]*'+UNITS+r')?',
    'qualification': r'(?i:(?<![a-z])(?:no|not|never|only|except|must|should|may|might|could|cannot|possibly|suggests?|causes?|associated with|at least|at most|up to)(?![a-z]))|不能排除|未发现|没有|不一定|不超过|不少于|未必|仅限|可能|提示|表明|证明|相关|导致|提高|降低|增长|下降|减少|增加|至少|至多|最多|必须|不得|仅|只|无|未|不',
}
RULES={k:re.compile(v) for k,v in RULES.items()}


def collect(text, terms):
    result={}
    starts=[0]+[m.end() for m in re.finditer('\n',text)]
    for name,regex in [*RULES.items(),*(('term:'+term,re.compile(re.escape(term))) for term in dict.fromkeys(terms))]:
        hits=[]
        for m in regex.finditer(text):
            value=m[0].strip()
            if name=='quantity':
                value=re.sub(r'[ \t]+','',value).replace('−','-').replace('％','%')
            hits.append((value,bisect_right(starts,m.start())))
        result[name]=hits
    return result


def changes(old,new,terms=()):
    a,b=collect(old,terms),collect(new,terms)
    for name in a:
        x=[v for v,n in a[name]]
        y=[v for v,n in b[name]]
        if x==y:
            continue
        def show(seq,lo,hi):
            return [{'text':v,'line':n} for v,n in seq[lo:hi]]
        if Counter(x)==Counter(y):
            pos=next(i for i,v in enumerate(x) if v!=y[i])
            yield dict(kind=name,change='reordered',before=show(a[name],pos,pos+3),after=show(b[name],pos,pos+3))
            continue
        for op,i,j,k,l in SequenceMatcher(None,x,y,autojunk=max(len(x),len(y))>1500).get_opcodes():
            if op!='equal':
                yield dict(kind=name,change=op,before=show(a[name],i,j),after=show(b[name],k,l))


def read_file(path):
    p=path.expanduser().resolve(strict=True)
    if (not p.is_file() or p.suffix.lower() not in {'.md','.markdown','.tex','.txt','.rst','.csv','.bib'}
            or '.ssh' in p.parts or p.name.lower().startswith('.env')):
        raise ValueError('Choose a supported plain-text draft you have permission to read.')
    s=p.read_text(encoding='utf-8-sig')
    if '\0' in s:
        raise ValueError('The input contains binary data.')
    return s


def main():
    ap=ArgumentParser(description=__doc__, epilog=(
        'Supported UTF-8 files include .md, .markdown, .tex, .txt, .rst, .csv and .bib. '
        'Exit codes are 0 for no tracked changes, 1 for possible differences and 2 for input or usage errors.'
    ))
    ap.add_argument('original',type=Path,help='Path to the original draft.')
    ap.add_argument('revision',type=Path,help='Path to the revised draft.')
    ap.add_argument('--term',action='append',default=[],
                    help='Track an exact, case-sensitive term. Repeat for more terms.')
    ap.add_argument('--json',action='store_true',help='Write the comparison as JSON.')
    args=ap.parse_args()
    if any(not term.strip() for term in args.term):
        ap.error('--term requires a nonblank value.')
    try:
        rows=list(changes(read_file(args.original),read_file(args.revision),args.term))
    except (OSError,ValueError) as ex:
        ap.error(str(ex))
    note=('This check compares text only. Verify what each number refers to, '
          'how strong each claim is and what each citation supports.')
    if args.json:
        print(json.dumps(dict(changes=rows,limit=note),ensure_ascii=False,indent=2))
    else:
        def display(items):
            return ', '.join('L'+str(t['line'])+' '+repr(t['text']) for t in items) or '∅'
        print(f'Found {len(rows)} possible difference{"s" if len(rows) != 1 else ""}. {note}')
        for r in rows:
            print(r['kind'],r['change'],display(r['before']),'→',display(r['after']))
    return int(bool(rows))


if __name__=='__main__':
    raise SystemExit(main())
