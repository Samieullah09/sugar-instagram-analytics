# Instagram Performance Analytics for Sugar Cosmetics

**Author:** Samieullah Khan | **Tool:** Power BI (backup build in Tableau) | **Period:** 19 Apr 2024 to 19 Apr 2025 | **Posts:** 50,000

## 1\. Objective

Find out what drives performance on the Sugar Cosmetics Instagram account and turn it into clear, testable recommendations.
The project covers 10 tasks: KPIs, monthly posting trend, top posts (by likes and by engagement rate), post-type comparison, day-of-week analysis, engagement funnel, hashtag analysis, an interactive dashboard, and strategic recommendations.

## 2\. Key finding (one line)

**Reach, not format, posting day, hashtag or campaign, is the lever that moves followers.** The four things the team can choose are statistically a tie, while follows per post rise from 48 (under 10K reach) to 381 (40K+ reach).

## 3\. Deliverables

|File|What it is|
|-|-|
|`Sugar\\\\\\\_Instagram\\\\\\\_Dashboard.pbix`|Power BI dashboard, 4 pages: Overview, Top Posts, Timing, Strategy|
|`Sugar\\\\\\\_Instagram\\\\\\\_Dashboard.pdf`|PDF export of the 4 pages|
|`Sugar\\\\\\\_Instagram\\\\\\\_Analytics.pptx`|10-slide presentation with speaker notes|
|`sugar\\\\\\\_posts\\\\\\\_clean.csv`, `sugar\\\\\\\_hashtags.csv`|Cleaned data (posts table and hashtag table)|
|`prepare\\\\\\\_data.py`|Cleaning script (Python, pandas)|

## 4\. Data

* **Source:** the Sugar Cosmetics Instagram dataset provided with the project brief. The data looks **simulated** (see limitations), so results describe this dataset, not the real account.
* **Size:** 50,000 posts, 16 columns: `Post\\\\\\\_ID, Post\\\\\\\_Date, Post\\\\\\\_Type, Campaign\\\\\\\_Type, Hashtags, Audience\\\\\\\_Emotion, Engagement\\\\\\\_Source, Impressions, Reach, Likes, Comments, Shares, Saves, Profile\\\\\\\_Visits, Follows, Hashtag\\\\\\\_Count`.
* **Post types:** Reel, Story, Video, Image (about 12.4K to 12.6K posts each).
* **Privacy:** the data has no personal information. Post IDs are anonymous. “14 original columns + 2 added = 16”.

## 5\. Data cleaning and quality checks

|Check|Result|
|-|-|
|Missing values|0|
|Duplicate rows|0|
|Date range|19 Apr 2024 to 19 Apr 2025 (first and last month are partial)|
|Logic checks|Reach is never above Impressions; Follows is never above Profile Visits|
|Outlier check (IQR rule)|Reach and ER: 0 outliers. Likes, comments, shares, saves, follows show some IQR flags, but they scale with reach and the maximum values are plausible, so nothing was removed|
|Added columns|`Post\\\\\\\_ID` (P00001 style key) and a separate hashtag table (one row per post and hashtag, 1 to 3 tags per post)|
|Reach range|616 to 47,329 (median 19,394)|

## 6\. Data model (Power BI)

* `sugar\\\\\\\_posts\\\\\\\_clean` (fact) and `sugar\\\\\\\_hashtags`, linked by `Post\\\\\\\_ID`: **many-to-one, cross-filter direction Both**.
* Slicers: Post Type, Month, Hashtag (synced on pages 1 to 3).

### Key DAX

```
Engagement Rate = DIVIDE(\\\\\\\[Total Likes]+\\\\\\\[Total Comments]+\\\\\\\[Total Shares]+\\\\\\\[Total Saves], \\\\\\\[Total Reach])
Follow Conversion = DIVIDE(\\\\\\\[Total Follows], \\\\\\\[Total Profile Visits])
Follows per Post = DIVIDE(\\\\\\\[Total Follows], \\\\\\\[Total Posts])
Avg Likes per Post = DIVIDE(\\\\\\\[Total Likes], \\\\\\\[Total Posts])
```

