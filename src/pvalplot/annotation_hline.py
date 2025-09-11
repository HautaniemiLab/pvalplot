import seaborn as sns


def add_horizontal_line_annot(
    ax, data, group_col, val_col, palette, hline: str = "mean"
):
    """Add horizontal mean lines to each group in a seaborn boxplot.

    Parameters
    ----------
    ax : matplotlib.axes.Axes
        The axes object containing the seaborn boxplot.
    data : pandas.DataFrame
        The DataFrame containing the data used for the boxplot.
    group_col : str
        The name of the column in `data` that contains the grouping variable.
    val_col : str
        The name of the column in `data` that contains the values to be summarized.
    palette : str
        The name of the seaborn color palette to use for the horizontal lines.
    hline : str, optional
        The statistic to use for the horizontal line, by default "mean"
    """

    means = data.groupby(group_col).agg(
        {val_col: hline},
    )[val_col]

    mean_colors = sns.color_palette(palette, n_colors=len(means)).as_hex()

    for i, k in enumerate(sorted(means.keys())):
        ax.hlines(
            means[k],
            color=mean_colors[i],
            xmin=i - 0.5 + 0.25,
            xmax=i + 1 - 0.5 - 0.25,
            linestyle="--",
            linewidth=2,
        )
    return ax
