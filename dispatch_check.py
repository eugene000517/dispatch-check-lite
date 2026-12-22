"""Dispatch Check Lite. Compare orders and dispatch quantities using local CSV files."""

import argparse
import csv
from dataclasses import dataclass, field
from pathlib import Path
import sys


HEADER = ["order", "sku", "qty"]


@dataclass
class Entry:
    qty: int = 0
    rows: list[int] = field(default_factory=list)


Ledger = dict[tuple[str, str], Entry]


def read_csv(path: Path) -> Ledger:
    ledger: Ledger = {}
    with path.open("r", encoding="utf-8-sig", newline="") as stream:
        reader = csv.reader(stream, strict=True)
        try:
            if next(reader, None) != HEADER:
                raise ValueError(f"{path}:1: expected header order,sku,qty")
            for row in reader:
                line = reader.line_num
                if len(row) != 3:
                    raise ValueError(f"{path}:{line}: expected 3 fields")
                if any("\r" in cell or "\n" in cell for cell in row):
                    raise ValueError(f"{path}:{line}: multiline fields are not supported")
                order, sku, qty = (cell.strip() for cell in row)
                for name, value in (("order", order), ("sku", sku)):
                    if not value or not value.isprintable():
                        raise ValueError(f"{path}:{line}: empty or invalid {name}")
                if not (qty.isascii() and qty.isdecimal() and qty.strip("0")):
                    raise ValueError(f"{path}:{line}: qty must be a positive integer")
                try:
                    units = int(qty)
                except ValueError as exc:
                    raise ValueError(f"{path}:{line}: qty exceeds Python's digit limit") from exc
                entry = ledger.setdefault((order, sku), Entry())
                entry.qty += units
                entry.rows.append(line)
        except UnicodeDecodeError as exc:
            raise ValueError(f"{path}: invalid UTF-8") from exc
        except csv.Error as exc:
            raise ValueError(f"{path}:{reader.line_num}: malformed CSV ({exc})") from exc
    return ledger


def row_numbers(entry: Entry) -> str:
    return ",".join(map(str, entry.rows)) or "-"


def report(orders: Ledger, dispatch: Ledger) -> tuple[str, int]:
    lines = ["Dispatch Check Lite"]
    shortage = excess = repeated = review = 0
    keys = orders.keys() | dispatch.keys()
    for order, sku in sorted(keys):
        requested = orders.get((order, sku), Entry())
        shipped = dispatch.get((order, sku), Entry())
        delta = shipped.qty - requested.qty
        flags = []
        if delta < 0:
            shortage += -delta
            flags.append(f"SHORT {-delta}" if shipped.rows else f"MISSING {-delta}")
        elif delta > 0:
            excess += delta
            flags.append(f"OVER {delta}" if requested.rows else f"EXTRA {delta}")
        if len(requested.rows) > 1 or len(shipped.rows) > 1:
            repeated += 1
            flags.append("REPEATED")
        if not flags:
            continue
        review += 1
        lines.append(
            f"[{', '.join(flags)}] order={order!r} sku={sku!r} "
            f"ordered={requested.qty} shipped={shipped.qty} "
            f"order_rows={row_numbers(requested)} dispatch_rows={row_numbers(shipped)}"
        )

    lines.append(
        f"Units: ordered={sum(e.qty for e in orders.values())} "
        f"shipped={sum(e.qty for e in dispatch.values())} "
        f"shortage={shortage} excess={excess}"
    )
    lines.append(f"Keys: total={len(keys)} review={review} repeated={repeated}")
    lines.append("REVIEW" if review else "MATCH")
    return "\n".join(lines), int(bool(review))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("orders", type=Path, help="ordered quantities (order,sku,qty)")
    parser.add_argument("dispatch", type=Path, help="shipped quantities (order,sku,qty)")
    args = parser.parse_args()
    try:
        output, status = report(read_csv(args.orders), read_csv(args.dispatch))
    except (OSError, ValueError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    print(output)
    return status


if __name__ == "__main__":
    sys.stdout.reconfigure(errors="backslashreplace")
    sys.stderr.reconfigure(errors="backslashreplace")
    raise SystemExit(main())
