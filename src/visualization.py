import matplotlib.pyplot as plt
import seaborn as sns


def plot_top_batsmen(deliveries):

    top = deliveries.groupby("batsman")["total_runs"].sum() \
        .sort_values(ascending=False).head(10)

    plt.figure(figsize=(10,5))
    top.plot(kind="bar")

    plt.title("Top IPL Run Scorers")
    plt.ylabel("Runs")

    plt.show()


def plot_team_wins(matches):

    plt.figure(figsize=(10,5))

    sns.countplot(x="winner", data=matches)

    plt.xticks(rotation=90)

    plt.title("Matches Won by Teams")

    plt.show()