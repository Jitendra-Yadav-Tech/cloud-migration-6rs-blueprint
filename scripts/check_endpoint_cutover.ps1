<#
.SYNOPSIS
    Verifies HTTP health and TLS status across Azure Front Door / App Gateway endpoints during cutover.
#>
[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)]
    [string[]]$Endpoints
)

$ErrorActionPreference = "Stop"

foreach ($url in $Endpoints) {
    try {
        $resp = Invoke-WebRequest -Uri $url -Method Head -TimeoutSec 10 -UseBasicParsing
        Write-Output "PASS: $url returned HTTP $($resp.StatusCode)"
    }
    catch {
        throw "FAIL: $url health check failed — $($_.Exception.Message)"
    }
}
