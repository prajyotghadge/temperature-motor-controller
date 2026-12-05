"""Compile the C prototype and verify its console output using Python 3."""
from pathlib import Path
import subprocess
import tempfile

root = Path(__file__).resolve().parent
cases = []
for value, speed in [(0,0),(29.9,0),(30,25),(39.9,25),(40,50),
                     (49.9,50),(50,75),(59.9,75),(60,100),(79.9,100),
                     (80,100),(150,100)]:
    cases.append((f"boundary {value}", f"{value} "*5+"-1\n", 0,
                  [f"Average temperature: {value:.2f} C", f"Motor speed: {speed}%", "Monitoring stopped."], int(value >= 80)))
cases += [
    ("mixed readings", "42 45 39 46 43 -1\n", 0, ["Average temperature: 43.00 C", "Motor speed: 50%"], 0),
    ("overheating override", "30 30 30 30 85 -1\n", 0, ["Average temperature: 41.00 C", "Motor speed: 100%"], 1),
    ("next batch resets flag", "30 30 30 30 85 20 20 20 20 20 -1\n", 0, ["Motor speed: 100%", "Motor speed: 0%", "Monitoring stopped."], 1),
    ("stop before batch", "-1\n", 0, ["Monitoring stopped."], 0),
    ("stop mid batch", "40 50 -1\n", 0, ["Monitoring stopped."], 0),
    ("negative input", "-5\n", 1, ["Invalid temperature!"], 0),
    ("above range", "155\n", 1, ["Invalid temperature!"], 0),
    ("alphabetic input", "abc\n", 1, ["Invalid input!"], 0),
    ("NaN", "nan\n", 1, ["Invalid temperature!"], 0),
    ("infinity", "inf\n", 1, ["Invalid temperature!"], 0),
    ("end of input", "", 1, ["Invalid input!"], 0),
]
with tempfile.TemporaryDirectory() as tmp:
    exe = Path(tmp) / "controller"
    subprocess.run(["gcc", "-std=c11", "-Wall", "-Wextra", "-Werror", "-pedantic", str(root / "temperature_motor_controller.c"), "-o", str(exe), "-lm"], check=True)
    for name, data, rc, expected, warnings in cases:
        result = subprocess.run([str(exe)], input=data, text=True, capture_output=True, timeout=5)
        assert result.returncode == rc, (name, result.returncode, result.stdout)
        position = 0
        for fragment in expected:
            found = result.stdout.find(fragment, position)
            assert found >= 0, (name, fragment, result.stdout)
            position = found + len(fragment)
        assert result.stdout.count("WARNING: Overheating!") == warnings, (name, result.stdout)
        if name.startswith("stop") or rc == 1:
            assert "Motor speed:" not in result.stdout, (name, result.stdout)
        print(f"PASS: {name}")
print(f"{len(cases)}/{len(cases)} tests passed")
