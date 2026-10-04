# Utility & Build Scripts

## Purpose

This folder contains Python and PowerShell utility scripts for generating presentation decks, compiling formal Microsoft Word (.docx) deliverables, and executing quality assurance automation.

## Script Catalog

### 1. `generate_presentation.py`
- **Description:** Programmatically builds `05_Defense_Presentation/DailyKhata_Presentation.pptx` using `python-pptx`.
- **Usage:**
  ```powershell
  python scripts/generate_presentation.py
  ```
- **Output:** Builds the 16:9 widescreen presentation deck with embedded speaker notes, multi-column card layouts, and competitor table.

### 2. `generate_docx_exports.py`
- **Description:** Generates formatted Microsoft Word (.docx) deliverables (`DailyKhata_Deliverable_1.docx`, `DailyKhata_Deliverable_2.docx`, and `DailyKhata_Deliverable_3.docx`) from Markdown source files in `01_Deliverable_1/`, `02_Deliverable_2/`, and `03_Deliverable_3/` following the visual formatting standards in `00_Project_Governance/DOCUMENTATION_STANDARD.md`.
- **Usage:**
  ```powershell
  python scripts/generate_docx_exports.py
  ```
- **Output:** Writes compiled Word documents to `exports/`.

### 3. `refresh_docx.ps1`
- **Description:** Automates Microsoft Word COM application to refresh document field codes (Tables of Contents, page numbers, dynamic references) and export high-resolution submission PDF files from the compiled `.docx` files.
- **Usage:**
  ```powershell
  pwsh -File scripts/refresh_docx.ps1
  ```
- **Output:** Updates `.docx` files in `exports/` and generates matching `.pdf` files.
