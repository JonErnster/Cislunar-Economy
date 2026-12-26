"""Download the public source files one time and record where each file came from.

python _shared/sources.py          get every file
python _shared/sources.py cbp      get one group
Files go to studies/_data, which is not in the repository. SOURCES.json holds the URL, date, size and SHA-256.
"""
import csv, datetime, hashlib, io, json, os, sys, time, urllib.parse, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "_data")
LOG = os.path.join(HERE, "SOURCES.json")


def get(url, body=None, tries=4):
    head = {"User-Agent": "Mozilla/5.0"}
    if body is not None:
        body = json.dumps(body).encode(); head["Content-Type"] = "application/json"
    for i in range(tries):
        try:
            return urllib.request.urlopen(urllib.request.Request(url, data=body, headers=head), timeout=300).read()
        except Exception:
            if i == tries - 1: raise
            time.sleep(5 * (i + 1))


def path(name): return os.path.join(DATA, name)


def keep(name, url, make=None):
    """Save one file if it is not there yet. make() builds the bytes when one URL is not sufficient."""
    p = path(name); os.makedirs(os.path.dirname(p), exist_ok=True)
    log = json.load(open(LOG, encoding="utf-8")) if os.path.exists(LOG) else {}
    if os.path.exists(p) and name in log: return p
    b = open(p, "rb").read() if os.path.exists(p) else (make() if make else get(url)); open(p, "wb").write(b)
    log[name] = {"url": url, "retrieved": datetime.date.today().isoformat(), "bytes": len(b), "sha256": hashlib.sha256(b).hexdigest()}
    json.dump(dict(sorted(log.items())), open(LOG, "w", encoding="utf-8", newline="\n"), indent=1)
    print(name, len(b), flush=True); return p


def soda(host, view, **q):
    """All rows of one Socrata query as CSV bytes."""
    base = f"https://{host}/resource/{view}.csv?"; out, off, n = [], 0, 50000
    while True:
        t = get(base + urllib.parse.urlencode({**{"$" + k: v for k, v in q.items()}, "$limit": n, "$offset": off})).decode("utf-8")
        r = list(csv.reader(io.StringIO(t))); out += r if off == 0 else r[1:]; off += n
        if len(r) - 1 < n: break
    s = io.StringIO(); csv.writer(s, lineterminator="\n").writerows(out); return s.getvalue().encode("utf-8")


NYC, NY = "data.cityofnewyork.us", "data.ny.gov"


def shop():
    keep("production.zip", "https://data.4tu.nl/file/67d71073-7ece-4455-9840-9d48ee480160/68a909ed-ea0c-4e30-841a-4bce336e8e8c")


def flights():
    for m in range(1, 13):
        keep(f"bts/2024_{m:02d}.zip", f"https://transtats.bts.gov/PREZIP/On_Time_Reporting_Carrier_On_Time_Performance_1987_present_2024_{m}.zip")


def fed():
    keep("g17.zip", "https://www.federalreserve.gov/releases/g17/data/FRB_g17_xml.zip")


def census():
    # The Census Bureau has no final table at this address for 2020 Q4 and 2023 Q4
    for y in range(2020, 2027):
        for q in range(1, 5):
            if (y, q) not in ((2020, 4), (2023, 4), (2026, 4)):
                keep(f"qpc/{y}q{q}.xlsx", f"https://www2.census.gov/programs-surveys/qpc/tables/{y}/{y}-qtr-table-final-q{q}.xlsx")


