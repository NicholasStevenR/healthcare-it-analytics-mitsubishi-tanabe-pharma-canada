"""Mitsubishi Tanabe Pharma Canada - Project 1: Radicava (edaravone IV) - Amyotrophic Lateral Sclerosis (ALS) | Seed 388"""
import numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt, os
rng=np.random.default_rng(388); n_pts=24; months=np.arange(1,n_pts+1)
BLUE="#1F4E79"; ORANGE="#E36C09"; TEAL="#00B0A8"; RED="#C00000"; LGREY="#F2F2F2"
xbar=84.2; scale=10
data_xmr=rng.normal(xbar,scale*0.45,n_pts); data_xmr=np.clip(data_xmr,xbar-scale*0.8,xbar+scale*0.8)
data_xmr[3]=114.2; data_xmr[12]=54.2; data_xmr[20]=114.8
mr=np.abs(np.diff(data_xmr)); mr_bar=np.mean(mr); ucl_xmr=xbar+3*(mr_bar/1.128); lcl_xmr=xbar-3*(mr_bar/1.128)
pbar=0.724; n=100
data_p=rng.normal(pbar,0.04,n_pts); data_p=np.clip(data_p,0.55,0.90)
data_p[4]=0.614; data_p[13]=0.844; data_p[21]=0.624
ucl_p=pbar+3*np.sqrt(pbar*(1-pbar)/n); lcl_p=max(0,pbar-3*np.sqrt(pbar*(1-pbar)/n))
fig,axes=plt.subplots(1,2,figsize=(11.5,4)); fig.patch.set_facecolor(LGREY)
for ax,data,cl,ucl,lcl,ttl,yl in [
    (axes[0],data_xmr,xbar,ucl_xmr,lcl_xmr,"XmR Chart: Radicava ALSFRS-R Score Trajectory (ALS)","ALSFRS-R Index"),
    (axes[1],data_p,pbar,ucl_p,lcl_p,"p-Chart: Edaravone Functional Decline Rate (ALS)","Proportion with Slowed Decline")]:
    ax.set_facecolor(LGREY); ooc=[i for i,v in enumerate(data) if v>ucl or v<lcl]; ic=[i for i in range(len(data)) if i not in ooc]
    ax.plot(months,data,color=BLUE,linewidth=1.5,zorder=2)
    ax.scatter([months[i] for i in ic],[data[i] for i in ic],color=TEAL,s=40,zorder=3)
    ax.scatter([months[i] for i in ooc],[data[i] for i in ooc],color=RED,s=60,zorder=4,marker='D')
    ax.axhline(cl,color=ORANGE,linewidth=1.8); ax.axhline(ucl,color=RED,linewidth=1.2,linestyle='--'); ax.axhline(lcl,color=RED,linewidth=1.2,linestyle='--')
    ax.set_title(ttl,fontsize=10,fontweight='bold',color=BLUE,pad=6); ax.set_xlabel("Month",fontsize=9); ax.set_ylabel(yl,fontsize=9)
    ax.tick_params(labelsize=8); ax.set_xlim(0,25)
    for sp in ax.spines.values(): sp.set_edgecolor('#CCCCCC')
plt.tight_layout(pad=1.2); plt.savefig(os.path.join(os.path.dirname(__file__),"chart_p1.png"),dpi=150,bbox_inches='tight'); plt.close()
