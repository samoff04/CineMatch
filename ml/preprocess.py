import ast

def convert(text):
    return [i["name"] for i in ast.literal_eval(text)]

def convert_cast(text):
    return [i["name"] for i in ast.literal_eval(text)[:3]]

def convert_director(text):
    for i in ast.literal_eval(text):
        if i["job"] == "Director":
            return [i["name"]]
    return []

def preprocess(df):
    df["genres"] = df["genres"].apply(convert)
    df["keywords"] = df["keywords"].apply(convert)
    df["cast"] = df["cast"].apply(convert_cast)
    df["crew"] = df["crew"].apply(convert_director)

    for col in ["genres", "keywords", "cast", "crew"]:
        df[col] = df[col].apply(lambda x: [i.replace(" ", "") for i in x])

    df["tags"] = df["genres"] + df["keywords"] + df["cast"] + df["crew"]
    df["tags"] = df["tags"].apply(lambda x: " ".join(x))

    return df