def generate_report(results):
    summaries = [r.get("summary", "") for r in results if "summary" in r]

    report = "FINAL SUMMARY REPORT\n\n"
    report += f"Total Chunks Processed: {len(results)}\n\n"

    report += "Key Insights:\n"
    for s in summaries[:5]:
        report += f"- {s}\n"

    return report