$ErrorActionPreference = 'Stop'
Set-Location $PSScriptRoot
& .\.venv\Scripts\python.exe -m unittest discover -s tests -v
if ($LASTEXITCODE -ne 0) { throw 'Tests failed' }
& .\.venv\Scripts\python.exe -m PyInstaller --clean --noconfirm SmartBreadboard.spec
if ($LASTEXITCODE -ne 0) { throw 'Build failed' }
Compress-Archive -Path dist/SmartBreadboard -DestinationPath dist/SmartBreadboard-Windows-x64.zip -Force
Write-Host 'Portable app: dist\SmartBreadboard\SmartBreadboard.exe'
Write-Host 'Portable ZIP: dist\SmartBreadboard-Windows-x64.zip (extract the entire folder).'
