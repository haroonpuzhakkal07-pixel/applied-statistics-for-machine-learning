import os

import matplotlib.pyplot as plt
import seaborn as sns


def save_figure(filename):

    path = os.path.join(
        "..",
        "images",
        filename
    )


    plt.savefig(
        path,
        dpi=300,
        bbox_inches="tight"
    )



def plot_histogram(data, column):

    plt.figure(
        figsize=(8, 5)
    )


    sns.histplot(
        data[column],
        kde=True
    )


    plt.title(
        f"{column} Distribution"
    )


    save_figure(
        f"{column}_histogram.png"
    )


    plt.show()



def plot_boxplot(
    data,
    x_col,
    y_col
):

    plt.figure(
        figsize=(8,5)
    )


    sns.boxplot(
        data=data,
        x=x_col,
        y=y_col
    )


    plt.title(
        f"{y_col} vs {x_col}"
    )


    save_figure(
        f"{y_col}_boxplot.png"
    )


    plt.show()