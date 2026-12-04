"""Offline quality checks for timestamped civilian laboratory sensor logs."""
import argparse
import csv
import json
import math
import statistics
import unittest
from collections import defaultdict
from pathlib import Path
from tempfile import TemporaryDirectory


def audit(rows, expected_period_s, gap_factor=1.5):
    """Preserve acquisition order; do not sort away clock faults."""
    if not math.isfinite(expected_period_s) or expected_period_s <= 0:
        raise ValueError('expected_period_s must be positive and finite')
    if not math.isfinite(gap_factor) or gap_factor <= 1:
        raise ValueError('gap_factor must exceed one')
    streams = defaultdict(list)
    for row in rows:
        streams[row['stream']].append(row)
    result = {}
    for stream, records in sorted(streams.items()):
        previous = None
        intervals = []
        counts = dict(invalid_timestamp=0, invalid_value=0, duplicate=0,
                      reversal=0, gap=0)
        for row in records:
            try:
                value = float(row['value'])
                if not math.isfinite(value):
                    raise ValueError
            except (TypeError, ValueError):
                counts['invalid_value'] += 1
            try:
                t = float(row['timestamp_s'])
                if not math.isfinite(t):
                    raise ValueError
            except (TypeError, ValueError):
                counts['invalid_timestamp'] += 1
                previous = None
                continue
            if previous is not None:
                dt = t - previous
                if dt == 0:
                    counts['duplicate'] += 1
                elif dt < 0:
                    counts['reversal'] += 1
                else:
                    intervals.append(dt)
                    if dt > gap_factor * expected_period_s:
                        counts['gap'] += 1
            previous = t
        median = statistics.median(intervals) if intervals else None
        mad = statistics.median(abs(x - median) for x in intervals) if intervals else None
        result[stream] = dict(samples=len(records), **counts,
                              median_interval_s=median, interval_mad_s=mad)
    return result


def read_csv(path):
    with open(path, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        if not {'stream', 'timestamp_s', 'value'}.issubset(reader.fieldnames or []):
            raise ValueError('required columns: stream,timestamp_s,value')
        return list(reader)


def demo_rows():
    # Independent synthetic temperature logger; faults are known by construction.
    times = [0, 1, 2, 2, 3, 6, 5, 6, 'nan', 8, 9]
    return [dict(stream='temperature', timestamp_s=t,
                 value='nan' if i == 7 else 20 + i / 10)
            for i, t in enumerate(times)]


class Tests(unittest.TestCase):
    def test_faults(self):
        r = audit(demo_rows(), 1)['temperature']
        self.assertEqual([r[k] for k in ('samples', 'duplicate', 'reversal', 'gap',
                                        'invalid_timestamp', 'invalid_value')],
                         [11, 1, 1, 1, 1, 1])
        self.assertEqual(r['median_interval_s'], 1)
        self.assertEqual(r['interval_mad_s'], 0)

    def test_clean_and_independent_streams(self):
        rows = [dict(stream=s, timestamp_s=i, value=20) for i in range(5)
                for s in ('a', 'b')]
        r = audit(rows, 1)
        self.assertEqual(set(r), {'a', 'b'})
        for stream in r.values():
            self.assertEqual(stream['samples'], 5)
            self.assertEqual(sum(stream[k] for k in ('duplicate', 'reversal', 'gap',
                                                     'invalid_timestamp', 'invalid_value')), 0)

    def test_empty_and_invalid_parameters(self):
        self.assertEqual(audit([], 1), {})
        for period in (0, -1, float('nan')):
            with self.assertRaises(ValueError):
                audit([], period)

    def test_csv_schema(self):
        with TemporaryDirectory() as d:
            p = Path(d) / 'log.csv'
            p.write_text('stream,timestamp_s,value\na,0,20\na,1,21\n')
            self.assertEqual(audit(read_csv(p), 1)['a']['samples'], 2)
            p.write_text('wrong,header\na,b\n')
            with self.assertRaises(ValueError):
                read_csv(p)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('csv', nargs='?')
    parser.add_argument('--period', type=float, default=1.0)
    parser.add_argument('--test', action='store_true')
    args = parser.parse_args()
    if args.test:
        suite = unittest.defaultTestLoader.loadTestsFromTestCase(Tests)
        result = unittest.TextTestRunner(verbosity=2).run(suite)
        raise SystemExit(not result.wasSuccessful())
    rows = read_csv(args.csv) if args.csv else demo_rows()
    print(json.dumps(audit(rows, args.period), indent=2, allow_nan=False))


if __name__ == '__main__':
    main()
