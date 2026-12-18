<#
.SYNOPSIS
PowerShell runner for standalone skill repository mkt-founder-personal-branding.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/mkt-founder-personal-branding'
)

$ErrorActionPreference = 'Stop'
$SkillId = '166'
$SkillSlug = 'mkt-founder-personal-branding'
$RepoUrl = 'https://github.com/vbc-official/mkt-founder-personal-branding.git'

$RequiredInputs = @(
    @{ Field = 'Hồ sơ & Thế mạnh Lãnh đạo'; Detail = 'Chức danh, kinh nghiệm thực chiến, lĩnh vực am hiểu sâu nhất và phong cách giao tiếp ngoài đời.' },
    @{ Field = 'Mục tiêu thương hiệu cá nhân'; Detail = 'Tìm khách hàng B2B, gọi vốn, tuyển dụng nhân sự giỏi hay xây uy tín chuyên gia ngành.' },
    @{ Field = 'Đối tượng người đọc mục tiêu'; Detail = 'Chủ doanh nghiệp SME, quản lý cấp trung, nhà đầu tư hay ứng viên.' },
    @{ Field = 'Quỹ thời gian & Tần suất'; Detail = 'Thời gian lãnh đạo có thể dành để phỏng vấn/duyệt bài mỗi tuần và số bài/tuần (khuyến nghị 2-4 bài).' }
)
$Checklist = @(
    'Bản Định vị thương hiệu cá nhân & Mẫu tối ưu Headline, Bio/About cho LinkedIn và Facebook.',
    'Lịch nội dung 4 tuần (12-16 bài) phân bổ theo 4 tuyến chủ đề.',
    'Bộ câu hỏi phỏng vấn nhanh 15 phút/tuần để lấy chất liệu thật từ Lãnh đạo.',
    '2 bài viết mẫu hoàn chỉnh theo giọng văn tự nhiên của Lãnh đạo.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Xây dựng Thương hiệu cá nhân Lãnh đạo/Founder trên LinkedIn và Facebook'
            Category = 'SEO, Nội dung, Social & Thương hiệu'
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
