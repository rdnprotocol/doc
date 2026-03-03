$headers = @{"Content-Type"="application/json"}
$body = '{"text":"сайн байна уу"}'

try {
    $response = Invoke-WebRequest -Uri "https://xmon.mn/api/convert" -Method POST -Headers $headers -Body $body
    Write-Host "Status: $($response.StatusCode)"
    Write-Host "Content: $($response.Content)"
} catch {
    Write-Host "Error: $_"
    Write-Host "Status: $($_.Exception.Response.StatusCode.value__)"
}
