import csv
from graph import graph

# 1. Read your sentences from the CSV file
with open("test_sentences.csv", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))  # each row: {"burmese": ..., "my_english": ...}

good_count = 0
results = []  # we collect each result here, to save at the end

# 2. Run each sentence through the graph
for i, row in enumerate(rows, start=1):
    print(f"\n--- Sentence {i} ---")
    print("Burmese:   ", row["burmese"])
    print("Mine:      ", row["my_english"])
    try:
        final = graph.invoke({"burmese": row["burmese"], "tries": 0})
    except Exception as e:  # if Google is busy, skip this one and go on
        print("❌ Error:", str(e)[:100])
        continue

    print("AI:        ", final["english"])
    print(f"Tries: {final['tries']}   Verdict: {final['verdict']}")
    if final["verdict"] == "good":
        good_count += 1
    else:
        print("⚠️ Warning:", final["reason"])

    results.append({
        "burmese": row["burmese"],
        "my_english": row["my_english"],
        "ai_english": final["english"],
        "tries": final["tries"],
        "verdict": final["verdict"],
        "reason": final["reason"],
    })

# 3. Save all results to a new CSV file
with open("test_results.csv", "w", encoding="utf-8-sig", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=["burmese", "my_english", "ai_english",
                                           "tries", "verdict", "reason"])
    writer.writeheader()      # first line: the column names
    writer.writerows(results)  # one line per sentence

# 4. Short summary
print(f"\n=== {good_count} of {len(rows)} sentences were 'good' ===")
