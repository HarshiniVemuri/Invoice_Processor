"""Generate a PDF for every scenario covered by test_engine.py."""
from pathlib import Path

from make_invoices import M, save_pdf

SCEN = [
    ("01_happy_path.pdf", M("V2", "7790", "Steel plate", 50, 2200, "BS-1001")),
    ("02_perfect_acme.pdf", M("V1", "7850", "Bearing set", 40, 4800, "INV-3001")),
    ("03_perfect_nova.pdf", M("V4", "7860", "Carton box", 60, 350, "NP-120")),
    ("04_bank_account_changed.pdf", M("V1", "7781", "Bearing set", 100, 4800, "INV-2041",
                                      bank_name="ICICI", bank_account="012345677305", bank_ifsc="ICIC0001234")),
    ("05_partial_delivery.pdf", M("V4", "7802", "Carton box", 100, 350, "NP-077")),
    ("06_late_delivery.pdf", M("V3", "7810", "Rice bag 25kg", 200, 1450, "KF-310")),
    ("07_rupee_tolerance_cap.pdf", M("V2", "7820", "Hydraulic pump", 10, 50080, "BS-1010")),
    ("08_over_review_limit.pdf", M("V2", "7790", "Steel plate", 50, 2240, "BS-1002")),
    ("09_missing_invoice_number.pdf", M("V2", "7790", "Steel plate", 50, 2200, None)),
    ("10_blurry_low_confidence.pdf", M("V2", "7790", "Steel plate", 50, 2200, "BS-1004")),
    ("11_unapproved_vendor.pdf", M("V1", "7781", "Bearing set", 100, 4800, "ZT-12",
                                   vendor_name="Zed Traders", vendor_gstin="36AAAZT1111Z1Z4")),
    ("12_lookalike_vendor.pdf", M("V1", "7781", "Bearing set", 100, 4800, "INV-2050",
                                  vendor_name="Acrne Private Limited")),
    ("13_po_owned_by_another_vendor.pdf", M("V1", "7790", "Steel plate", 50, 2200, "INV-2060")),
    ("14_closed_po.pdf", M("V1", "7770", "Bearing set", 50, 4800, "INV-1990")),
    ("15_unknown_po.pdf", M("V2", "9999", "Steel plate", 50, 2200, "BS-1005")),
    ("16_totals_mismatch.pdf", M("V2", "7790", "Steel plate", 50, 2200, "BS-1006", total=999999)),
    ("17_wrong_bill_to.pdf", M("V2", "7790", "Steel plate", 50, 2200, "BS-1007",
                               buyer_name="Other Corp Ltd", buyer_gstin="27AAACO1111A1Z5")),
    ("18_exact_duplicate.pdf", M("V2", "7790", "Steel plate", 50, 2200, "BS-1001")),
    ("19_eleven_invoices_on_po.pdf", M("V2", "7790", "Steel plate", 50, 2200, "BS-1011")),
    ("20_wrong_vendor_uploader.pdf", M("V2", "7790", "Steel plate", 50, 2200, "BS-1012")),
]

CASES = [
    ("approved", "Standard invoice; upload with the matching vendor account."),
    ("approved", "Fresh PO and exact match."),
    ("approved", "Fresh PO and exact match."),
    ("review", "Bank account differs; Admin approval is required before payment."),
    ("rejected", "Invoice bills 100 units although only 80 were received."),
    ("review", "Late delivery; reviewer sees the suggested penalty."),
    ("review", "Small overage exceeds the rupee auto-approval cap."),
    ("rejected", "Overage exceeds the review tolerance."),
    ("rejected", "Required invoice number is absent."),
    ("reupload", "Simulated low read confidence; ask vendor for a clearer copy."),
    ("rejected", "Vendor is not on the approved list."),
    ("review", "Vendor name resembles an approved supplier but is not an exact match."),
    ("review", "PO belongs to a different approved vendor."),
    ("rejected", "PO is closed."),
    ("rejected", "PO number does not exist."),
    ("rejected", "Line subtotal and invoice total do not reconcile."),
    ("review", "Bill-to entity does not match the buyer."),
    ("rejected", "Upload 01_happy_path.pdf first; this repeats its vendor, number, date and total."),
    ("review", "Seed 10 active invoices for Beta Supplies on PO 7790 before upload."),
    ("review", "Upload while signed in as Acme (V1), although this invoice is from Beta (V2)."),
]

OUTPUT = Path(__file__).parent / "test invoices 2"


def main():
    OUTPUT.mkdir(exist_ok=True)
    for (filename, invoice), (expected, note) in zip(SCEN, CASES):
        save_pdf(invoice, str(OUTPUT / filename))

    lines = ["Test invoice suite 2", "====================", ""]
    for (filename, _), (expected, note) in zip(SCEN, CASES):
        lines.append(f"{filename} | expected: {expected} | {note}")
    (OUTPUT / "TEST_CASES.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Created {len(SCEN)} PDFs and TEST_CASES.txt in {OUTPUT}")


if __name__ == "__main__":
    main()
