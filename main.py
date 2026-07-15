from src.udl.loader import UniversalDataLoader


def main() -> None:
    """
    Entry point for the Universal Data Loader.
    """

    loader = UniversalDataLoader()

    dataframe = loader.load("data/samples.csv")

    print(dataframe)


if __name__ == "__main__":
    main()