def generate_report(result):
    with open("diagnostic_report.md", "w") as f:
        f.write("# Diagnostic Report\n\n")
        f.write(result)