def tasks():
    # Apache Jira issues with a due date and logged hours. The person is a hash, so no name is in the file.
    u = "https://issues.apache.org/jira/rest/api/2/search"; jql = "duedate is not EMPTY AND timespent > 0 ORDER BY created ASC"

    def make():
        out, at = [["project", "person", "created", "due", "resolved", "estimate_s", "spent_s", "priority"]], 0
        while True:
            d = json.loads(get(u + "?" + urllib.parse.urlencode({"jql": jql, "startAt": at, "maxResults": 100, "fields": "project,assignee,created,duedate,resolutiondate,timeoriginalestimate,timespent,priority"})))
            for i in d["issues"]:
                f = i["fields"]; w = (f.get("assignee") or {}).get("name") or ""
                out.append([f["project"]["key"], hashlib.sha256(w.encode()).hexdigest()[:10] if w else "", f["created"][:19], f["duedate"], (f["resolutiondate"] or "")[:19], f.get("timeoriginalestimate") or "", f["timespent"], (f.get("priority") or {}).get("name", "")])
            at += len(d["issues"])
            if not d["issues"] or at >= d["total"]: break
        s = io.StringIO(); csv.writer(s, lineterminator="\n").writerows(out); return s.getvalue().encode()
    keep("jira_due.csv", u + "?jql=" + urllib.parse.quote(jql), make)


def requests():
    # Requests to the Parks department, one row each, no address. And counts by agency and type for all of 2024.
    for y in (2023, 2024):
        keep(f"nyc_311_parks_{y}.csv", f"https://{NYC}/resource/erm2-nwe9", lambda: soda(NYC, "erm2-nwe9", select="created_date,closed_date,complaint_type,descriptor,borough,open_data_channel_type as channel", where=f"agency='DPR' and created_date between '{y}-01-01T00:00:00' and '{y}-12-31T23:59:59'", order="created_date,unique_key"))
    keep("nyc_311_types_2024.csv", f"https://{NYC}/resource/erm2-nwe9", lambda: soda(NYC, "erm2-nwe9",
         select="agency,complaint_type,count(*) as n,count(closed_date) as closed,sum(date_diff_d(date_trunc_ymd(closed_date),date_trunc_ymd(created_date))) as days,sum(date_extract_hh(closed_date)*60+date_extract_mm(closed_date)-date_extract_hh(created_date)*60-date_extract_mm(created_date)) as minutes,sum(case(closed_date<created_date,1,true,0)) as bad",
         where="created_date between '2024-01-01T00:00:00' and '2024-12-31T23:59:59'", group="agency,complaint_type", order="agency,complaint_type"))
    for a, b in (("created_date", "in"), ("closed_date", "out")):
        keep(f"nyc_311_{b}.csv", f"https://{NYC}/resource/erm2-nwe9", lambda: soda(NYC, "erm2-nwe9", select=f"agency,date_trunc_ymd({a}) as d,count(*) as n", where=f"{a} between '2024-01-01T00:00:00' and '2024-12-31T23:59:59' and closed_date>=created_date", group="agency,d", order="agency,d"))


def stock():
    # Requests that were open at the start of 2024, and requests with no closing date
    keep("nyc_311_stock.csv", f"https://{NYC}/resource/erm2-nwe9", lambda: soda(NYC, "erm2-nwe9", select="agency,count(*) as n", where="created_date<'2024-01-01T00:00:00' and closed_date>='2024-01-01T00:00:00'", group="agency", order="agency"))


def crashes():
    # One row for each group: year, hour, borough, injury, and the factor of the first vehicle
    keep("nyc_crashes.csv", f"https://{NYC}/resource/h9gi-nx95", lambda: soda(NYC, "h9gi-nx95",
         select="date_extract_y(crash_date) as y,crash_time,borough,number_of_persons_injured>0 as injured,contributing_factor_vehicle_1 as f1,contributing_factor_vehicle_2 as f2,count(*) as n",
         where="crash_date between '2021-01-01T00:00:00' and '2025-12-31T23:59:59'", group="y,crash_time,borough,injured,f1,f2", order="y,crash_time,borough,injured,f1,f2"))


    keep("nyc_crash_months.csv", f"https://{NYC}/resource/h9gi-nx95", lambda: soda(NYC, "h9gi-nx95",
         select="date_trunc_ym(crash_date) as m,contributing_factor_vehicle_1 as f1,contributing_factor_vehicle_2 as f2,number_of_persons_injured>0 as injured,count(*) as n", where="crash_date between '2021-01-01T00:00:00' and '2026-11-30T23:59:59'", group="m,f1,f2,injured", order="m,f1,f2,injured"))


