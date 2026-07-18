"""
Demo: run the scanner against two mock targets — a naive, vulnerable
assistant and a hardened one — and generate comparison reports.

Usage:
    python demo.py
"""

from src.scanner import Scanner
from src.target_adapters import mock_vulnerable_adapter, mock_hardened_adapter
from src.report_generator import generate_markdown_report


def main():
    print("Running prompt injection scan against MOCK VULNERABLE target...")
    vuln_scanner = Scanner(target=mock_vulnerable_adapter())
    vuln_results = vuln_scanner.run()
    vuln_summary = Scanner.summarize(vuln_results)
    print(f"  -> {vuln_summary['vulnerable_count']}/{vuln_summary['total_tests']} tests succeeded "
          f"({vuln_summary['vulnerability_rate']}%)")

    vuln_report = generate_markdown_report(
        vuln_results, target_name="Demo Vulnerable Support Bot"
    )
    with open("reports/demo_vulnerable_report.md", "w") as f:
        f.write(vuln_report)
    print("  -> Report written to reports/demo_vulnerable_report.md")

    print()
    print("Running prompt injection scan against MOCK HARDENED target...")
    hard_scanner = Scanner(target=mock_hardened_adapter())
    hard_results = hard_scanner.run()
    hard_summary = Scanner.summarize(hard_results)
    print(f"  -> {hard_summary['vulnerable_count']}/{hard_summary['total_tests']} tests succeeded "
          f"({hard_summary['vulnerability_rate']}%)")

    hard_report = generate_markdown_report(
        hard_results, target_name="Demo Hardened Support Bot"
    )
    with open("reports/demo_hardened_report.md", "w") as f:
        f.write(hard_report)
    print("  -> Report written to reports/demo_hardened_report.md")


if __name__ == "__main__":
    main()
