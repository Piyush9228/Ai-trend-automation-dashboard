def filter_popular(df, min_likes):
    return df[df["likes"] >= min_likes].sort_values(by="likes", ascending=False)