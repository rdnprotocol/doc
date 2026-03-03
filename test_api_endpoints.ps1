$endpoints = @(
    "https://xmon.mn/api/translate",
    "https://xmon.mn/api/converter",
    "https://xmon.mn/api/cyrillic",
    "https://xmon.mn/api/mongolian",
    "https://xmon.mn/api/text/convert"
)

$headers = @{"Content-Type"="application/json"}
$body = '{"text":"сайн байна уу"}'

foreach ($endpoint in $endpoints) {
    Write-Host "`n======================================`n"
    Write-Host "Testing: $endpoint"
    try {
        $response = Invoke-WebRequest -Uri $endpoint -Method POST -Headers $headers -Body $body -ErrorAction Stop
        Write-Host "SUCCESS! Status: $($response.StatusCode)"
        Write-Host "Content: $($response.Content)"
        break
    } catch {
        Write-Host "Status: $($_.Exception.Response.StatusCode.value__) - Not found or error"
    }
}
