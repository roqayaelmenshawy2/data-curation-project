"""Summarize injury involvement among reported crashes with known injury totals."""
from pathlib import Path
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

out = Path('output')
df = pd.read_csv(out / 'Traffic_Crashes_Integrated_Mar_Oct_2026.csv', low_memory=False)
df = df.dropna(subset=['INJURIES_TOTAL']).copy()
df['INJURY'] = df['INJURIES_TOTAL'] > 0
df['DRIVER_AGE_GROUP'] = pd.cut(df['AVERAGE_DRIVER_AGE'], bins=[0,18,25,35,45,55,65,float('inf')], right=False, labels=['Under 18','18–24','25–34','35–44','45–54','55–64','65+'])
pd.DataFrame({'known_outcomes':[len(df)], 'injury_crashes':[df.INJURY.sum()], 'injury_percent':[100*df.INJURY.mean()]}).to_csv(out / 'injury_summary.csv', index=False)
groups = {'road_surface':'ROADWAY_SURFACE_COND','weather':'WEATHER_CONDITION','lighting':'LIGHTING_CONDITION','vehicle_type':'MOST_COMMON_VEHICLE_TYPE','driver_age':'DRIVER_AGE_GROUP','driver_action':'MOST_COMMON_DRIVER_ACTION'}
for name, column in groups.items():
    table = df.groupby(column, observed=True)['INJURY'].agg(crashes='size', injury_crashes='sum')
    table['injury_percent'] = 100*table.injury_crashes/table.crashes
    table = table.sort_values('injury_percent', ascending=False)
    table.to_csv(out / f'{name}.csv')
    ax = table['injury_percent'].sort_values().plot.barh(figsize=(9,max(3,len(table)*0.3)), color='#326778')
    ax.set_xlabel('Reported crashes with at least one injury (%)')
    ax.set_ylabel('')
    ax.set_title(name.replace('_',' ').title())
    ax.figure.tight_layout()
    ax.figure.savefig(out / f'{name}.png', dpi=150)
    plt.close(ax.figure)
