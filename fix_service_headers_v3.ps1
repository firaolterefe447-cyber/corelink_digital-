# Script to fix navigation headers on service detail pages
$servicePages = @(
    "core\templates\core\service_seo.html",
    "core\templates\core\service_sales.html",
    "core\templates\core\service_ads.html",
    "core\templates\core\service_social.html"
)

# Get the correct header lines from services.html
$servicesLines = Get-Content "core\templates\core\services.html" -Encoding UTF8
$correctLine89 = $servicesLines[88]  # The full header line with logo and closing </a>
$correctLine90 = $servicesLines[89]  # The nav line
$correctLine91 = $servicesLines[90]  # The button and closing header

Write-Host "Correct header lines extracted from services.html"

# Process each service detail page
foreach ($page in $servicePages) {
    $filePath = "C:\Users\city\corelink digital\$page"
    
    if (-not (Test-Path $filePath)) {
        Write-Host "File not found: $filePath"
        continue
    }
    
    Write-Host "`nProcessing: $page"
    
    $lines = Get-Content $filePath -Encoding UTF8
    
    # Replace lines 89-91 with the correct header lines
    $lines[88] = $correctLine89
    $lines[89] = $correctLine90
    $lines[90] = $correctLine91
    
    # Save the file
    $lines | Out-File $filePath -Encoding UTF8
    Write-Host "  Header replaced successfully"
}

Write-Host "Script completed"
