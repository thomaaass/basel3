"""Reconstruct published arithmetic; no confidential regressions are replicated."""
from pathlib import Path
import csv
import json
import math
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
for folder in ('figures', 'tables'):
    (ROOT / folder).mkdir(exist_ok=True)

# Lee, Lee & Paluszynski (2024), published Table 5, p. 3074.
# Before and After (GE), not partial equilibrium or GE-CF columns.
bank0, nonbank0, bank1, nonbank1 = 910.54, 677.34, 723.22, 846.90
total0 = bank0 + nonbank0
lost = bank0 - bank1
replacement = nonbank1 - nonbank0
lee = dict(bank_before=bank0, nonbank_before=nonbank0,
           bank_after=bank1, nonbank_after=nonbank1,
           total_before=total0, total_after=bank1+nonbank1,
           bank_change_pct=100*(bank1/bank0-1),
           nonbank_change_pct=100*(nonbank1/nonbank0-1),
           total_change_pct=100*((bank1+nonbank1)/total0-1),
           replacement_pct=100*replacement/lost,
           bank_change_total_units=-100*lost/total0,
           replacement_total_units=100*replacement/total0)
# Corbae & D'Erasmo (2021), Philadelphia WP21-24, Table 11, p.38:
# baseline imperfect-competition share 53.40%; long-run bank -8.90%, total -0.27%.
bank_share, bank_change, total_change = .534, -.089, -.0027
bank_delta = bank_share * bank_change
nonbank_delta = total_change-bank_delta
corbae = dict(baseline_bank_share=bank_share, bank_change_pct=100*bank_change,
              total_change_pct=100*total_change,
              bank_change_total_units=100*bank_delta,
              replacement_total_units=100*nonbank_delta,
              replacement_pct=100*nonbank_delta/(-bank_delta))
# CET1, year five; coefficient per pp of -initial capital ratio.
bcbs = []
for label, coefficient, se, banks, locator in [
    ('National proposal', .0028, .0136, 196, 'Main Table 10, p.49'),
    ('Global announcement', -.0677, .0192, 192, 'Annex Table A19.1, p.36'),
    ('National proposal, joint ratios', -.0184, .0092, 150, 'Annex Table A19.2, p.37')]:
    bcbs.append(dict(specification=label, coefficient=coefficient, standard_error=se,
                     banks=banks, lower95=coefficient-1.96*se,
                     upper95=coefficient+1.96*se, source=locator))

results = dict(lee=lee, corbae=corbae, bcbs=bcbs,
               gropp_log_to_percent=100*math.expm1(-.17),
               elasticity_break_even=1/1.3)
(ROOT/'analysis/results.json').write_text(json.dumps(results, indent=2)+'\n')
with (ROOT/'tables/model_accounting.csv').open('w') as f:
    fields = ['study','bank_change_pct','total_change_pct','replacement_pct',
              'bank_change_total_units','replacement_total_units']
    writer=csv.DictWriter(f,fieldnames=fields);writer.writeheader()
    for name,result in [('Lee et al. (2024), Table 5',lee),
                        ("Corbae and D’Erasmo (2021), WP Table 11",corbae)]:
        writer.writerow(dict(study=name,**{k:result[k] for k in fields[1:]}))
with (ROOT/'tables/bcbs_audit.csv').open('w') as f:
    writer=csv.DictWriter(f,fieldnames=bcbs[0].keys());writer.writeheader();writer.writerows(bcbs)

plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,
                     'axes.spines.top':False,'axes.spines.right':False,
                     'axes.spines.left':False,'svg.fonttype':'none'})
for stem,rows,cols,size in [('substitution_models',1,2,(10.3,4.3)),
                            ('substitution_models_mobile',2,1,(5.2,7.3))]:
    fig,axes=plt.subplots(rows,cols,figsize=size,sharey=True)
    for ax,label,r in zip(axes,['Korea: Lee et al. (2024)',
                               'United States: Corbae & D’Erasmo (2021)'],[lee,corbae]):
        values=[r['bank_change_total_units'],r['replacement_total_units'],r['total_change_pct']]
        ax.bar(range(3),values,color=['#965349','#568079','#405b76'],width=.62)
        ax.axhline(0,color='#888',linewidth=.7)
        ax.set_xticks(range(3),['Bank credit','Other credit','Total credit'])
        ax.set_title(label,fontsize=11,pad=16)
        ax.grid(axis='y',alpha=.16);ax.set_axisbelow(True)
        for i,v in enumerate(values):
            ax.text(i,v+(.35 if v>=0 else -.35),f'{v:+.2f}',ha='center',
                    va='bottom' if v>=0 else 'top',fontsize=10)
        ax.set_ylim(-14,13)
    axes[0].set_ylabel('Change, with pre-reform total credit = 100')
    if rows==1:
        title='Model results: most lost bank credit is replaced'
        note='Long-run model counterfactuals, not causal estimates of realised aggregate lending.'
    else:
        title='Model results: most lost\nbank credit is replaced'
        note='Long-run model counterfactuals, not empirical estimates.'
        axes[1].set_ylabel('Change, with pre-reform total credit = 100')
    fig.suptitle(title,fontsize=14,y=1.00)
    fig.text(.5,.015,note,ha='center',fontsize=9,color='#555')
    fig.tight_layout(rect=[0,.06,1,.96])
    for ext in ['pdf','svg','png']:
        fig.savefig(ROOT/f'figures/{stem}.{ext}',dpi=180,bbox_inches='tight')
    plt.close(fig)

# Accounting invariants catch inconsistent units or mistaken source columns.
assert abs(lee['bank_change_total_units']+lee['replacement_total_units']-lee['total_change_pct'])<1e-10
assert abs(corbae['bank_change_total_units']+corbae['replacement_total_units']-corbae['total_change_pct'])<1e-10
assert round(lee['total_change_pct'],2)==-1.12
assert round(lee['replacement_pct'],1)==90.5
assert round(corbae['replacement_pct'],1)==94.3
print(json.dumps({'lee_total_pct':lee['total_change_pct'],
                  'lee_replacement_pct':lee['replacement_pct'],
                  'corbae_replacement_pct':corbae['replacement_pct']},indent=2))
