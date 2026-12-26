# CogniStream — Viva Questions (easy answers)

**Q1. What does CogniStream do?**
It analyses GitHub activity events to see how developers work: what type
of work they do, how concentrated activity is, and which days look
high-load. It uses proxy indicators, not direct mental measurement.

**Q2. Where did the data come from?**
The public GitHub REST API, events of the pandas-dev/pandas repository.
297 events, 64 developers, 8 event types.

**Q3. How did you protect privacy?**
Usernames were hashed with SHA-256 and only the first 12 characters
were kept as an anonymous developer ID.

**Q4. What cleaning did you do?**
Removed duplicate event IDs, converted timestamps and numeric columns
to correct types, dropped records missing essential fields, and saved
a data-quality report.

**Q5. What is the activity-load score?**
A proxy combining event volume (50%), repository spread (30%) and
event-type diversity (20%) using percentile ranks, scaled to 0–100.

**Q6. What is a session in flow_metrics.py?**
Events separated by more than 60 minutes start a new session. Context
switches count event-type changes; focus ratio is the share of the
most common event type. High focus ratio and few switches suggest
focused work — as a proxy only.

**Q7. What is your biggest finding?**
Discussion and review dominate. Comments, pull requests and issues are
about 71% of events; pushes are 0.67%. Also, the top 5 developers did
about 69.7% of all activity.

**Q8. Why is total_commits zero?**
In this API sample, push-event payloads carried no usable commit size,
and there were only 2 push events. So I did not make commit-based
claims; that is stated as a limitation.

**Q9. What are the limitations?**
One repository, 297 events, 94.3% from two days, recent public events
only. Results describe this sample and should not be generalised.

**Q10. How do you run the project?**
Install requirements, run data_collection.py, data_cleaning.py,
data_analysis.py, visualization.py, then `streamlit run app.py`.
