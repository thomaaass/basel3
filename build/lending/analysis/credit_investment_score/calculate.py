"""Exploratory country correlations using the repository's stored period averages.

Run from basel3_lending with:
  .venv/bin/python analysis/credit_investment_score/calculate.py

Six countries have all three variables. Each country receives equal weight.
The sum is a descriptive score, not a financing or investment accounting total.
"""
from pathlib import Path
import hashlib
import json
import shutil
import numpy as np
import pandas as pd
from scipy.stats import pearsonr, spearmanr
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
STUDY = HERE.parents[1]
SOURCE = STUDY.parent / 'data/credit_investment_output.csv'
shutil.copy2(SOURCE, HERE / 'input_snapshot.csv')
raw = pd.read_csv(HERE / 'input_snapshot.csv')
wide = raw.pivot(index=['window', 'country'], columns='measure', values='value')
assert wide.notna().all().all()
wide['combined_score'] = wide['firm_credit'] + wide['investment']
periods = ['1995-2007', '2007-2013', '2013-2019']
samples = {p: wide.loc[p].copy() for p in periods}
samples['Change: 2013-2019 minus 1995-2007'] = samples['2013-2019'] - samples['1995-2007']
correlations, omissions, observations = [], [], []
for label, data in samples.items():
    data = data.copy()
    # Optional scaling sensitivity: sum of within-sample standardised components.
    data['standardised_score'] = sum((data[k]-data[k].mean()) / data[k].std(ddof=1)
                                     for k in ['firm_credit','investment'])
    saved = data.reset_index(); saved.insert(0, 'comparison', label)
    observations.append(saved)
    for measure in ['firm_credit', 'investment', 'combined_score', 'standardised_score']:
        x, y = data[measure], data['output_per_hour']
        correlations.append(dict(comparison=label, measure=measure, countries=len(data),
                                 pearson_r=float(pearsonr(x,y).statistic),
                                 spearman_r=float(spearmanr(x,y).statistic)))
        for country in data.index:
            keep = data.index != country
            omissions.append(dict(comparison=label, measure=measure, omitted=country,
                                  countries=int(keep.sum()),
                                  pearson_r=float(pearsonr(x[keep],y[keep]).statistic)))
pd.DataFrame(correlations).to_csv(HERE/'correlations.csv',index=False)
pd.DataFrame(omissions).to_csv(HERE/'leave_one_out.csv',index=False)
pd.concat(observations).to_csv(HERE/'observations.csv',index=False)

plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,
                     'axes.spines.top':False,'axes.spines.right':False})
fig,axes=plt.subplots(1,2,figsize=(11.2,4.9))
for ax,period,title in zip(axes,[periods[-1],list(samples)[-1]],
                          ['Growth in 2013–19','Change in growth: 2013–19 minus 1995–2007']):
    d=samples[period]; x=d.combined_score; y=d.output_per_hour
    ax.scatter(x,y,s=45,color='#336699',zorder=3)
    slope,intercept=np.polyfit(x,y,1)
    grid=np.linspace(x.min(),x.max(),100)
    ax.plot(grid,intercept+slope*grid,color='#777',linewidth=1)
    for country in d.index:
        name={'United Kingdom':'UK','United States':'US'}.get(country,country)
        dx,dy=(5,6)
        if country=='United Kingdom' and period!=periods[-1]: dx,dy=(5,-14)
        ax.annotate(name,(x[country],y[country]),xytext=(dx,dy),textcoords='offset points',fontsize=10)
    ax.set_title(title,fontsize=11,pad=12)
    ax.set_xlabel('Credit growth + investment growth' if period==periods[-1]
                  else 'Change in (credit growth + investment growth)')
    ax.set_ylabel('Productivity growth' if period==periods[-1]
                  else 'Change in productivity growth')
    ax.text(.04,.96,f'Pearson r = {pearsonr(x,y).statistic:.2f}; n = 6',
            transform=ax.transAxes,va='top',fontsize=10)
    ax.margins(x=.15,y=.22);ax.grid(alpha=.16);ax.set_axisbelow(True)
fig.suptitle('A positive post-period correlation does not explain the slowdown',fontsize=14)
fig.text(.5,.025,'Mean annual log growth in percentage points; equal country weights. Descriptive correlations, not causal effects.',
         ha='center',fontsize=9,color='#555')
fig.tight_layout(rect=[0,.065,1,.94])
for ext in ['png','pdf','svg']:
    fig.savefig(HERE/f'correlations.{ext}',dpi=180,bbox_inches='tight')
plt.close(fig)

metadata=dict(source=str(SOURCE),sha256=hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
              source_pull_dates=sorted(raw.pulled.unique()),countries=sorted(wide.index.get_level_values('country').unique()),
              definition='Pearson cross-country correlation of output-per-hour growth with firm-credit growth plus investment growth; period averages, not annual observations.',
              limits=['Six selected countries; equal weights; no causal interpretation or pooled repeated-country inference.',
                      'Credit is all-lender NFC debt, CPI-deflated. Investment is OECD total investment volume less housing volume; includes government and approximate chain-volume subtraction.',
                      'Raw sum imposes equal coefficients; differing variances can give one component greater influence. Standardised-score results are a scaling sensitivity.',
                      'Post-period growth and before/after changes answer different questions. All three existing periods are reported.',
                      'These calculations use existing derived data; they do not re-audit the original downloads or estimate a Basel III effect.'])
(HERE/'method.json').write_text(json.dumps(metadata,indent=2)+'\n')
print(pd.DataFrame(correlations).round(4).to_string(index=False))