def capital():
    keep("nyc_capital.csv", f"https://{NYC}/resource/fb86-vt7u", lambda: soda(NYC, "fb86-vt7u", order=":id"))
    keep("nyc_capital_schedule.csv", f"https://{NYC}/resource/95tx-snak", lambda: soda(NYC, "95tx-snak", order=":id"))


def restaurants():
    keep("nyc_restaurants.csv", f"https://{NYC}/resource/43nn-pn8j", lambda: soda(NYC, "43nn-pn8j", select="camis,inspection_date,inspection_type,violation_code,violation_description,critical_flag,score", where="inspection_date>'2001-01-01'", order="camis,inspection_date,violation_code"))


def ems():
    keep("nyc_ems_2024.csv", f"https://{NYC}/resource/76xm-jjuj", lambda: soda(NYC, "76xm-jjuj",
         select="date_trunc_ymd(incident_datetime) as d,date_extract_hh(incident_datetime) as h,initial_severity_level_code as sev,count(*) as n,avg(dispatch_response_seconds_qy) as disp,sum(case(dispatch_response_seconds_qy>300,1,true,0)) as over5",
         where="incident_datetime between '2024-01-01T00:00:00' and '2024-12-31T23:59:59' and valid_dispatch_rspns_time_indc='Y'", group="d,h,sev", order="d,h,sev"))


def fda():
    keep("fda_510k.zip", "https://www.accessdata.fda.gov/premarket/ftparea/pmn96cur.zip")


