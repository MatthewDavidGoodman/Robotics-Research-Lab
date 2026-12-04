# P13 — Offline sensor-log quality assurance

An independent civilian laboratory data-quality experiment. The prototype is a Python standard-library command-line tool for inspecting recorded scalar sensor streams, not a flight controller or live robot system.

## Run
```sh
python3 projects/p13-sensor-log-qa/telemetry_qa.py --test
python3 projects/p13-sensor-log-qa/telemetry_qa.py
python3 projects/p13-sensor-log-qa/telemetry_qa.py lab.csv --period 1.0
```

CSV columns: stream,timestamp_s,value. The period is in seconds; all streams in this initial version share the declared nominal period. Acquisition order is retained. A gap is a positive interval exceeding 1.5 times the declared period. Non-finite timestamps break interval continuity. Duplicate and reversed timestamps are counted separately; positive intervals include gaps when computing median and median absolute deviation.

## Baseline results
Local execution, 2026-12-04: 4 of 4 unit tests passed. A deliberately faulted synthetic 11-row temperature log contained one duplicate, one reversal, one gap, one invalid timestamp and one invalid value; all five were reported. Median positive interval 1 s; interval MAD 0 s. A separate clean two-stream fixture had no flags.

## Limitations
Synthetic validation only. No real flight or employer data. No online replay, automatic repair, or ground-truth accuracy claims. Gap counts are events, not missing-sample counts. Initial version loads the input into memory and uses a common nominal sampling period.

## Next experiments
Use public or self-collected laboratory sensor data; add per-stream configuration, event-level reports and a streaming-memory benchmark. Measure precision and recall on independently labelled faults before tuning thresholds.
