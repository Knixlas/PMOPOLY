# Listar alla Claude Code-agenter i .claude/agents/
# Kör: pwsh list-agents.ps1   (eller powershell -File list-agents.ps1)

[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
$OutputEncoding = [System.Text.Encoding]::UTF8

$projectAgents = Join-Path $PSScriptRoot '.claude\agents'
$userAgents = Join-Path $env:USERPROFILE '.claude\agents'

function Read-Agents($path, $scope) {
  if (-not (Test-Path $path)) { return @() }
  Get-ChildItem "$path\*.md" -ErrorAction SilentlyContinue | ForEach-Object {
    $content = Get-Content $_.FullName -Raw -Encoding UTF8
    if ($content -match '(?s)^---\s*\r?\n(.*?)\r?\n---') {
      $fm = $matches[1]
      $name  = if ($fm -match 'name:\s*(.+)')        { $matches[1].Trim() } else { $_.BaseName }
      $desc  = if ($fm -match 'description:\s*(.+)') { $matches[1].Trim() } else { '' }
      $model = if ($fm -match 'model:\s*(.+)')       { $matches[1].Trim() } else { 'inherit' }
      $tools = if ($fm -match 'tools:\s*(.+)')       { $matches[1].Trim() } else { 'all' }
      [PSCustomObject]@{
        Scope = $scope
        Name = $name
        Model = $model
        Tools = $tools
        Description = if ($desc.Length -gt 90) { $desc.Substring(0,87) + '...' } else { $desc }
      }
    }
  }
}

$all = @()
$all += Read-Agents $projectAgents 'project'
$all += Read-Agents $userAgents 'user'

if ($all.Count -eq 0) {
  Write-Host "Inga agenter hittade i $projectAgents eller $userAgents"
  exit
}

$all | Sort-Object Scope, Name | Format-Table -AutoSize -Wrap

Write-Host ""
Write-Host "Totalt: $($all.Count) agenter ($($all | Where-Object Scope -eq 'project' | Measure-Object | Select-Object -ExpandProperty Count) projekt, $($all | Where-Object Scope -eq 'user' | Measure-Object | Select-Object -ExpandProperty Count) user)"
