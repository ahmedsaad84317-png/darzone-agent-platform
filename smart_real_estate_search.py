import subprocess
import json
import sys

def run_agent_reach_search(query):
    cmd = [sys.executable, "-m", "agent_reach.cli", "web", "search", query, "--limit", "5"]
    print(f"Running search for: {query}")
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, check=True)
        data = json.loads(result.stdout)
        return data
    except Exception as e:
        print(f"Error running agent-reach: {e}")
        return {"ok": False, "items": []}

def main():
    queries = ["دبي عقارات للبيع", "real estate market trends 2026", "أسعار العقارات أبوظبي"]
    all_results = {}

    for q in queries:
        res = run_agent_reach_search(q)
        all_results[q] = res.get("items", [])

    report_content = "# تقرير البحث العقاري الذكي عبر Agent-Reach\n\n"
    report_content += "تم توليد هذا التقرير تلقائياً بواسطة وكيل الذكاء الاصطناعي دمجاً مع أداة Agent-Reach.\n\n"

    for q, items in all_results.items():
        report_content += f"## نتائج البحث عن: `{q}`\n\n"
        if not items:
            report_content += "لا توجد نتائج متاحة حالياً.\n\n"
        for idx, item in enumerate(items, 1):
            title = item.get("title", "بدون عنوان")
            url = item.get("url", "#")
            text = item.get("text", "")[:300] + "..."
            report_content += f"### {idx}. [{title}]({url})\n\n"
            report_content += f"> {text}\n\n"

    with open("smart_real_estate_report.md", "w", encoding="utf-8") as f:
        f.write(report_content)

    print("Successfully generated smart_real_estate_report.md")

if __name__ == "__main__":
    main()
