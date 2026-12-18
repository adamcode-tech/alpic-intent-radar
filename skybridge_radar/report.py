"""Step 4 - Report: one row per lead, hottest first, as CSV + Markdown."""
import csv

COLUMNS = ["rank", "score", "name", "role", "company", "github", "x", "website", "linkedin", "work_email", "contact",
           "signal", "signal_link", "signal_date", "why_now", "n_signals", "role_source"]


def rows(leads):
    for i, (lead, person) in enumerate(leads, 1):
        yield {
            "rank": i, "score": lead["score"],
            "name": person["name"], "role": person["role"], "company": person["company"],
            "github": person["github"], "x": person["x"], "website": person["website"],
            "linkedin": person["linkedin"], "work_email": person["work_email"], "contact": person["contact"],
            "signal": f"{lead['tier_label']}: {lead['title']}",
            "signal_link": lead["url"], "signal_date": lead["date"],
            "why_now": lead["why_now"], "n_signals": lead["n_signals"], "role_source": person["role_source"],
        }


def write(leads, excluded, csv_path, md_path, today):
    data = list(rows(leads))
    with open(csv_path, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=COLUMNS)
        writer.writeheader()
        writer.writerows(data)
    with open(md_path, "w") as f:
        f.write(f"# Skybridge GitHub leads ({today})\n\n")
        f.write("| # | Score | Name | Role | Company | Signal | Date | Why now |\n|---|---|---|---|---|---|---|---|\n")
        for r in data:
            f.write(f"| {r['rank']} | {r['score']} | [{r['name']}]({r['github']}) | {r['role']} | {r['company']} "
                    f"| [{r['signal']}]({r['signal_link']}) | {r['signal_date']} | {r['why_now']} |\n")
        if excluded:
            f.write("\n## Excluded on purpose\n\n")
            for login, url, reason in excluded:
                f.write(f"- {login}: [{url.split('/')[-1]}]({url}), {reason}\n")
    return data
