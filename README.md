# Vemuri H Invoice Processing

A demo invoice-processing application for **Vemuri Industries Pvt Ltd**. Vendors upload PDF or image invoices, Gemini extracts the invoice fields, and a deterministic rules engine decides whether an invoice is approved, needs review, should be rejected, or should be re-uploaded.

The AI only reads invoices. Approvals and rejections are made by explainable rules in `engine.py`.

## Features

- Vendor login and invoice upload
- PDF, JPG, JPEG, and PNG support
- Gemini-powered invoice field extraction
- PO, vendor, GSTIN, bank, goods receipt, duplicate, and tolerance checks
- Reviewer actions: approve, reject, add notes, or escalate to an admin
- Admin settings, vendor, PO, GRN, bank-change, and invoice controls
- Audit log and processing-stage timeline
- SQLite storage and an offline demo mode
- Light and dark interface themes

## Roles

| Role | Access |
| --- | --- |
| Vendor | Upload invoices and view submission status |
| Reviewer | Inspect checks, approve or reject reviews, and request admin decisions |
| Admin | Make bank-detail and configuration decisions and reset demo data |

Demo login password: `vemuri`

- Vendor IDs: `V1`, `V2`, `V3`, or `V4`
- Reviewer: select the **Reviewer** role
- Admin: select the **Admin** role

## Technology

- Python 3
- FastAPI
- Uvicorn
- SQLite
- Starlette session middleware
- Google Gemini API
- HTML, CSS, and JavaScript

## Installation

From the project directory:

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m pip install reportlab pillow
```

The `reportlab` and `pillow` packages support generating the demo invoices and loading the built-in scenarios in offline mode.

## Gemini Configuration

Create a `.env` file in the project root:

```dotenv
GEMINI_API_KEY=your_api_key
GEMINI_MODEL=gemini-3.5-flash-lite
```

Verify the key and model:

```powershell
python check_key.py
```

You can also set the API key as an environment variable.
On Render, add `GEMINI_API_KEY` and `GEMINI_MODEL` in the service's **Environment** settings; a local `.env` file is not deployed with the app. Restart or redeploy after changing either setting.

## Running the Application

```powershell
uvicorn app:app --reload
```

Open <http://127.0.0.1:8000>.

The server initializes `app.db` automatically and restores demo vendors, POs, GRNs, and settings when no data has been initialized.

## Offline Demo Mode

To run without Gemini (for the included demo invoice filenames only):

```powershell
$env:DEMO_OFFLINE="1"
uvicorn app:app --reload
```

Offline mode recognizes the filenames in the `test invoices` and can be used for the built-in demo scenarios. For Gemini processing, make sure `DEMO_OFFLINE` is unset or set to `0`. On Render, remove `DEMO_OFFLINE` from the service environment if it is set.

## Demo Test Invoices

The `test invoices` directory contains 20 invoice PDFs covering approved, review, rejected, and re-upload outcomes.

| Case | Expected outcome |
| --- | --- |
| `01_happy_path.pdf` | Approved |
| `02_perfect_acme.pdf` | Approved |
| `03_perfect_nova.pdf` | Approved |
| `04_bank_account_changed.pdf` | Review |
| `05_partial_delivery.pdf` | Rejected |
| `06_late_delivery.pdf` | Review |
| `07_rupee_tolerance_cap.pdf` | Review |
| `08_over_review_limit.pdf` | Rejected |
| `09_missing_invoice_number.pdf` | Rejected |
| `10_blurry_low_confidence.pdf` | Re-upload |
| `11_unapproved_vendor.pdf` | Rejected |
| `12_lookalike_vendor.pdf` | Review |
| `13_po_owned_by_another_vendor.pdf` | Review |
| `14_closed_po.pdf` | Rejected |
| `15_unknown_po.pdf` | Rejected |
| `16_totals_mismatch.pdf` | Rejected |
| `17_wrong_bill_to.pdf` | Review |
| `18_exact_duplicate.pdf` | Rejected |
| `19_eleven_invoices_on_po.pdf` | Review |
| `20_wrong_vendor_uploader.pdf` | Review |

Detailed setup conditions are listed in `test invoices/TEST_CASES.txt`.

## Testing the Rules Engine

Run the deterministic scenarios without Gemini:

```powershell
python test_engine.py
```

The command should print `PASS` for every scenario.

To extract and evaluate a real invoice directly:

```powershell
python reader.py "test invoices\01_happy_path.pdf"
```

## Project Structure

```text
app.py                       FastAPI application and API routes
engine.py                    Deterministic invoice rules engine
reader.py                    Gemini invoice extraction
data.py                      Demo vendors, POs, GRNs, and settings
test_engine.py               Rules-engine scenarios
check_key.py                 Gemini API key/model check
make_invoices.py             Demo PDF and image generator
make_test_invoices_2.py      Demo scenario PDF generator
static/                      Login and role-specific web interfaces
test invoices/               Demo invoice PDFs and test notes
app.db                       SQLite database
uploads/                     Uploaded invoice files
```

## Environment Variables

| Variable | Default | Purpose |
| --- | --- | --- |
| `GEMINI_API_KEY` | None | Google Gemini API key |
| `GEMINI_MODEL` | `gemini-3.5-flash-lite` | Gemini model used for extraction |
| `DEMO_OFFLINE` | `0` | Set to `1` to use built-in demo extraction |
| `DEMO_PASSWORD` | `vemuri` | Login password |
| `SESSION_SECRET` | `dev-secret-change-me` | Signed-session secret |
| `DB_PATH` | `app.db` | SQLite database path |
| `STAGE_PACE` | `0.25` | Seconds between processing-stage updates |

For a real deployment, replace the demo session secret and password, and provide an appropriate database and file-storage strategy.
