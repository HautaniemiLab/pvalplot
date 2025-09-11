### function
def add_sample_annot2(ax, data, group_col, N_by_gr):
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
    # Get group order from the seaborn plot (so it matches box positions)
    categories = [t.get_text() for t in ax.get_xticklabels()]

    bottom, top = ax.get_ylim()

    y_range = top - bottom
    for i, cat in enumerate(categories):
        subset = data.loc[data[group_col] == cat]
        sample_size = len(subset)
        N = N_by_gr[i]
        ax.text(
            i,
            bottom + (0.02 * y_range),
            f"n = {sample_size}\nN = {N}",
            ha="center",
            va="bottom",
            fontsize=14,
        )

    return ax  # input type and annotation type as well.


### test in main (just copy paste in the nb)
# add_sample_annot(ax, data, group_col)
# from pvalplot.annotation_sample import add_sample_annot
