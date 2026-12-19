"""Compare local JSON results without printing customer values."""
import json
import sys


def matches(a, b):
    if type(a) in (int,float) and type(b) in (int,float):
        return a == b
    if type(a) is not type(b):
        return False
    if isinstance(a,dict):
        return a.keys()==b.keys() and all(matches(a[k],b[k]) for k in a)
    if isinstance(a,list):
        return len(a)==len(b) and all(matches(x,y) for x,y in zip(a,b))
    return a==b


def unique(pairs):
    obj=dict(pairs)
    if len(obj)!=len(pairs):
        raise ValueError("duplicate key")
    return obj


def compare(raw):
    if len(raw)>1000000:
        raise ValueError("size")
    items=json.loads(raw,object_pairs_hook=unique)
    json.dumps(items,allow_nan=False)
    if not isinstance(items,list) or not 1<=len(items)<=1000:
        raise ValueError("count")
    failed=[]
    for i,item in enumerate(items,1):
        if not isinstance(item,dict) or set(item)!={"expected","actual"}:
            raise ValueError("schema")
        if not matches(item["expected"],item["actual"]):
            failed.append(i)
    return {"checked":len(items),"failed_rows":failed}


if __name__=="__main__":
    try:
        result=compare(sys.stdin.buffer.read(1000001))
    except (ValueError,RecursionError,OverflowError):
        print("Invalid input. Check schema, duplicate keys, nesting and size.",file=sys.stderr)
        sys.exit(2)
    print(json.dumps(result))
    sys.exit(int(bool(result["failed_rows"])))