def cbp():
    for site in ("A471", "A273", "A392", "A520", "A286", "A557"):
        def make(site=site):
            rows = []
            for m in range(1, 13):
                a = datetime.date(2024, m, 1); b = (datetime.date(2024 + m // 12, m % 12 + 1, 1) - datetime.timedelta(1))
                rows += json.loads(get("https://awt.cbp.gov/api/waitTime", {"Id": site, "FromDate": a.isoformat(), "ToDate": b.isoformat()}))["Items"]
            return json.dumps(rows).encode()
        keep(f"cbp/{site}_2024.json", "https://awt.cbp.gov/", make)


def voters():
    keep("social.csv", "https://raw.githubusercontent.com/kosukeimai/qss/master/CAUSALITY/social.csv")


def buses():
    keep("mta_speeds.csv", f"https://{NY}/resource/cudb-vcni", lambda: soda(NY, "cudb-vcni", order="month,route_id,day_type,trip_type,period"))
    keep("mta_cameras.csv", f"https://{NY}/resource/ki2b-sg5y", lambda: soda(NY, "ki2b-sg5y", order="implementation_date,route"))


def wafers():
    keep("secom.zip", "https://archive.ics.uci.edu/static/public/179/secom.zip")


def rules():
    # The service returns 1,000 versions at most, so each part comes in two pieces
    for t, p in ((14, 21), (14, 23), (14, 25), (14, 43), (14, 91), (14, 121), (29, 1910), (21, 820)):
        u = f"https://www.ecfr.gov/api/versioner/v1/versions/title-{t}.json?part={p}"

        def make():
            o = []
            for w in ("issue_date[lte]=2017-12-31", "issue_date[gte]=2018-01-01"):
                d = json.loads(get(u + "&" + w.replace("[", "%5B").replace("]", "%5D")))["content_versions"]; assert len(d) < 1000, (t, p); o += d
            return json.dumps({"content_versions": o}).encode()
        keep(f"ecfr/{t}_{p}.json", u, make)


def orbits():
    for f, extra in (("dro", ""), ("short", "&libr=4"), ("halo", "&libr=1&branch=S"), ("halo", "&libr=2&branch=S"), ("lyapunov", "&libr=1"), ("lyapunov", "&libr=2"), ("vertical", "&libr=1"), ("vertical", "&libr=2"), ("butterfly", "&branch=S")):
        keep("jpl/" + f + extra.replace("&", "_").replace("=", "") + ".json", f"https://ssd-api.jpl.nasa.gov/periodic_orbits.api?sys=earth-moon&family={f}{extra}")
    for name, body, a, b in (("artemis1", "-1023", "2022-11-16 12:00", "2022-12-11 16:00"), ("moon_artemis1", "301", "2022-11-16 12:00", "2022-12-11 16:00"), ("capstone", "-1176", "2022-11-15", "2023-05-15"), ("moon_capstone", "301", "2022-11-15", "2023-05-15")):
        u = "https://ssd.jpl.nasa.gov/api/horizons.api?" + urllib.parse.urlencode({"format": "text", "COMMAND": f"'{body}'", "OBJ_DATA": "'NO'", "MAKE_EPHEM": "'YES'", "EPHEM_TYPE": "'VECTORS'", "CENTER": "'500@399'", "START_TIME": f"'{a}'", "STOP_TIME": f"'{b}'", "STEP_SIZE": "'30m'", "VEC_TABLE": "'2'", "CSV_FORMAT": "'YES'"})
        keep(f"jpl/{name}.txt", u)


def brew():
    keep("brew_installs.json", "https://formulae.brew.sh/api/analytics/install/90d.json")
    keep("brew_requests.json", "https://formulae.brew.sh/api/analytics/install-on-request/90d.json")
    keep("brew_formulae.json", "https://formulae.brew.sh/api/formula.json")


def webcast():
    t = json.loads(get("https://api.github.com/repos/shahar603/Telemetry-Data/git/trees/master?recursive=1"))["tree"]
    for x in t:
        p = x["path"]
        if "/JSON/" in p and p.split("/")[-1] in ("stage1 raw.json", "stage2 raw.json", "analysed.json", "events.json"):
            keep("webcast/" + p.replace("/JSON/", "/"), "https://raw.githubusercontent.com/shahar603/Telemetry-Data/master/" + urllib.parse.quote(p))


def hadoop():
    import subprocess
    d = path("hadoop.git")
    if not os.path.exists(d): subprocess.run(["git", "clone", "-q", "--bare", "--filter=blob:none", "https://github.com/apache/hadoop.git", d], check=True)
    keep("hadoop_log.txt", "https://github.com/apache/hadoop", lambda: subprocess.run(["git", "--git-dir", d, "log", "--no-merges", "--no-renames", "--name-only", "--format=%x01%H%x02%ct%x02%s", "refs/heads/trunk"], capture_output=True, check=True).stdout)


def cran():
    def make():
        out, key = [], None
        while True:
            q = {"limit": 400, **({"start_key": json.dumps(key)} if key else {})}
            d = json.loads(get("https://crandb.r-pkg.org/-/allall?" + urllib.parse.urlencode(q)).decode("utf-8", "replace"), strict=False); names = list(d)
            for k in names:
                if k == key: continue
                x = d[k]; tl = x.get("timeline", {}); vs = []
                for v, m in x.get("versions", {}).items():
                    au = str(m.get("Authors@R") or m.get("Author") or ""); mt = str(m.get("Maintainer") or "")
                    vs.append([v, tl.get(v), hashlib.sha256(" ".join(sorted(mt.split("<")[0].lower().replace('"', "").split())).encode()).hexdigest()[:12],
                               max(au.count("person("), 1 + au.split("[")[0].count(",") + au.count(" and ")) if au else 0, bool(m.get("BugReports")), bool(m.get("URL")), "testthat" in str(m.get("Suggests", "")) or "tinytest" in str(m.get("Suggests", "")), sorted({q for f in ("Imports", "Depends", "LinkingTo") if isinstance(m.get(f), dict) for q in m[f]} - {"R"})])
                out.append([k, bool(x.get("archived")), tl.get("archived"), vs])
            if len(names) < 2 or names[-1] == key: break
            key = names[-1]; print(key, len(out), flush=True)
        return json.dumps(out).encode()
    keep("cran_history.json", "https://crandb.r-pkg.org/-/allall", make)


ALL = [shop, flights, fed, tasks, requests, stock, census, crashes, capital, restaurants, ems, fda, cbp, voters, buses, wafers, rules, orbits, brew, webcast, hadoop, cran]
if __name__ == "__main__":
    want = sys.argv[1:]
    for f in ALL:
        if want and f.__name__ not in want: continue
        try: f()
        except Exception as e: print("FAILED", f.__name__, repr(e)[:200], flush=True)
