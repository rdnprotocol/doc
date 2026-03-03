$headers = @{
    "Content-Type" = "application/json"
    "Authorization" = ""
    "Origin" = "https://xmon.mn"
    "Referer" = "https://xmon.mn/"
}

$body = @{
    "value" = "сайн байна уу"
    "use_traditional_numbers" = $true
    "model_name" = "cyrillic_to_script_v3"
} | ConvertTo-Json

try {
    Write-Host "Testing API endpoint: https://api.xmon.mn/api/v1/ai/cyrillic-to-script"
    Write-Host ""
    Write-Host "Request body:"
    Write-Host $body
    Write-Host ""
    
    $response = Invoke-WebRequest -Uri "https://api.xmon.mn/api/v1/ai/cyrillic-to-script" -Method POST -Headers $headers -Body $body -UseBasicParsing
    
    Write-Host "Status: $($response.StatusCode)"
    Write-Host ""
    Write-Host "Response:"
    Write-Host $response.Content
    
    # Save to file
    $response.Content | Out-File -FilePath "api_response.json" -Encoding utf8
    Write-Host ""
    Write-Host "Response saved to api_response.json"
    
} catch {
    Write-Host "Error: $_"
    if ($_.Exception.Response) {
        $reader = New-Object System.IO.StreamReader($_.Exception.Response.GetResponseStream())
        $reader.BaseStream.Position = 0
        $reader.DiscardBufferedData()
        $responseBody = $reader.ReadToEnd()
        Write-Host "Response body: $responseBody"
    }
}
