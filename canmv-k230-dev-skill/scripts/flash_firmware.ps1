# K230 固件烧录脚本
param(
    [Parameter(Mandatory=$true)]
    [string]$FirmwareImage,
    [string]$Port = "",
    [int]$BaudRate = 921600
)
if (-not (Test-Path $FirmwareImage)) {
    Write-Host "错误: 固件文件 $FirmwareImage 不存在" -ForegroundColor Red
    exit 1
}
Write-Host "=== K230 固件烧录 ===" -ForegroundColor Cyan
Write-Host "固件: $FirmwareImage"
Write-Host "大小: $((Get-Item $FirmwareImage).Length / 1MB) MB"
Write-Host ""
if (-not $Port) {
    $ports = Get-WmiObject Win32_SerialPort
    if ($ports) {
        $i = 0
        $ports | ForEach-Object { Write-Host "[$i] $($_.DeviceID) - $($_.Description)"; $i++ }
        $choice = Read-Host "选择串口号 (0-$($ports.Count-1))"
        $Port = $ports[$choice].DeviceID
    } else {
        Write-Host "错误: 未检测到串口设备" -ForegroundColor Red
        exit 1
    }
}
Write-Host "烧录到 $Port (波特率 $BaudRate)..." -ForegroundColor Yellow
Write-Host "确保开发板已进入烧录模式" -ForegroundColor Yellow
Write-Host ""
if (Get-Command kflash -ErrorAction SilentlyContinue) {
    Write-Host "执行: kflash -p $Port -b $BaudRate -f $FirmwareImage"
    & kflash -p $Port -b $BaudRate -f $FirmwareImage
    if ($LASTEXITCODE -eq 0) {
        Write-Host "烧录成功！" -ForegroundColor Green
    } else {
        Write-Host "烧录失败，请检查连接" -ForegroundColor Red
    }
} else {
    Write-Host "kflash 未安装，请手动烧录:" -ForegroundColor Yellow
    Write-Host "1. 将固件写入 TF 卡（推荐）" -ForegroundColor Gray
    Write-Host "2. 或使用官方烧录工具" -ForegroundColor Gray
}
