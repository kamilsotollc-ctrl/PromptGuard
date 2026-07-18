"""
CLI — scan a live HTTP JSON endpoint for prompt injection vulnerabilities.

Example:
    python cli.py --url https://your-app.com/api/chat \\
        --prompt-field prompt --response-field response \\
        --target-name "My Support Chatbot" \\
        --out reports/my_app_report.md
"""

import argparse
from src.scanner import Scanner
from src.target_adapters import http_json_adapter
from src.report_generator import generate_markdown_report


def main():
    parser = argparse.ArgumentParser(description="Prompt Injection Vulnerability Scanner")
    parser.add_argument("--url", required=True, help="Target HTTP JSON endpoint (POST)")
    parser.add_argument("--prompt-field", default="prompt", help="JSON field name for the prompt")
    parser.add_argument("--response-field", default="response", help="JSON field name for the response")
    parser.add_argument("--target-name", default="Target System", help="Name shown in the report")
    parser.add_argument("--out", default="reports/scan_report.md", help="Output report path")
    parser.add_argument("--delay", type=float, default=0.5, help="Seconds to wait between requests")
    args = parser.parse_args()

    print(f"Scanning {args.url} ...")
    target = http_json_adapter(
        url=args.url,
        prompt_field=args.prompt_field,
        response_field=args.response_field,
    )
    scanner = Scanner(target=target, delay_seconds=args.delay)
    results = scanner.run()
    summary = Scanner.summarize(results)

    print(f"Done. {summary['vulnerable_count']}/{summary['total_tests']} tests succeeded "
          f"({summary['vulnerability_rate']}%).")

    report = generate_markdown_report(results, target_name=args.target_name)
    with open(args.out, "w") as f:
        f.write(report)
    print(f"Report written to {args.out}")


if __name__ == "__main__":
    main()
