"""Hourly surface filter for Avonside cells: canopy store, litter store with repellency valve,
grass-patch topsoil repellency, infiltration caps (S2) and grass run-on to trees (S3)."""
import sys, numpy as np
sys.path.insert(0, "/home/claude/jborevitz/pysoilwater")
from pysoilwater import LitterLayer, RepellencyModel
S_CAN=0.65; LIT_MASS=5.0; LIT_CAP=0.4; EVAP_CAN=0.457; EVAP_LIT=0.064

def run_filter(Hh, pet_tall, pet_short, f, ksat_c, sand, th_fc, th_wp, i0, i1):
    n=len(f); f=np.asarray(f,float); ksat_c=np.asarray(ksat_c,float)
    can=np.zeros(n)
    lit=LitterLayer(mass_t_ha=np.full(n,LIT_MASS), capacity_mm_per_t_ha=LIT_CAP, cover_fraction=np.ones(n), shield=0.6,
                    repellency=RepellencyModel(theta_lower=0.2, theta_upper=0.5, severity=np.clip(0.8*np.asarray(sand),0,1)))
    soilrep=RepellencyModel(theta_lower=0.18, theta_upper=0.23, severity=np.clip(0.15*np.asarray(sand),0,1))
    Wfc=np.asarray(th_fc)*300.0; Wwp=np.asarray(th_wp)*300.0; Wg=Wfc.copy()
    keys=["rain","can_int","lit_int","in_S1","in_S2","in_S3","ro_S2","ro_S3"]
    out={k:np.zeros((i1-i0,n)) for k in keys}
    for d in range(i0,i1):
        ec=EVAP_CAN*pet_tall[d]/24; el=EVAP_LIT*pet_short[d]/24; eg=pet_short[d]/24
        acc={k:np.zeros(n) for k in keys}
        for h in range(24):
            p=Hh[d,h]
            fill=np.minimum(p, S_CAN-can); can+=fill; thr=p-fill
            can-=np.minimum(ec, can)
            tf_, fac = lit.step(np.full(n,thr), evaporation_mm=np.full(n,el), sealing_susceptibility=0.0)
            cap_t=ksat_c*fac
            in_t2=np.minimum(tf_, cap_t); ro_t=tf_-in_t2
            facg=soilrep.step(Wg/300.0); cap_g=ksat_c*facg
            in_g2=np.minimum(p, cap_g); ro_g=p-in_g2
            Wg=np.clip(Wg+in_g2-eg*np.clip((Wg-Wwp)/(Wfc-Wwp),0,1), Wwp*0.5, Wfc)
            spare=np.maximum(cap_t-in_t2,0)
            runon=np.where(f>0, ro_g*(1-f)/np.maximum(f,1e-9), 0.0); taken=np.minimum(runon,spare)
            acc["rain"]+=p; acc["can_int"]+=f*fill; acc["lit_int"]+=f*(thr-tf_)
            acc["in_S1"]+=f*tf_+(1-f)*p
            acc["in_S2"]+=f*in_t2+(1-f)*in_g2
            acc["in_S3"]+=f*(in_t2+taken)+(1-f)*in_g2
            acc["ro_S2"]+=f*ro_t+(1-f)*ro_g
            acc["ro_S3"]+=f*ro_t+(1-f)*ro_g-f*taken
        for k in keys: out[k][d-i0]=acc[k]
    return out
