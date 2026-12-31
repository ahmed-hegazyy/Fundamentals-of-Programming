import pandas as pd

CITIES = {"alex": "Alexandria"}
DATE_FORMATS = ["%Y-%m-%d", "%d/%m/%Y", "%Y/%m/%d", "%d-%m-%Y"]


def parse_dates(column):
    result = pd.Series(pd.NaT, index=column.index, dtype="datetime64[ns]")
    for fmt in DATE_FORMATS:
        result = result.fillna(pd.to_datetime(column, format=fmt, errors="coerce"))
    return result


def to_number(column):
    text = column.astype("string").str.replace(r"[^\d.\-]", "", regex=True)
    return pd.to_numeric(text, errors="coerce").astype(float)


def clean(df):
    df = df.drop_duplicates().copy()
    df["customer"] = df["customer"].str.strip().str.title().fillna("Unknown")
    city = df["city"].str.strip().str.lower()
    df["city"] = city.map(CITIES).fillna(city.str.title()).fillna("Unknown")
    df["order_date"] = parse_dates(df["order_date"].str.strip())
    df["quantity"] = to_number(df["quantity"])
    df["price"] = to_number(df["price"])
    df["price"] = df["price"].fillna(df.groupby("product")["price"].transform("median"))
    valid = (df["quantity"] > 0) & df["price"].notna() & df["order_date"].notna()
    rejected = df[~valid]
    df = df[valid].copy()
    df["quantity"] = df["quantity"].astype(int)
    df["total"] = df["quantity"] * df["price"]
    return df, rejected


def report(df):
    print("\nSales by city")
    print(df.groupby("city")["total"].sum().sort_values(ascending=False))
    print("\nSales by product")
    print(df.groupby("product")["total"].sum().sort_values(ascending=False))
    print("\nSales by month")
    print(df.groupby(df["order_date"].dt.to_period("M"))["total"].sum())


def main():
    raw = pd.read_csv("sales_raw.csv")
    data, rejected = clean(raw)
    data.to_csv("sales_clean.csv", index=False)
    rejected.to_csv("sales_rejected.csv", index=False)
    print(f"Rows: {len(raw)} raw, {len(data)} clean, {len(rejected)} rejected")
    report(data)


if __name__ == "__main__":
    main()
