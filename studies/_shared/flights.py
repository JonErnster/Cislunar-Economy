"""US airline on-time records for 2024 (Bureau of Transportation Statistics). One compact array file, made one time."""
import csv, io, os, zipfile
import numpy as np

RAW = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "_data")
COL = ["Reporting_Airline", "Tail_Number", "Origin", "Dest"]
NUM = ["CRSDepTime", "CRSArrTime", "DepDelay", "ArrDelay", "Cancelled", "Diverted", "TaxiOut", "LateAircraftDelay", "CarrierDelay", "WeatherDelay", "NASDelay", "SecurityDelay", "CRSElapsedTime", "Distance"]


def flights():
    p = os.path.join(RAW, "bts", "flights.npz")
    if not os.path.exists(p):
        d = {k: [] for k in ["day"] + COL + NUM}
        for m in range(1, 13):
            z = zipfile.ZipFile(os.path.join(RAW, "bts", f"2024_{m:02d}.zip")); n = [x for x in z.namelist() if x.endswith(".csv")][0]
            for r in csv.DictReader(io.TextIOWrapper(z.open(n), "latin-1")):
                d["day"].append(r["FlightDate"])
                for k in COL: d[k].append(r[k])
                for k in NUM: d[k].append(float(r[k]) if r[k] else np.nan)
        np.savez_compressed(p, day=np.array(d["day"], "datetime64[D]"), **{k: np.array(d[k], "U6") for k in COL}, **{k: np.array(d[k], np.float32) for k in NUM})
    z = np.load(p); return {k: z[k] for k in z.files}
