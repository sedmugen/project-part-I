# PowerShell script to update fields, refresh TOC and page numbers for the proposal and export PDF
$docxPath = (Resolve-Path "04_Proposal/DailyKhata_Project_Proposal.docx").Path
$pdfPath = [System.IO.Path]::ChangeExtension($docxPath, ".pdf")

Write-Output "Starting Microsoft Word COM Automation for Proposal Document..."
$word = New-Object -ComObject Word.Application
$word.Visible = $false
$word.DisplayAlerts = 0

try {
    Write-Output "Processing $docxPath..."
    $doc = $word.Documents.Open($docxPath)
    
    # Update main story fields (including TOC)
    $doc.Fields.Update()
    
    # Update headers and footers across all sections
    foreach ($section in $doc.Sections) {
        foreach ($hdr in $section.Headers) {
            if ($hdr.Exists) {
                $hdr.Range.Fields.Update()
            }
        }
        foreach ($ftr in $section.Footers) {
            if ($ftr.Exists) {
                $ftr.Range.Fields.Update()
            }
        }
    }
    
    # Repaginate to compute final page numbers
    $doc.Repaginate()
    $pageCount = $doc.ComputeStatistics(2) # 2 = wdStatisticPages
    Write-Output "  Page count for DailyKhata_Project_Proposal.docx: $pageCount"
    
    # Save updated DOCX
    $doc.Save()
    
    # Export PDF
    $doc.ExportAsFixedFormat($pdfPath, 17) # 17 = wdExportFormatPDF
    Write-Output "  Exported PDF: $pdfPath"
    
    $doc.Close()
}
finally {
    $word.Quit()
    [System.Runtime.Interopservices.Marshal]::ReleaseComObject($word) | Out-Null
    [System.GC]::Collect()
    [System.GC]::WaitForPendingFinalizers()
    Write-Output "Word COM closed cleanly."
}
