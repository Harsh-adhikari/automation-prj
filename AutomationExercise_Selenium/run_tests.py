"""Discover + run tests, write reports/report.html. Usage: python run_tests.py [test_login.py]"""
import html, os, sys, time, unittest
from datetime import datetime
from config.config import REPORTS_DIR, ROOT


class HtmlResult(unittest.TextTestResult):
    """Records status, duration and error text for every test."""
    def __init__(self, *a, **kw):
        super().__init__(*a, **kw)
        self.records, self._start = [], {}

    def startTest(self, test):
        self._start[test.id()] = time.time()
        super().startTest(test)

    def _add(self, test, status, detail=""):
        self.records.append({"test": test, "id": test.id(), "status": status, "detail": detail,
                             "secs": time.time() - self._start.get(test.id(), time.time())})

    def addSuccess(self, test): super().addSuccess(test); self._add(test, "PASS")
    def addFailure(self, test, err): super().addFailure(test, err); self._add(test, "FAIL", self._exc_info_to_string(err, test))
    def addError(self, test, err): super().addError(test, err); self._add(test, "ERROR", self._exc_info_to_string(err, test))
    def addSkip(self, test, reason): super().addSkip(test, reason); self._add(test, "SKIP", reason)


def build_report(result, duration, path):
    recs = result.records
    total = len(recs)
    passed = sum(r["status"] == "PASS" for r in recs)
    failed = sum(r["status"] in ("FAIL", "ERROR") for r in recs)
    skipped = sum(r["status"] == "SKIP" for r in recs)
    rate = (passed / total * 100) if total else 0
    colors = {"PASS": "#2e7d32", "FAIL": "#c62828", "ERROR": "#c62828", "SKIP": "#ef6c00"}
    rows = []
    for r in recs:
        shot = getattr(r["test"], "screenshot_path", None)
        link = ""
        if shot:
            rel = os.path.relpath(shot, REPORTS_DIR).replace("\\", "/")
            link = f'<a href="{html.escape(rel)}" target="_blank">screenshot</a>'
        detail = f"<pre>{html.escape(r['detail'])}</pre>" if r["detail"] else ""
        rows.append(f"<tr><td>{html.escape(r['id'].split('.',1)[-1])}</td>"
                    f"<td style='color:{colors[r['status']]};font-weight:bold'>{r['status']}</td>"
                    f"<td>{r['secs']:.2f}s</td><td>{detail}{link}</td></tr>")
    doc = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><title>Test Report</title>
<style>body{{font-family:Arial;margin:24px}}table{{border-collapse:collapse;width:100%}}
td,th{{border:1px solid #ccc;padding:6px;vertical-align:top}}th{{background:#1F4E78;color:#fff}}
.box{{display:inline-block;padding:10px 18px;margin:4px;border-radius:6px;color:#fff;font-weight:bold}}
pre{{white-space:pre-wrap;font-size:12px;background:#f5f5f5;padding:6px}}</style></head><body>
<h1>AutomationExercise UI Test Report</h1><p>Generated: {datetime.now():%Y-%m-%d %H:%M:%S} | Duration: {duration:.1f}s</p>
<span class="box" style="background:#455a64">Total: {total}</span><span class="box" style="background:#2e7d32">Passed: {passed}</span>
<span class="box" style="background:#c62828">Failed: {failed}</span><span class="box" style="background:#ef6c00">Skipped: {skipped}</span>
<span class="box" style="background:#1565c0">Pass rate: {rate:.1f}%</span><br><br>
<table><tr><th>Test</th><th>Status</th><th>Duration</th><th>Details / Screenshot</th></tr>{''.join(rows)}</table></body></html>"""
    with open(path, "w", encoding="utf-8") as f:
        f.write(doc)


def main():
    pattern = sys.argv[1] if len(sys.argv) > 1 else "test_*.py"
    suite = unittest.defaultTestLoader.discover(os.path.join(ROOT, "tests"), pattern=pattern, top_level_dir=ROOT)
    runner = unittest.TextTestRunner(verbosity=2, resultclass=HtmlResult)
    start = time.time()
    result = runner.run(suite)
    out = os.path.join(REPORTS_DIR, "report.html")
    build_report(result, time.time() - start, out)
    print(f"\nHTML report: {out}")
    sys.exit(0 if result.wasSuccessful() else 1)


if __name__ == "__main__":
    main()
