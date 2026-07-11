from tabulate import tabulate




def print_dataframe(title: str, df) -> None:
    print()
    print(title)
    print("-" * len(title))
    print()

    if df.empty:
        print("No data found.")
        return

    clean_df = df.copy()
    print(tabulate(
        clean_df,
        headers="keys",
        tablefmt="rounded_grid",
        showindex=False,
        stralign="center",
        numalign="center",
    ))