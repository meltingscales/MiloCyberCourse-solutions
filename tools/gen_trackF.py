"""Write trackF-powershell's practice files into BOTH repos (the same files in each).

    python tools/gen_trackF.py ../MiloCyberCourse

The data comes from the course repo's grader/trackf_data.py (seed 0), which the grader also uses for its random variants,
so the shipped files and the tests can't drift apart. The .ps1 skeletons (course repo) and references (here) are written by hand.
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
COURSE = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else HERE.parent / "MiloCyberCourse"
sys.path.insert(0, str(COURSE / "grader"))
import trackf_data as data  # noqa: E402

T = "courses/trackF-powershell"


def write(root: Path) -> int:
    base = root / T
    for lesson in ("F4_csv_filter", "F5_report", "F6_logs", "F7_docx_to_text"):
        (base / lesson).mkdir(parents=True, exist_ok=True)
    data.f2_files(base / "F2_pipeline/files")
    data.f3_downloads(base / "F3_tidy_downloads/sample-downloads")
    (base / "F4_csv_filter/assets.csv").write_text(data.csv_text(data.f4_assets_rows()), encoding="ascii", newline="\n")
    (base / "F5_report/tickets.csv").write_text(data.csv_text(data.f5_tickets_rows()), encoding="ascii", newline="\n")
    (base / "F6_logs/security.log").write_text(data.f6_log(), encoding="ascii", newline="\n")
    (base / "F7_docx_to_text/letter.docx").write_bytes(data.docx_bytes(data.f7_letter()))
    data.f8_inbox(base / "F8_convert_all/inbox")
    return sum(1 for p in base.rglob("*") if p.is_file() and p.suffix != ".ps1" and p.name != "README.md")


if __name__ == "__main__":
    for root in (COURSE, HERE):
        print(f"{root}: {write(root)} practice files")
