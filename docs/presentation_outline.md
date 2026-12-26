# CogniStream — Presentation Outline (10 slides)

1. **Title** — CogniStream: Developer Flow-State & Cognitive Load Analytics.
   Name, Infotact Solutions internship, project period.
2. **Problem** — Commit counting misses discussion and review work.
   Teams cannot see where mental load actually sits.
3. **Objectives** — Collect, clean, analyse, build load/flow proxies,
   dashboard.
4. **Data** — GitHub API, pandas repository, 297 events, 64 anonymised
   developers, 8 event types. IDs hashed for privacy.
5. **Pipeline** — Collection → Cleaning → Analysis → Charts → Dashboard.
   Show the folder structure.
6. **Finding 1** — Discussion dominates: comments + PRs + issues ≈ 71%,
   pushes 0.67%. Show chart 01.
7. **Finding 2** — Concentration: top 5 developers ≈ 69.7% of events,
   42 developers appear once. Show chart 03.
8. **Finding 3** — Load proxy: 14 of 75 developer-days High intensity;
   review work is 17.5% of activity. Show chart 04.
9. **Dashboard demo** — Open the Streamlit app, show KPIs and filters.
10. **Limitations & future work** — One repo, short window, proxies are
    not mental-state measurements. Longer collection, more repos,
    survey validation.
