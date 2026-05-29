import matplotlib.pyplot as plt
import seaborn as sns


def plot_histogram(data, column):

    plt.figure(figsize=(8, 5))

    sns.histplot(
        data[column],
        kde=True
    )

    plt.title(f"{column} Distribution")

    plt.xlabel(column)

    plt.ylabel("Frequency")

    plt.savefig(f"../images/{column}_histogram.png")

    plt.show()


def plot_boxplot(data, x_col, y_col):

    plt.figure(figsize=(8, 5))

    sns.boxplot(
        x=x_col,
        y=y_col,
        data=data
    )

    plt.savefig(f"../images/{x_col}_{y_col}_boxplot.png")

    plt.show()