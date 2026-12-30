# Script to fix navigation headers on service detail pages
$servicePages = @(
    "core\templates\core\service_seo.html",
    "core\templates\core\service_sales.html",
    "core\templates\core\service_ads.html",
    "core\templates\core\service_social.html"
)

# Get the correct header from services.html
$servicesContent = Get-Content "core\templates\core\services.html" -Raw -Encoding UTF8

# Extract the header section (lines 89-91 - the actual header with logo, nav, and closing tag)
$servicesLines = Get-Content "core\templates\core\services.html" -Encoding UTF8
$headerLines = $servicesLines[88..90] -join "`n"

Write-Host "Correct header extracted from services.html"
Write-Host "Header length: $($headerLines.Length) characters"

# Process each service detail page
foreach ($page in $servicePages) {
    $filePath = "C:\Users\city\corelink digital\$page"
    
    if (-not (Test-Path $filePath)) {
        Write-Host "File not found: $filePath"
        continue
    }
    
    Write-Host "`nProcessing: $page"
    
    $content = Get-Content $filePath -Raw -Encoding UTF8
    $lines = Get-Content $filePath -Encoding UTF8
    
    # Find header start and end
    $headerStart = -1
    $headerEnd = -1
    for ($i = 0; $i -lt $lines.Count; $i++) {
        if ($lines[$i] -match '<header>') {
            $headerStart = $i
        }
        if ($lines[$i] -match '</header>' -and $headerStart -ge 0) {
            $headerEnd = $i
            break
        }
    }
    
    if ($headerStart -ge 0 -and $headerEnd -ge 0) {
        Write-Host "  Found old header at lines $headerStart-$headerEnd"

        # Replace the old header with the correct one
        $newLines = $lines[0..($headerStart-1)] + @($headerLines) + $lines[($headerEnd+1)..($lines.Count-1)]
        $newContent = $newLines -join "`n"

        # Save the file
        $newContent | Out-File $filePath -Encoding UTF8 -NoNewline
        Write-Host "  Header replaced successfully"
    } else {
        Write-Host "  Could not find header in file"
    }
}

Write-Host "Script completed"
