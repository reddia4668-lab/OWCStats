$codexHome = if ($env:CODEX_HOME) { $env:CODEX_HOME } else { Join-Path $HOME ".codex" }
$targetSkillsRoot = Join-Path $codexHome "skills"
$repoSkillsRoot = Join-Path $PSScriptRoot "codex-skills"

New-Item -ItemType Directory -Force -Path $targetSkillsRoot | Out-Null

Get-ChildItem -Path $repoSkillsRoot -Directory | ForEach-Object {
    $targetRoot = Join-Path $targetSkillsRoot $_.Name
    New-Item -ItemType Directory -Force -Path $targetRoot | Out-Null
    Copy-Item -Path (Join-Path $_.FullName "*") -Destination $targetRoot -Recurse -Force
    Write-Host "Installed OWCStats skill to: $targetRoot"
}
