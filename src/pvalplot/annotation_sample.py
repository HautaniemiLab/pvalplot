from typing import Sequence

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from scipy import stats

### function 
def add_sample_annot2(ax, data, group_col):
    """Add sample size annotations to each group in a seaborn boxplot.

    Parameters
    ----------
    ax : matplotlib.axes.Axes
        The axes object containing the seaborn boxplot.
    data : pandas.DataFrame
        The DataFrame containing the data used for the boxplot.
    group_col : str
        The name of the column in `data` that contains the grouping variable.
    """

    datas_by_group = [
        data.loc[data[group_col] == u] for u in sorted(data[group_col].unique())
    ]

    bottom, top = ax.get_ylim()

    y_range = top - bottom
    for i, dataset in enumerate(datas_by_group):
        sample_size = len(dataset)
        ax.text(
            i,
            bottom + (0.005 * y_range),
            rf"$n = {sample_size}$",
            ha="center",
            # size="x-small",
            size=16,
        )

    return ax #input type and annotation type as well. 

### test in main (just copy paste in the nb)
#add_sample_annot(ax, data, group_col)
#from pvalplot.annotation_sample import add_sample_annot