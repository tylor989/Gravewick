import re,sys
s=open('v9.html').read()
def r(a,b,n=1):
    global s
    if s.count(a)!=n: raise SystemExit(f'COUNT {s.count(a)} want {n}: {a[:140]}')
    s=s.replace(a,b)
