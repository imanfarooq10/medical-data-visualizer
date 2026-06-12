import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np

# import data
df = pd.read_csv('medical_examination.csv')

# create 'overweight' column
df['overweight'] = 0
BMI = df['weight'] / ((df['height'] / 100) ** 2)
df.loc[BMI > 25, 'overweight'] = 1
df.loc[BMI <= 25, 'overweight'] = 0

# 3
df['cholesterol'] = (df['cholesterol']>1).astype(int)
df['gluc'] = (df['gluc']>1).astype(int)

# 4
def draw_cat_plot():
    # 5
    df_cat = pd.melt(df, value_vars=['cholesterol', 'gluc', 'smoke', 'alco', 'active', 'overweight'] ,id_vars=['cardio'])

    # 6
    df_cat = df_cat.groupby(['cardio','variable','value'], as_index=False).size()
    df_cat.rename(columns={'size': 'total'}, inplace=True)

    # 7
    fig = sns.catplot(data=df_cat, x='variable', y='total', hue='value', col='cardio', kind='bar')


    # 8
    fig = sns.catplot(data=df_cat, x='variable', y='total', hue='value', col='cardio', kind='bar').figure

    # 9
    fig.savefig('catplot.png')
    return fig


# 10
def draw_heat_map():
    # 11
    df_heat = df[
    (df['ap_lo'] <= df['ap_hi']) &
    (df['height'] >= df['height'].quantile(0.025)) &
    (df['height'] <= df['height'].quantile(0.975)) &
    (df['weight'] >= df['weight'].quantile(0.025)) &
    (df['weight'] <= df['weight'].quantile(0.975))
    ]

    # 12
    corr = df_heat.corr()

    # 13
    mask = np.zeros_like(corr)
    mask[np.triu_indices_from(mask)] = True



    # 14
    fig, ax = plt.subplots(figsize=(12, 12))

    # 15
    sns.heatmap(corr, mask=mask, annot=True, fmt='.1f', ax=ax)


    # 16
    fig.savefig('heatmap.png')
    return fig