Also: Total Posts/Likes/Comments/Shares/Saves/Reach/Impressions/Follows/Profile Visits, Avg Comments/Saves per Post, a `Reach Band` calculated column (0-10K, 10-20K, 20-30K, 30-40K, 40K+), a `Month Start` column, `Weekday` and `Weekday No.` columns, and a funnel table with a SWITCH measure.

**Engagement rate** = (likes + comments + shares + saves) / reach, calculated on totals (not an average of per-post rates).

## 7\. Results

|Question|Answer|
|-|-|
|Overall|50,000 posts, 147.7M likes, 18.5M comments, 987M reach, ER 18.5%|
|Posting trend|Steady, about 4.2K posts a month (Apr 2024 and Apr 2025 are partial)|
|Post type|Likes 2,941 to 2,964 per post: within about 1% across formats|
|Day of week|Weekday x type ER ranges only from 18.2% to 18.8%|
|Hashtags|ER 18.51% to 18.66% (spread 0.15 pt), about 20K posts each|
|Campaigns|ER 18.45% to 18.63%; the monthly top campaign changes 5 times|
|Funnel|Impressions 1,276M, Reach 987M (77%), Likes 148M (15% of reach), Comments 18.5M, Saves 8.9M, Shares 8.1M|
|Top posts|Top 10 by likes: 11,043 to 11,392 likes; top 10 by ER: 33.8% to 34.1%; no post is in both lists; top-likes posts average 45K reach vs 20K overall|
|Reach vs followers|Follows per post: 48, 135, 224, 308, 381 across the five reach bands; follow conversion stays 29.5% to 30.1%|

### Statistical check (one-way ANOVA on per-post ER)

|Factor|F|p-value|
|-|-|-|
|Post type|1.76|0.152|
|Weekday|0.81|0.566|
|Campaign type|0.88|0.478|
|Engagement source|1.10|0.349|
|Audience emotion|0.74|0.562|
|Hashtag|0.65|0.629|

All p-values are above 0.05, so there is no evidence that any of these changes ER.
Follows vs reach correlation: 0.66. Profile visits vs reach: 0.79.

## 8\. Recommendations

1. Stop optimising for format or posting day (under 1 pt ER gap).
2. Make **reach per post** the north-star metric.
3. Keep posting volume steady (about 4.2K a month); cadence is not the constraint.
4. Protect the profile page: conversion is already stable near 30%.
5. Review reach, profile visits and follows per post every month.

**Campaign ideas to test (hypotheses, not proven effects):** micro-influencer collabs, a paid boost on top-ER posts, Reel hooks in the first 3 seconds, a giveaway plus collab combo.

**Impact estimate:** if average reach per post rises 10%, about **+887K follows a year** (10% of the 8.87M follows in the data).
*Assumptions:* the \~30% visit-to-follow rate holds and profile visits grow in step with reach. This is an estimate, not a forecast.

## 9\. Assumptions and limitations

* The data looks simulated (near-identical categories), so no causal claims are made.
* No caption column, no Carousel post type, and no age/gender/location data. `Audience\\\\\\\_Emotion` is used as the closest audience proxy.
* The first and last months are partial, so they look low in monthly charts.
* The funnel is ordered by volume. The brief lists Shares before Saves, but Saves (8.9M) are higher than Shares (8.1M).
* The sample is one year, so seasonality across years cannot be tested.

## 10\. How to open

1. Open `Sugar\\\\\\\_Instagram\\\\\\\_Dashboard.pbix` in Power BI Desktop (free). Start on the **Overview** page.
2. Use the Post Type, Month and Hashtag slicers; the buttons top-right switch pages.
3. Data files must stay at the paths used when the file was saved; if Power BI asks, use *Transform data > Data source settings > Change source*.

## 11\. Tool note

The project brief mentions Tableau. This dashboard is built in \*\*Power BI\*\* (Power BI Desktop), and the mentor was asked to approve this choice. A Tableau workbook with the same analysis is included as a backup.

