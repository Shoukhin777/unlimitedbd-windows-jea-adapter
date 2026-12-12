# Created and owned by Shoukhin.
import json,re,math
from pathlib import Path
def ident(x):
    if not isinstance(x,str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,63}",x):raise ValueError("invalid identifier")
    return x
def num(x,lo=0,hi=10**12):
    if type(x) is not int or not lo<=x<=hi:raise ValueError("invalid integer")
    return x
def text(x,limit=2000):
    if not isinstance(x,str) or not x.strip() or len(x)>limit or "\x00" in x:raise ValueError("invalid text")
    return x
def rows(x,limit=1000):
    if not isinstance(x,list) or len(x)>limit:raise ValueError("invalid list")
    return x
def service(s):
    if not isinstance(s,str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,79}",s):raise ValueError("invalid service name")
    return s
def run(d):
    allowed=[service(x) for x in rows(d["allowed_services"],64)]
    if not allowed or len({x.casefold() for x in allowed})!=len(allowed):raise ValueError("invalid allowlist")
    s=service(d["requested_service"])
    if s.casefold() not in {x.casefold() for x in allowed}:raise ValueError("not allowlisted")
    canonical=next(x for x in allowed if x.casefold()==s.casefold())
    values=", ".join("'"+x+"'" for x in sorted(allowed))
    role="@{\n    VisibleCmdlets = @(@{ Name = 'Get-Service'; Parameters = @(@{ Name = 'Name'; ValidateSet = @("+values+") }) })\n}\n"
    return {"request":{"cmdlet":"Get-Service","parameters":{"Name":canonical}},"role_capability_psrc":role}
