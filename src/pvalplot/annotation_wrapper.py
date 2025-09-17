import seaborn as sns
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches

from .annotation_sample import add_sample_annot2
from .annotation_hline import add_horizontal_line_annot
from .annotation_pvalues import add_pbars_annot

_original_sns_boxplot = sns.boxplot

def wrapped_boxplot(*args, **kwargs) -> plt.axis:
    """
        This wrapper function replaces original sns.boxplot and adds the custom parameters for
        the annotations provided in the package
    """

    # Pop out custom variables
    sample_size_annotation = kwargs.pop('sample_size_annotation', None)
    horizontal_line = kwargs.pop('horizontal_line', None)
    pbars = kwargs.pop('pbars', None)

    # Original SNS function call
    ax = _original_sns_boxplot(*args, **kwargs)

    # Access original arguments
    group_col = kwargs.get("x", args[0] if len(args) > 0 else None)
    val_col = kwargs.get("y", args[1] if len(args) > 0 else None)
    data = kwargs.get("data", args[2] if len(args) > 2 else None)


    if pbars is not None:

        font_ylim = pbars.get('font_ylim', None)
        yshift_c = pbars.get('yshift_c', None)
        font_ndigits = pbars.get('font_ndigits', None)
        group = pbars.get('group', None)
        hue_col = pbars.get('hue_col', None)

        add_pbars_annot(ax, data, group_col, val_col, font_ylim, yshift_c, font_ndigits, group, hue_col)
    if sample_size_annotation:        
        ax = add_sample_annot2(ax, data, group_col)

    if horizontal_line is not None:
        if horizontal_line == True:
            horizontal_line = "mean"
        
        # Get colors of the box plots
        palette = [
            patch.get_facecolor()
            for patch in ax.patches
            if isinstance(patch, mpatches.PathPatch)]

        add_horizontal_line_annot(ax, data, group_col, val_col, palette, horizontal_line)

    return ax #input type and annotation type as well.

def wrap_boxplot() -> None:
    """When called, this function wraps the sns boxplot with a function, that handles the
    annotation via sample_size_annotation key. The usage is then:

    from matplotlib import pyplot as plt
    import seaborn as sns
    import pvalplot # Triggers the wrapping

    df = sns.load_dataset("tips")
    sns.boxplot(y="tip", x="day", data=df, sample_size_annotation=True)
    plt.show()
    """
    sns.boxplot = wrapped_boxplot