# CogniStream — Key Insights

Data: public GitHub events of the `pandas-dev/pandas` repository.
297 events, 64 anonymised developers, 8 event types, 5 activity dates.
All numbers below come directly from the CSV files in `reports/`.

## What the data shows

1. **Discussion is the biggest activity, not code pushing.**
   Issue comments (71 events, 23.91%), pull requests (70, 23.57%) and
   issues (69, 23.23%) together make about 71% of all events.
   Push events are only 2 (0.67%). In this sample, developers spend
   far more visible effort discussing and reviewing than pushing code.

2. **Activity is concentrated in a few developers.**
   The single most active developer produced 102 of 297 events (34.3%).
   The top 5 developers produced about 69.7% of all events, while
   42 of 64 developers (65.6%) appear only once. Any "average developer"
   number is misleading here; the median developer has just 1 event.

3. **Activity is concentrated in time too.**
   280 of 297 events (94.3%) fall on two days, 15 and 16 December 2026
   (160 and 120 events). This is a short snapshot, not a long-term trend.

4. **Review work is a large hidden load.**
   Pull-request reviews (28) and review comments (24) together are
   52 events (17.5%). Reviewing other people's code is real cognitive
   work that simple commit counting completely misses.

5. **High-load days belong to the same few developers.**
   Of 75 developer-days, 14 are labelled High activity-load and 61
   Moderate. The highest load score (84.93) is a 73-event day by the
   most active developer. Load risk is concentrated, not evenly spread.

## Honest limitations

- Only one repository and 297 events, mostly from two days. Results
  describe this sample; they do not generalise to all developers.
- The GitHub events API returns recent public events only, so older
  activity and private work are missing.
- Commit counts are 0 in this sample because push payloads carried no
  usable commit size. Commit-based productivity claims are not made.
- "Cognitive load" and "flow" here are proxy indicators built from
  activity patterns. GitHub events cannot measure a person's real
  mental state, stress, or sleep.

## Recommendations

1. Protect the small group of highly active reviewers/maintainers:
   they carry most of the discussion and review load.
2. Track review load separately from coding load in team dashboards.
3. Collect a longer time window and more repositories before making
   any team-level decisions from this data.
