"""Daily lake level summaries."""
from datetime import date, timedelta
def _parse(r): return [(date.fromisoformat(d),float(v)) for d,v in r]
def daily_changes(readings):
    r=sorted(_parse(readings)); return [(r[i][0].isoformat(), round(r[i][1]-r[i-1][1],3)) for i in range(1,len(r))]
def missing_days(readings):
    r=sorted(_parse(readings)); have={d for d,_ in r}; out=[]; d=r[0][0]
    while d<=r[-1][0]:
        if d not in have: out.append(d.isoformat())
        d+=timedelta(days=1)
    return out
def summarize(readings):
    r=sorted(_parse(readings)); vals=[v for _,v in r]
    return {"start":r[0][0].isoformat(),"end":r[-1][0].isoformat(),"days":len(r),"first_m":vals[0],"last_m":vals[-1],"change_m":round(vals[-1]-vals[0],3),"mean_m":round(sum(vals)/len(vals),3),"min_m":min(vals),"max_m":max(vals),"missing_days":missing_days(readings)}
def format_report(readings, name="Lake"):
    s=summarize(readings)
    return f"{name} level {s['start']} to {s['end']}: {s['first_m']:.2f} m -> {s['last_m']:.2f} m (change {s['change_m']:+.3f} m, mean {s['mean_m']:.3f} m)"
