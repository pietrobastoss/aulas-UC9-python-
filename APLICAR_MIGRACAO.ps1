$ErrorActionPreference = "Stop"

$raiz = $PSScriptRoot
$origem = Join-Path $raiz "migracao"
$backup = Join-Path (Split-Path $raiz -Parent) "backup-uc9-antigo-migracao"

if (-not (Test-Path $origem)) {
    throw "Pasta 'migracao' não encontrada. Extraia o ZIP na raiz do repositório antes de executar."
}

if (Test-Path $backup) {
    throw "Já existe '$backup'. Para evitar sobrescrever um backup, renomeie-o ou escolha outro local antes de continuar."
}

$aulasAntigas = @("Aula 01", "Aula 02", "Aula 03", "Aula 04", "Aula 05")
$encontradas = @()
foreach ($aula in $aulasAntigas) {
    $caminho = Join-Path $raiz $aula
    if (Test-Path $caminho) {
        $encontradas += $caminho
    }
}

if ($encontradas.Count -gt 0) {
    New-Item -ItemType Directory -Path $backup | Out-Null
    foreach ($caminho in $encontradas) {
        Move-Item -LiteralPath $caminho -Destination $backup
    }
}

Get-ChildItem -LiteralPath $origem -Force | ForEach-Object {
    Copy-Item -LiteralPath $_.FullName -Destination $raiz -Recurse -Force
}

Remove-Item -LiteralPath $origem -Recurse -Force

Write-Host ""
Write-Host "Migração aplicada."
if (Test-Path $backup) {
    Write-Host "As pastas antigas foram preservadas em: $backup"
} else {
    Write-Host "Não havia pastas Aula 01 a Aula 05 para arquivar."
}
Write-Host "O conteúdo novo foi copiado para a raiz do repositório."
Write-Host "Agora execute: python -m unittest discover -s tests -v"
