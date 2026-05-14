$ErrorActionPreference = "Stop"

$base = Split-Path -Parent $MyInvocation.MyCommand.Path
$docxPath = Join-Path $base "Assignment_2_Data_Cleaning_and_Pre_Processing.docx"
$pdfPath = Join-Path $base "Assignment_2_Data_Cleaning_and_Pre_Processing.pdf"

$word = $null
try {
    $word = New-Object -ComObject Word.Application
    $word.Visible = $false
    $word.DisplayAlerts = 0
    $doc = $word.Documents.Add()
    $selection = $word.Selection

    $doc.PageSetup.TopMargin = 72
    $doc.PageSetup.BottomMargin = 72
    $doc.PageSetup.LeftMargin = 72
    $doc.PageSetup.RightMargin = 72

    function Add-Paragraph {
        param(
            [string]$Text,
            [int]$Size = 11,
            [bool]$Bold = $false,
            [int]$SpaceAfter = 6
        )
        $script:selection.Font.Name = "Calibri"
        $script:selection.Font.Size = $Size
        $script:selection.Font.Bold = if ($Bold) { 1 } else { 0 }
        $script:selection.ParagraphFormat.SpaceAfter = $SpaceAfter
        $script:selection.TypeText($Text)
        $script:selection.TypeParagraph()
    }

    function Add-Heading {
        param([string]$Text, [int]$Level = 1)
        $size = if ($Level -eq 1) { 16 } elseif ($Level -eq 2) { 13 } else { 12 }
        Add-Paragraph -Text $Text -Size $size -Bold $true -SpaceAfter 8
    }

    function Add-Bullets {
        param([string[]]$Items)
        $script:selection.Range.ListFormat.ApplyBulletDefault()
        foreach ($item in $Items) {
            $script:selection.TypeText($item)
            $script:selection.TypeParagraph()
        }
        $script:selection.Range.ListFormat.RemoveNumbers()
        $script:selection.TypeParagraph()
    }

    Add-Paragraph -Text "Assignment 2" -Size 12 -Bold $true -SpaceAfter 2
    Add-Paragraph -Text "Data Cleaning and Pre Processing" -Size 22 -Bold $true -SpaceAfter 10
    Add-Paragraph -Text "This assignment performs data cleaning and preprocessing on two datasets: a sales transaction dataset and a student performance dataset. The work includes missing value handling, duplicate removal, type conversion, categorical standardization, and feature creation." -Size 11 -SpaceAfter 12

    Add-Heading -Text "Objective" -Level 1
    Add-Paragraph -Text "The objective is to prepare raw datasets for accurate analysis by correcting inconsistencies, improving data quality, and converting the data into a clean structure."

    Add-Heading -Text "Dataset 1: Sales Data" -Level 1
    Add-Heading -Text "Dataset Overview" -Level 2
    Add-Bullets @(
        "File used: sales_data_sample.csv",
        "Original rows: 2823",
        "Original columns: 25",
        "Original missing values: 5157",
        "Duplicate rows: 0",
        "Cleaned output: cleaned_data/sales_data_cleaned.csv"
    )

    Add-Heading -Text "Sales Data Cleaning Steps" -Level 2
    Add-Bullets @(
        "Standardized column names to lowercase.",
        "Removed duplicate records.",
        "Converted ORDERDATE into datetime format.",
        "Converted quantity, price, sales, quarter, month, year, and MSRP fields into numeric format.",
        "Trimmed extra spaces from text values.",
        "Filled optional address fields with Not Available.",
        "Removed records missing required transaction values.",
        "Created year, month, quarter, revenue per unit, and discount from MSRP features."
    )

    Add-Heading -Text "Dataset 2: Student Performance Data" -Level 1
    Add-Heading -Text "Dataset Overview" -Level 2
    Add-Bullets @(
        "File used: StudentsPerformance.csv",
        "Original rows: 1000",
        "Original columns: 8",
        "Original missing values: 0",
        "Duplicate rows: 0",
        "Cleaned output: cleaned_data/students_performance_cleaned.csv"
    )

    Add-Heading -Text "Student Data Cleaning Steps" -Level 2
    Add-Bullets @(
        "Standardized column names into lowercase snake_case format.",
        "Removed duplicate records.",
        "Converted score columns into numeric data types.",
        "Validated score values by clipping them to the 0 to 100 range.",
        "Filled missing numeric values with median scores.",
        "Cleaned categorical values by trimming spaces and converting text to lowercase.",
        "Filled missing categorical values with the most frequent category.",
        "Created average score, total score, pass/fail result, and test preparation flag features."
    )

    Add-Heading -Text "Importance of Data Cleaning and Preprocessing" -Level 1
    Add-Paragraph -Text "Data cleaning improves dataset quality by correcting missing, duplicate, inconsistent, or wrongly typed values. Preprocessing converts raw data into a more usable format, making it easier to analyze and reducing errors during visualization, reporting, or machine learning."

    Add-Heading -Text "Conclusion" -Level 1
    Add-Paragraph -Text "Both datasets were cleaned and preprocessed successfully. The sales dataset was prepared by fixing date and numeric fields, handling missing address information, and adding useful business features. The student dataset was prepared by standardizing categorical values, validating score fields, and creating academic performance features."

    Add-Heading -Text "Files Submitted" -Level 1
    Add-Bullets @(
        "data_cleaning_preprocessing.py",
        "assignment2_report.md",
        "Assignment_2_Data_Cleaning_and_Pre_Processing.docx",
        "Assignment_2_Data_Cleaning_and_Pre_Processing.pdf",
        "cleaned_data folder containing both cleaned CSV files"
    )

    $doc.SaveAs2($docxPath, 16)
    $doc.ExportAsFixedFormat($pdfPath, 17)
    $doc.Close()
    Write-Output "DOCX saved: $docxPath"
    Write-Output "PDF saved: $pdfPath"
}
finally {
    if ($word -ne $null) {
        $word.Quit()
    }
}
