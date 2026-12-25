import os, sys, time, warnings, numpy as np, pandas as pd
warnings.filterwarnings("ignore")
c=os.environ["CS_WORKDIR"]+"/.cache/"
sys.path[:0]=["/home/claude/jborevitz/DAESIM/src", c+"treecopy"]
cells=pd.read_csv(c+"cells.csv")
fz=dict(np.load(c+"forcing_hourly_2026.npz")); dall=pd.to_datetime(fz["dates"],unit="D")
F=dict(np.load(c+"filter_daily_2026.npz")); dfl=pd.to_datetime(F["dates"],unit="D")
start=pd.Timestamp("2017-03-01")
ia=np.where(dall>=start)[0]; ib=np.where(dfl>=start)[0]
FS1=F["in_S1"][ib]
def esat(T): return 6.108*np.exp(17.27*T/(T+237.3))
def job(args):
    j, scen = args
    from daesim_treecell_ic import TreeModel, TreeParams
    row=cells.iloc[j]; dz=row.elev-861.1
    tmax=fz["max_temp"][ia]-0.0065*dz; tmin=fz["min_temp"][ia]-0.0065*dz
    vp=np.minimum(fz["vp"][ia], esat(tmin))
    rain=fz["daily_rain"][ia] if scen=="S0" else FS1[:,j]
    w=pd.DataFrame({"date":dall[ia],"rain":rain,"tmax":tmax,"tmin":tmin,"srad":fz["radiation"][ia],"vp":vp})
    mdl=TreeModel(float(row.lat), float(row.lon), float(row.elev), TreeParams())
    # S0: the model's own canopy interception (0.2 mm per LAI). S1: the existing canopy and litter are taken
    # out upstream, so the young tree's own interception acts only on the open share of the cell.
    mdl.ic_per_lai = 0.2 if scen=="S0" else 0.2*(1-float(row.tree))
    t=time.time(); out=mdl.run(w); out["secs"]=time.time()-t
    out.to_csv(c+"runs2026/%02d_%s.csv" % (j, scen), index=False)
    return j, scen, float(out.H.iloc[-1]), float(out.D.iloc[-1]), float(out.w_err.abs().max()), float(out.c_err.abs().max())
