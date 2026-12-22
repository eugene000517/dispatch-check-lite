"""Tests use fictional rows only."""

from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from dispatch_check import read_csv, report


HERE = Path(__file__).resolve().parent
HEADER = "order,sku,qty\n"


class DispatchTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.orders = Path(temp.name) / "orders.csv"
        self.dispatch = Path(temp.name) / "dispatch.csv"

    def run_cli(self, orders, dispatch):
        return subprocess.run(
            [sys.executable, "-B", "-X", "utf8", str(HERE / "dispatch_check.py"),
             str(orders), str(dispatch)],
            capture_output=True, encoding="utf-8", timeout=10, check=False
        )

    def compare(self, orders, dispatch):
        self.orders.write_text(HEADER + orders, encoding="utf-8")
        self.dispatch.write_text(HEADER + dispatch, encoding="utf-8")
        return report(read_csv(self.orders), read_csv(self.dispatch))

    def test_example_same_totals_but_three_keys_need_review(self):
        result = self.run_cli(HERE / "orders.csv", HERE / "dispatch.csv")
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertIn("ordered=24 shipped=24 shortage=3 excess=3", result.stdout)
        self.assertIn("[SHORT 3] order='PO-701' sku='TEA-01'", result.stdout)
        self.assertIn("[OVER 3] order='PO-701' sku='CUP-02'", result.stdout)
        self.assertIn("[REPEATED] order='PO-702' sku='BAG-03'", result.stdout)
        self.assertIn("order_rows=4 dispatch_rows=4,5", result.stdout)
        self.assertIn("review=3 repeated=1", result.stdout)

    def test_match_utf8_bom_quoted_comma_and_outer_spaces(self):
        self.orders.write_bytes('\ufefforder,sku,qty\r\n001,"차,녹차",2\r\n'.encode())
        self.dispatch.write_text(HEADER + ' 001 ,"차,녹차",02\n', encoding="utf-8")
        before = [p.read_bytes() for p in (self.orders, self.dispatch)]
        result = self.run_cli(self.orders, self.dispatch)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("MATCH", result.stdout)
        self.assertEqual(before, [p.read_bytes() for p in (self.orders, self.dispatch)])

    def test_missing_and_extra_keep_order_sku_and_leading_zero(self):
        text, code = self.compare("001,A,2\n001,B,5\n", "1,A,2\n001,b,5\n")
        self.assertEqual(code, 1)
        self.assertIn("[MISSING 2] order='001' sku='A'", text)
        self.assertIn("[EXTRA 2] order='1' sku='A'", text)
        self.assertIn("order_rows=- dispatch_rows=2", text)
        self.assertIn("order_rows=2 dispatch_rows=-", text)
        self.assertIn("shortage=7 excess=7", text)

    def test_both_sides_repeated_and_short(self):
        text, code = self.compare("P,A,3\nP,A,5\n", "P,A,2\nP,A,4\n")
        self.assertEqual(code, 1)
        self.assertIn("[SHORT 2, REPEATED]", text)
        self.assertIn("ordered=8 shipped=6 order_rows=2,3 dispatch_rows=2,3", text)
        self.assertIn("review=1 repeated=1", text)

    def test_split_alone_needs_review(self):
        text, code = self.compare("P,A,1\nP,A,1\n", "P,A,2\n")
        self.assertEqual(code, 1)
        self.assertIn("[REPEATED]", text)
        self.assertIn("shortage=0 excess=0", text)

    def test_header_only_means_no_shipments(self):
        text, code = self.compare("P,A,3\n", "")
        self.assertEqual(code, 1)
        self.assertIn("[MISSING 3]", text)

    def test_bad_quantity_and_blank_keys(self):
        for qty in ("", "0", "00", "-1", "1.5", "2e2", "NaN", "+1", "１"):
            with self.subTest(qty=qty), self.assertRaisesRegex(ValueError, r":2: qty"):
                self.compare(f"P,A,{qty}\n", "")
        for row, name in ((",A,1", "order"), ("P,  ,1", "sku")):
            with self.subTest(key=name), self.assertRaisesRegex(ValueError, f":2: .*{name}"):
                self.compare("", row + "\n")

    def test_malformed_csv_and_encoding(self):
        for data in (b"", b"sku,order,qty\n", b"order,sku,qty\nP,A,\xff\n",
                     b"order,sku,qty\nP,A\n", b"order,sku,qty\n\n",
                     b'order,sku,qty\nP,"A\nB",1\n', b'order,sku,qty\nP,"A,1\n'):
            with self.subTest(csv=data), self.assertRaises(ValueError):
                self.orders.write_bytes(data)
                read_csv(self.orders)

    def test_invalid_row_aborts_before_report(self):
        self.orders.write_text(HEADER + "P,A,1\n", encoding="utf-8")
        self.dispatch.write_text(HEADER + "P,A,2\nP,B,-1\n", encoding="utf-8")
        result = self.run_cli(self.orders, self.dispatch)
        self.assertEqual(result.returncode, 2)
        self.assertEqual(result.stdout, "")
        self.assertIn("dispatch.csv:3: qty", result.stderr)

    def test_missing_file_reports_an_error(self):
        result = self.run_cli(self.orders, self.dispatch)
        self.assertEqual(result.returncode, 2)
        self.assertEqual(result.stdout, "")
        self.assertIn("ERROR", result.stderr)
        self.assertNotIn("Traceback", result.stderr)


if __name__ == "__main__":
    unittest.main()
