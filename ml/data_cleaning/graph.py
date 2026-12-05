import seaborn as sns
import matplotlib.pyplot as plt

def plot_graph(data):
    sns.barplot(x=list(data.keys()),y=list(data.values()))
    plt.title("Number of Articles per Source")
    plt.xlabel("Sources")
    plt.ylabel("Number of Articles")
    plt.show()