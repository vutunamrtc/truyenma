param([switch]$Yes)
[Console]::OutputEncoding = [Text.Encoding]::UTF8
$env:PYTHONIOENCODING = 'utf-8'; $env:PYTHONUTF8 = '1'
$root = Split-Path -Parent $PSScriptRoot
$skill = Join-Path $root '.agents\skills\ke-chuyen-ma'
$nha = if ($env:KCM_HOME) { $env:KCM_HOME } else { Join-Path $env:USERPROFILE '.ke-chuyen-ma' }
$py = Join-Path $nha 'env\Scripts\python.exe'
$doctor = Join-Path $skill 'scripts\doctor.py'
$hf = 'hyperframes@0.10.62'
function Update-EnvPath {
  $env:Path = (@($env:Path, [Environment]::GetEnvironmentVariable('Path','Machine'), [Environment]::GetEnvironmentVariable('Path','User')) | Where-Object { $_ }) -join ';'
}
function Test-Tool([string]$name) {
  try {
    if ($name -eq 'uv')     { & uv --version *> $null; return ($LASTEXITCODE -eq 0) }
    if ($name -eq 'node')   { $v = & node -v 2>$null; return ($LASTEXITCODE -eq 0 -and [int](($v -replace '^v','').Split('.')[0]) -ge 22) }
    if ($name -eq 'ffmpeg') { & ffmpeg -version *> $null; if ($LASTEXITCODE -ne 0) { return $false }; & ffprobe -version *> $null; return ($LASTEXITCODE -eq 0) }
  } catch { return $false }
}
function Stop-Setup([string]$msg) { Write-Host "`nCHƯA XONG: $msg" -ForegroundColor Red; exit 1 }

Write-Host "`n=== CÀI ĐẶT KỂ CHUYỆN MA ===`n" -ForegroundColor Yellow
if (-not (Test-Path (Join-Path $skill 'SKILL.md'))) { Stop-Setup "Thiếu file. Hãy GIẢI NÉN toàn bộ file zip ra một thư mục rồi chạy lại, đừng chạy ngay trong file zip." }
$tools = @(
  @{ n='uv';     id='astral-sh.uv';      t='uv (quản lý Python)'; w='https://docs.astral.sh/uv/' },
  @{ n='node';   id='OpenJS.NodeJS.LTS'; t='Node.js LTS';         w='https://nodejs.org/' },
  @{ n='ffmpeg'; id='Gyan.FFmpeg';       t='FFmpeg';              w='https://www.gyan.dev/ffmpeg/builds/' })
Update-EnvPath
$missing = @($tools | Where-Object { -not (Test-Tool $_.n) })
if ($missing.Count) { Write-Host ("Máy còn thiếu: " + (($missing | ForEach-Object { $_.t }) -join ', ')) } else { Write-Host "Máy đã có đủ uv, Node.js, FFmpeg." }
Write-Host "Sẽ tải thêm nếu chưa có: Python 3.12 riêng cho bộ này, thư viện, HyperFrames kèm trình duyệt, mô hình giọng đọc và mô hình nghe."
Write-Host "Tổng cộng khoảng 2 GB. Phần Python nằm ở $nha"
Write-Host "Cuối cùng máy tự dựng một video thử 17 giây."
Write-Host "Tiếp tục nghĩa là bạn đồng ý điều khoản sử dụng của các phần mềm trên."
if (-not $Yes) { $a = Read-Host "`nGõ Y rồi Enter để cài"; if ($a -notmatch '^[yY]') { Write-Host "Đã dừng, chưa cài gì."; exit 1 } }

if ($missing.Count) {
  if (-not (Get-Command winget -ErrorAction SilentlyContinue)) {
    Stop-Setup ("Máy không có winget. Hãy tự tải và cài rồi chạy lại file này:`n" + (($missing | ForEach-Object { "  $($_.t): $($_.w)" }) -join "`n"))
  }
  foreach ($t in $missing) {
    Write-Host "`n[Cài] $($t.t)..." -ForegroundColor Cyan
    & winget install --id $t.id -e --source winget --accept-package-agreements --accept-source-agreements
    Update-EnvPath
    if (-not (Test-Tool $t.n)) { Stop-Setup "Chưa dùng được $($t.t). Khởi động lại máy rồi chạy lại file này. Nếu vẫn lỗi, tự cài từ $($t.w)" }
  }
}
Write-Host "`n[1/4] Python và thư viện..." -ForegroundColor Cyan
New-Item -ItemType Directory -Force $nha | Out-Null
if (-not (Test-Path $py)) {
  & uv venv --no-config --python 3.12 (Join-Path $nha 'env')
  if ($LASTEXITCODE -ne 0) { Stop-Setup "Không tạo được Python 3.12. Kiểm tra mạng rồi chạy lại." }
}
& uv pip install --no-config --python $py -r (Join-Path $skill 'requirements.txt')
if ($LASTEXITCODE -ne 0) { Stop-Setup "Không cài được thư viện Python. Kiểm tra mạng rồi chạy lại." }
Write-Host "`n[2/4] HyperFrames và trình duyệt để xuất video..." -ForegroundColor Cyan
& npx.cmd --yes $hf browser ensure
if ($LASTEXITCODE -ne 0) { Stop-Setup "Không tải được HyperFrames. Kiểm tra mạng rồi chạy lại." }
Write-Host "`n[3/4] Mô hình giọng..." -ForegroundColor Cyan
& $py $doctor --tai
if ($LASTEXITCODE -ne 0) { Stop-Setup "Không tải được mô hình giọng. Kiểm tra mạng rồi chạy lại. Nếu báo lỗi DLL, cài Visual C++ Redistributable: https://aka.ms/vs/17/release/vc_redist.x64.exe" }
& $py $doctor
if ($LASTEXITCODE -ne 0) { Stop-Setup "Còn mục THIẾU ở trên. Chụp màn hình gửi cho agent (Claude, Codex, Antigravity) nhờ xử lý." }
Write-Host "`n[4/4] Dựng video thử (vài phút)..." -ForegroundColor Cyan
& $py $doctor --thu (Join-Path $root 'du-an\video-thu')
if ($LASTEXITCODE -ne 0) { Stop-Setup "Chưa dựng được video thử. Chép thông báo lỗi ở trên gửi cho agent nhờ xử lý." }
Write-Host "`nXONG! Tắt hẳn và mở lại Claude / Antigravity / Codex, rồi mở thư mục này:" -ForegroundColor Green
Write-Host "  $root"
Write-Host "Xem tiếp trong file HUONG-DAN.txt"
exit 0
