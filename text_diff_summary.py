import argparse, difflib
def summarize(a_text,b_text):
    a=a_text.splitlines(); b=b_text.splitlines()
    sm=difflib.SequenceMatcher(None,a,b)
    added=sum(max(0,j2-j1) for tag,i1,i2,j1,j2 in sm.get_opcodes() if tag in ("insert","replace"))
    removed=sum(max(0,i2-i1) for tag,i1,i2,j1,j2 in sm.get_opcodes() if tag in ("delete","replace"))
    return dict(lines_a=len(a),lines_b=len(b),added=added,removed=removed,
                similarity=round(sm.ratio()*100,1))
def main(argv=None):
    p=argparse.ArgumentParser(description="Text diff summary")
    p.add_argument("a"); p.add_argument("b"); p.add_argument("--diff",action="store_true")
    args=p.parse_args(argv)
    a=open(args.a,encoding="utf-8").read(); b=open(args.b,encoding="utf-8").read()
    s=summarize(a,b)
    print(f"A: {s['lines_a']} lines  B: {s['lines_b']} lines  +{s['added']} -{s['removed']}  similarity {s['similarity']}%")
    if args.diff:
        print("\n".join(difflib.unified_diff(a.splitlines(),b.splitlines(),lineterm="")))
    return 0
if __name__=="__main__": raise SystemExit(main())
