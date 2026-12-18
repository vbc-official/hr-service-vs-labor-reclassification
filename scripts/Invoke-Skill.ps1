<#
.SYNOPSIS
PowerShell runner for standalone skill repository hr-service-vs-labor-reclassification.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/hr-service-vs-labor-reclassification'
)

$ErrorActionPreference = 'Stop'
$SkillId = '053'
$SkillSlug = 'hr-service-vs-labor-reclassification'
$RepoUrl = 'https://github.com/vbc-official/hr-service-vs-labor-reclassification.git'

$RequiredInputs = @(
    @{ Field = 'Mẫu Hợp đồng dịch vụ / CTV hiện tại'; Detail = 'Toàn văn hợp đồng, phụ lục công việc và cách thức nghiệm thu thanh toán.' },
    @{ Field = 'Thực tế vận hành công việc'; Detail = 'Lịch làm việc, chấm công, cấp phát đồng phục/email công ty, báo cáo hàng ngày, áp dụng nội quy.' },
    @{ Field = 'Cơ cấu thù lao'; Detail = 'Trả theo tháng cố định hay theo kết quả đầu ra/sản phẩm hoàn thành.' },
    @{ Field = 'Chứng từ thuế và thanh toán'; Detail = 'Khấu trừ thuế TNCN 10% vãng lai hay biểu lũy tiến, có hóa đơn hộ kinh doanh/cá nhân kinh doanh hay không.' }
)
$Checklist = @(
    'Báo cáo ma trận chấm điểm rủi ro tái phân loại cho từng nhóm nhân sự thuê ngoài.',
    'Danh sách các điều khoản cần xóa bỏ hoặc sửa đổi trong mẫu Hợp đồng dịch vụ/CTV.',
    'Lộ trình chuyển đổi sang HĐLĐ cho các trường hợp rủi ro cao kèm dự toán chi phí BHXH.',
    'Bộ mẫu Hợp đồng dịch vụ chuẩn pháp lý kèm Biên bản nghiệm thu kết quả công việc.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Rà soát phân biệt Hợp đồng dịch vụ/CTV và HĐLĐ tránh truy thu BHXH'
            Category = 'Nhân sự, Lao động, Lương & BHXH 2026'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
