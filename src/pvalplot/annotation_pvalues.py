def add_pbars_annot(
    ax,
    data,
    group_col,
    val_col,
    font_ylim=None,
    yshift_c=None,
    font_ndigits=3,
    group=None,
    hue_col=None,
):
    """Add p-value bars to a seaborn boxplot.

    Parameters
    ----------
    ax : matplotlib.axes.Axes
        The axes to draw the bars on.
    data : pandas.DataFrame
        The data to use for the bars.
    group_col : str
        The column to use for grouping the data.
    val_col : str
        The column to use for the values.
    font_ylim : tuple, optional
        The y-limits for the font.
    yshift_c : float, optional
        The y-shift for the bars.
    font_ndigits : int, optional
        The number of digits to display for the p-values.
    group : int, optional
        The group to use for the bars.
    hue_col : str, optional
        The column to use for the hue.
    """

    ls = list(range(len(data[group_col].unique())))
    combinations = [
        (ls[x], ls[x + y]) for y in reversed(ls) for x in range((len(ls) - y))
    ]
    significance_combinations = []
    for combination in combinations:
        if combination[0] == combination[1]:
            continue
        p = 0

        significance_combinations.append([combination, p])

    feat_vals = data[val_col]

    ymax_multiplier = 1.30
    ax.set(
        ylim=(
            max(feat_vals.min() - feat_vals.std() * 2.5, 0 - feat_vals.std()),
            (feat_vals.max() + feat_vals.std() * 2.5) * ymax_multiplier,
        )
    )

    bottom, top = ax.get_ylim()

    # top *= 1.97
    y_range = top - bottom
    if font_ylim is not None:
        y_range = top - font_ylim

    for i, significant_combination in enumerate(significance_combinations):
        # Columns corresponding to the datasets of interest
        if group is not None:
            x1 = group - 0.25
            x2 = group + 0.25
        else:
            x1 = significant_combination[0][0]
            x2 = significant_combination[0][1]

        if x1 == x2:
            continue

        # What level is this bar among the bars above the plot?
        level = len(significance_combinations) - i

        # Plot the bar
        # yshift = y_range * 0.1 * level
        yshift = y_range / (len(combinations) + 1) * level
        yshift *= 1.1 + (1 / len(combinations))  # add some padding
        if yshift_c is not None:
            yshift = yshift_c

        # Get height for the bars
        bar_height = top - yshift
        bar_tips = bar_height - (y_range * 0.02)

        ax.plot(
            [x1, x1, x2, x2],
            [bar_tips, bar_height, bar_height, bar_tips],
            lw=1.5,
            c="k",
        )

        # Significance level
        p = significant_combination[1]
        sig_symbol = str(round(p, ndigits=font_ndigits))

        if p < 0.001:
            # sig_symbol = "*** p=" + sig_symbol
            sig_symbol = "***"
        elif p < 0.01:
            # sig_symbol = "**" + sig_symbol
            sig_symbol = "**"
        elif p < 0.05:
            # sig_symbol = "* p=" + sig_symbol
            sig_symbol = "*"
        else:
            # sig_symbol = "ns p=" + sig_symbol
            sig_symbol = "ns"

        text_height = bar_height + 0.0005  # (y_range * 0.025)
        ax.text(
            (x1 + x2) * 0.5,
            text_height,
            sig_symbol,
            ha="center",
            va="bottom",
            c="k",
            # size=font_size,
            size=16,
        )

    for i, significant_combination in enumerate(significance_combinations):
        # Columns corresponding to the datasets of interest
        if group is not None:
            x1 = group - 0.25
            x2 = group + 0.25
        else:
            x1 = significant_combination[0][0]
            x2 = significant_combination[0][1]

        if x1 == x2:
            continue

        # What level is this bar among the bars above the plot?
        level = len(significance_combinations) - i

        # Plot the bar
        # yshift = y_range * 0.1 * level
        yshift = y_range / (len(combinations) + 1) * level
        yshift *= 0.5 + (1 / len(combinations))  # add some padding
        if yshift_c is not None:
            yshift = yshift_c

        # Get height for the bars
        bar_height = top - yshift
        bar_tips = bar_height - (y_range * 0.02)

        ax.plot(
            [x1, x1, x2, x2],
            [bar_tips, bar_height, bar_height, bar_tips],
            lw=1.5,
            c="k",
        )

        # Significance level
        p = significant_combination[1]
        sig_symbol = str(round(p, ndigits=font_ndigits))

        if p < 0.001:
            # sig_symbol = "*** p=" + sig_symbol
            sig_symbol = "***"
        elif p < 0.01:
            # sig_symbol = "**" + sig_symbol
            sig_symbol = "**"
        elif p < 0.05:
            # sig_symbol = "* p=" + sig_symbol
            sig_symbol = "*"
        else:
            # sig_symbol = "ns p=" + sig_symbol
            sig_symbol = "ns"

        text_height = bar_height + 0.0005  # (y_range * 0.025)
        ax.text(
            (x1 + x2) * 0.5,
            text_height,
            sig_symbol,
            ha="center",
            va="bottom",
            c="k",
            # size=font_size,
            size=16,
        )
    return ax
