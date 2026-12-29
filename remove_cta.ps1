$content = Get-Content 'C:\Users\city\corelink digital\core\templates\core\index.html' -Raw
$content = $content -replace '<section class="dark g" style="text-align:center;">.*?</section>', ''
Set-Content 'C:\Users\city\corelink digital\core\templates\core\index.html' -Value $content
