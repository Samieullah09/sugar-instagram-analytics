# Clean the Sugar Cosmetics Instagram data (used for the Power BI dashboard)
# Usage: python prepare_data.py sugar_cosmetics_instagram_data.csv
import sys
import pandas as pd

src = sys.argv[1]
df = pd.read_csv(src)

# 1. Standardise column names (no spaces, easy to use in Power BI)
df.columns = [c.strip().replace(" ", "_") for c in df.columns]

# 2. Fix data types and trim text
df["Post_Date"] = pd.to_datetime(df["Post_Date"])
for col in ["Post_Type", "Campaign_Type", "Hashtags", "Audience_Emotion", "Engagement_Source"]:
    df[col] = df[col].str.strip()

# 3. Quality checks
print("Rows:", len(df))
print("Missing values:", int(df.isna().sum().sum()))
print("Duplicate rows:", int(df.duplicated().sum()))
print("Reach > Impressions:", int((df.Reach > df.Impressions).sum()))
print("Likes > Reach:", int((df.Likes > df.Reach).sum()))

# 4. Add a unique id and sort by date
df = df.sort_values("Post_Date").reset_index(drop=True)
df.insert(0, "Post_ID", ["P" + str(i + 1).zfill(5) for i in df.index])
df["Hashtag_Count"] = df["Hashtags"].str.count(",") + 1

# 5. One row per hashtag (a post can have 1 to 3 hashtags)
tags = df[["Post_ID", "Hashtags"]].copy()
tags["Hashtag"] = tags["Hashtags"].str.split(",")
tags = tags.explode("Hashtag")
tags["Hashtag"] = tags["Hashtag"].str.strip()
tags = tags[["Post_ID", "Hashtag"]]

df.to_csv("sugar_posts_clean.csv", index=False)
tags.to_csv("sugar_hashtags.csv", index=False)
print("Posts file:", df.shape, "| Hashtags file:", tags.shape)
