# Read-only connectivity checks for Shipping AI Agent (Windows PowerShell)
Write-Host "`n--- Windows Ollama ---" -ForegroundColor Cyan
try {
  $ver = & ollama --version 2>&1
  Write-Host "Ollama version: $ver"
  $tags=Invoke-RestMethod -Uri "http://localhost:11434/api/tags" -TimeoutSec 8
  Write-Host "Ollama API reachable on localhost:11434" -ForegroundColor Green
  Write-Host "Models:"
  $tags.models | ForEach-Object { Write-Host (" - " + $_.name) }
} catch {
  Write-Host "Ollama not reachable. Install/start Ollama or check API service." -ForegroundColor Yellow
  Write-Host $_.Exception.Message
}
Write-Host "`n--- Docker / n8n ---" -ForegroundColor Cyan
try {
  docker ps --filter "name=n8n"
  docker port n8n
} catch {
  Write-Host "Docker CLI error or n8n container unavailable" -ForegroundColor Yellow
}
Write-Host "`nNOTE: n8n inside Docker must use host.docker.internal:11434 for Windows-hosted Ollama." -ForegroundColor Cyan
Write-Host "This script does not change Docker, Firewall, or API credentials."
