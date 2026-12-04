"""Transparent, local CSV lead scoring for a sample B2B SaaS ICP."""
import argparse
import csv
from pathlib import Path

REQUIRED = ('company', 'industry', 'employees', 'region', 'signal')
TARGET_INDUSTRIES = {'saas', 'software', 'it services'}
TARGET_REGIONS = {'nigeria', 'united kingdom', 'ghana'}
SIGNALS = {'hiring': 20, 'funding': 20, 'expansion': 20, 'none': 0}


def score(row):
    """Return a score, priority and an explanation; missing data earns no points."""
    points = 0
    reasons = []
    if row['industry'].strip().lower() in TARGET_INDUSTRIES:
        points += 30
        reasons.append('industry +30')
    try:
        employees = int(row['employees'])
    except (ValueError, TypeError):
        employees = 0
    if 10 <= employees <= 200:
        points += 30
        reasons.append('company size +30')
    if row['region'].strip().lower() in TARGET_REGIONS:
        points += 20
        reasons.append('region +20')
    signal = SIGNALS.get(row['signal'].strip().lower(), 0)
    if signal:
        points += signal
        reasons.append('buying signal +20')
    priority = 'high' if points >= 80 else 'medium' if points >= 50 else 'low'
    return points, priority, '; '.join(reasons) or 'no matching criteria'


def run(source, destination):
    if Path(source).resolve() == Path(destination).resolve():
        raise ValueError('Input and output paths must differ.')
    with open(source, newline='', encoding='utf-8-sig') as f:
        reader = csv.DictReader(f)
        fields = reader.fieldnames or []
        if not set(REQUIRED).issubset(fields):
            raise ValueError('Required columns: ' + ', '.join(REQUIRED))
        output_fields = ['score', 'priority', 'score_reasons']
        if set(output_fields).intersection(fields):
            raise ValueError('Input already contains scoring output columns.')
        rows = []
        for line, row in enumerate(reader, start=2):
            if None in row or any(row[k] is None for k in REQUIRED):
                raise ValueError(f'Malformed CSV row at line {line}.')
            points, priority, reasons = score(row)
            rows.append({**row, 'score': points, 'priority': priority, 'score_reasons': reasons})
    rows.sort(key=lambda r: r['score'], reverse=True)
    with open(destination, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=fields + output_fields)
        writer.writeheader()
        writer.writerows(rows)
    return len(rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input_csv')
    parser.add_argument('output_csv')
    args = parser.parse_args()
    try:
        count = run(args.input_csv, args.output_csv)
    except (OSError, ValueError) as error:
        parser.exit(1, f'Error: {error}\n')
    print(f'Scored {count} companies. Results: {args.output_csv}')


if __name__ == '__main__':
    main()
