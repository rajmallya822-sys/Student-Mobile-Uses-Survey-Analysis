import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

def load_data(): #for load data
    return pd.read_csv("mobile_usage.csv")

def show_basic_info(df):
    return df.describe() #usage for in statical summary

def correlation_matrix(df):
    return df.corr() #it shows the relatioship of columns to another columns 

def plot_scatter(x, y, df):
    plt.figure(figsize=(6,4))   #shows mobile usage and cgpa
    sns.scatterplot(x=df[x], y=df[y])
    plt.title(f"{x} vs {y}")
    plt.xlabel(x)
    plt.ylabel(y)
    plt.tight_layout()
    plt.show()

def plot_heatmap(df):
    plt.figure(figsize=(8,6)) #made heatmap of data
    sns.heatmap(df.corr(), annot=True, cmap="coolwarm")
    plt.title("Correlation Heatmap")
    plt.tight_layout()
    plt.show()
