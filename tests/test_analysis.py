import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / 'automarket' / 'output' / 'vehicles_cleaned.csv'


def test_run_analysis_script():
    # Run the analysis script as a smoke test; it requires the ETL outputs to exist
    script = ROOT / 'notebooks' / 'analysis.py'
    proc = subprocess.run(['python', str(script)], capture_output=True, text=True)
    assert proc.returncode == 0, f"Script failed: {proc.stderr}"
    assert OUTPUT.exists(), 'Expected output CSV from ETL to exist.'
