import pandas as pd

def main():
    data = pd.read_csv("train.csv")

    print("\nFirst 5 rows:\n")
    print(data.head())


if __name__ == "__main__":
    main()
