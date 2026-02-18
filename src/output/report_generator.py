def generate_report(result):
    try:
        with open("diagnostic_report.md", "w", encoding="utf-8", errors="replace") as f:
            f.write("# Diagnostic Report\n\n")
            f.write(str(result))
    except Exception as e:
        print(f"Report generation failed: {e}")