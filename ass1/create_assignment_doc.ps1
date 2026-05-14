$ErrorActionPreference = "Stop"

$base = Split-Path -Parent $MyInvocation.MyCommand.Path
$docxPath = Join-Path $base "Assignment_1_Data_Exploration_and_Visualization.docx"
$pdfPath = Join-Path $base "Assignment_1_Data_Exploration_and_Visualization.pdf"
$charts = Join-Path $base "charts"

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

    function Add-Chart {
        param([string]$Filename, [string]$Caption)
        $path = Join-Path $charts $Filename
        Add-Paragraph -Text $Caption -Size 11 -Bold $true -SpaceAfter 4
        $shape = $script:selection.InlineShapes.AddPicture($path)
        $shape.LockAspectRatio = $true
        if ($shape.Width -gt 420) {
            $shape.Width = 420
        }
        $script:selection.TypeParagraph()
    }

    Add-Paragraph -Text "Assignment 1" -Size 12 -Bold $true -SpaceAfter 2
    Add-Paragraph -Text "Data Exploration and Visualization" -Size 22 -Bold $true -SpaceAfter 10
    Add-Paragraph -Text "This assignment explores and visualizes two datasets: a sales transaction dataset and a student performance dataset. The analysis includes basic data inspection, summary statistics, visualizations, observations, and conclusions." -Size 11 -SpaceAfter 12

    Add-Heading -Text "Objective" -Level 1
    Add-Paragraph -Text "The objective is to understand how exploratory data analysis converts raw data into meaningful information through summaries, patterns, relationships, and visual charts."

    Add-Heading -Text "Dataset 1: Sales Data" -Level 1
    Add-Heading -Text "Dataset Overview" -Level 2
    Add-Bullets @(
        "File used: sales_data_sample.csv",
        "Rows: 2823",
        "Columns: 25",
        "Important columns: ORDERNUMBER, QUANTITYORDERED, PRICEEACH, SALES, ORDERDATE, PRODUCTLINE, COUNTRY, DEALSIZE",
        "The dataset contains product order details, customer geography, deal size, and sales amount."
    )

    Add-Heading -Text "Sales Data Visualizations" -Level 2
    Add-Chart -Filename "sales_top_countries.png" -Caption "Figure 1: Top 10 countries by sales"
    Add-Chart -Filename "sales_by_product_line.png" -Caption "Figure 2: Sales by product line"
    Add-Chart -Filename "sales_monthly_trend.png" -Caption "Figure 3: Monthly sales trend"
    Add-Chart -Filename "sales_deal_size_distribution.png" -Caption "Figure 4: Deal size distribution"
    Add-Chart -Filename "sales_correlation_heatmap.png" -Caption "Figure 5: Correlation heatmap for numeric sales variables"

    Add-Heading -Text "Sales Data Observations" -Level 2
    Add-Bullets @(
        "USA contributes the highest sales among all countries.",
        "Classic Cars is the strongest product line by revenue.",
        "Medium is the most common deal size in the dataset.",
        "Sales fluctuate month by month, which suggests changes in seasonal demand and order timing.",
        "The correlation heatmap shows that SALES is closely connected with quantity ordered and item price."
    )

    Add-Heading -Text "Dataset 2: Student Performance Data" -Level 1
    Add-Heading -Text "Dataset Overview" -Level 2
    Add-Bullets @(
        "File used: StudentsPerformance.csv",
        "Rows: 1000",
        "Columns: 8 original columns plus calculated average score",
        "Important columns: gender, race/ethnicity, parental level of education, lunch, test preparation course, math score, reading score, writing score",
        "The dataset contains student demographic attributes and academic scores in three subjects."
    )

    Add-Heading -Text "Student Data Visualizations" -Level 2
    Add-Chart -Filename "students_scores_by_gender.png" -Caption "Figure 6: Average subject scores by gender"
    Add-Chart -Filename "students_test_preparation_boxplot.png" -Caption "Figure 7: Average score by test preparation course"
    Add-Chart -Filename "students_parental_education.png" -Caption "Figure 8: Average score by parental education"
    Add-Chart -Filename "students_reading_writing_scatter.png" -Caption "Figure 9: Reading score vs writing score"
    Add-Chart -Filename "students_correlation_heatmap.png" -Caption "Figure 10: Student score correlation heatmap"

    Add-Heading -Text "Student Data Observations" -Level 2
    Add-Bullets @(
        "Students who completed the test preparation course perform better on average than students who did not complete it.",
        "Reading and writing scores show a strong positive relationship.",
        "Parental education level appears related to student average score.",
        "Subject-wise comparison by gender helps identify performance differences across math, reading, and writing.",
        "The correlation heatmap confirms that the three academic scores are strongly related."
    )

    Add-Heading -Text "Conclusion" -Level 1
    Add-Paragraph -Text "The sales dataset shows how visualization can reveal business patterns across geography, products, months, and deal sizes. The student performance dataset shows how education-related factors and preparation habits are associated with academic outcomes. Together, the two datasets demonstrate the value of data exploration and visualization for understanding trends, relationships, and practical insights."

    Add-Heading -Text "Files Submitted" -Level 1
    Add-Bullets @(
        "data_exploration_visualization.py",
        "assignment1_report.md",
        "Assignment_1_Data_Exploration_and_Visualization.docx",
        "charts folder containing all generated visualizations"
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
