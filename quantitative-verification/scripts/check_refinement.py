"""Inspect a scalar quantity on a constant-ratio refinement sequence."""
import argparse
import json
import math


def assess(values, ratio=2., resolution=0.):
    if len(values)<3 or not all(math.isfinite(x) for x in values):
        raise ValueError('Provide at least three finite values, ordered coarse to fine.')
    if not math.isfinite(ratio) or ratio<=1 or not math.isfinite(resolution) or resolution<0:
        raise ValueError('The refinement ratio must exceed one and resolution must be nonnegative.')
    rows=[]
    for start,(a,b,c) in enumerate(zip(values,values[1:],values[2:]),1):
        d1,d2=b-a,c-b
        if not all(map(math.isfinite,(d1,d2))):
            raise ValueError('Difference overflow. Rescale first.')
        row={'window':start,'changes':[d1,d2]}
        # Two values rounded to the same precision can differ by one whole step.
        # Subtraction of rounded decimal inputs can exceed one step by a few bits.
        floor = resolution + max(math.ulp(a), math.ulp(b), math.ulp(c))
        if min(abs(d1),abs(d2))<=floor:
            row['signal']='unresolved'
        elif (d1<0)!=(d2<0):
            row['signal']='reversal'
        elif abs(d2)>=abs(d1):
            row['signal']='not_shrinking'
        else:
            rel=(abs(d1)-abs(d2))/abs(d2)
            if not math.isfinite(rel) or rel==0:
                raise ValueError('Ill-scaled changes. Inspect the raw sequence.')
            p=math.log1p(rel)/math.log(ratio)
            estimate=c+d2/rel
            if not math.isfinite(estimate):
                raise ValueError('Non-finite extrapolation. Check scales.')
            row.update(signal='shrinking',observed_order=p,conditional_limit=estimate)
        rows.append(row)
    return rows


def main():
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('values',nargs='+',type=float)
    cli.add_argument('--ratio',type=float,default=2.,help='constant h_old / h_new, default 2')
    cli.add_argument('--resolution',type=float,default=0.,help='rounding step for reported values')
    args=cli.parse_args()
    try:
        results=assess(args.values,args.ratio,args.resolution)
    except ValueError as exc:
        cli.error(str(exc))
    print(json.dumps({'ratio':args.ratio,'values':args.values,'resolution':args.resolution,'windows':results,
                      'limit':'Estimates assume a single leading power on a common refinement sequence. No error bound or convergence certificate.'},
                     indent=2,allow_nan=False))


if __name__=='__main__':
    main()
