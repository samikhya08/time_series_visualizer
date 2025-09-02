import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
df=pd.read_csv('medical_examination.csv')
bmi=(df['weight']/(df['height']**2)*0.01)
df['overweight'] = bmi.apply(lambda x: 1 if x >= 25 else 0)
print(df)
df['cholesterol'] = df['cholesterol'].apply(lambda x : 0 if x==1 else 1 if x>1 else x)
df['gluc'] = df['gluc'].apply(lambda x : 0 if x<=1 else 1)
def draw_cat_plot(df):
    df_cat=pd.melt(df,id_vars=['cardio'],value_vars=['cholesterol', 'gluc', 'smoke', 'alco', 'active', 'overweight'])
    print(df_cat)
draw_cat_plot(df)
cat_plot = sns.catplot(
    data=df_cat,
    x='variable',
    y='total',
    hue='value',
    col='cardio',
    kind='bar')
cat_plot.fig
fig=cat_plot.fig
df_cat=pd.melt(df,id_vars=['cardio'],value_vars=['cholesterol', 'gluc', 'smoke', 'alco', 'active', 'overweight'])
df_cat = df_cat.groupby(['cardio', 'variable', 'value']).size().reset_index(name='total')
print(df_cat)
def draw_heat_map(df):
    df_heat = df[
        (df['ap_lo'] <= df['ap_hi'])&
        (df['height'] >= df['height'].quantile(0.025))&
        (df['height']<=df['height'].quantile(0.975))&
        (df['weight']>=df['weight'].quantile(0.025))&
        (df['weight']<=df['weight'].quantile(0.975))]
    return df_heat
;
df_heat=draw_heat_map(df)
draw_heat_map(df)
corr = df_heat.corr(numeric_only=True)
mask = np.triu(np.ones_like(corr, dtype=bool))
fig, ax = plt.subplots(figsize=(10, 8))
sns.heatmap(corr, mask=mask, annot=True, cmap='Blues', ax=ax)
plt.show()
