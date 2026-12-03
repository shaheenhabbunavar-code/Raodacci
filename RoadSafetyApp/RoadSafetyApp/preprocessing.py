from pathlib import Path
import pandas as pd
BASE=Path(__file__).parent
NAMES=['roadaccidents','emergencyresponse','pedestriansafety','transportsafety']
KEYS=['Accident_ID','Date','City','Location_ID']
def merge_data(files=None):
    frames=[]
    for i,n in enumerate(NAMES):
        d=pd.read_csv(files[i] if files else BASE/'data'/f'{n}_cleaned.csv')
        d['Date']=pd.to_datetime(d['Date'],format='%Y-%m-%d' if i==0 else '%d-%m-%Y')
        if d[KEYS].isna().any().any(): raise ValueError('Missing merge keys')
        frames.append(d)
    d=frames[0]
    for f in frames[1:]: d=d.merge(f,on=KEYS,how='left',validate='one_to_one')
    if d.isna().any().any() or not d.Accident_ID.is_unique or d.shape[1]!=37: raise ValueError('Merged data failed validation')
    return d
