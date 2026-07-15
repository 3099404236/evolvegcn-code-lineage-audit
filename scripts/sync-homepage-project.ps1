param(
  [Parameter(Mandatory = $true)][string]$HomepageRepo,
  [Parameter(Mandatory = $true)][string]$SourcePdf,
  [Parameter(Mandatory = $true)][string]$PublishConfig,
  [string]$HomepageBaseUrl = "https://3099404236.github.io",
  [string]$Message = "Sync project to homepage",
  [switch]$SkipWait
)

$ErrorActionPreference = "Stop"

function Invoke-Checked {
  param(
    [Parameter(Mandatory = $true)][string]$FilePath,
    [string[]]$Arguments = @()
  )
  & $FilePath @Arguments
  if ($LASTEXITCODE -ne 0) {
    throw "Command failed with exit code ${LASTEXITCODE}: $FilePath $($Arguments -join ' ')"
  }
}

function Has-GitChanges {
  $status = (& git status --porcelain)
  return -not [string]::IsNullOrWhiteSpace(($status -join "`n"))
}

function Assert-RealValue {
  param([string]$Name, [object]$Value)
  $text = [string]$Value
  if ([string]::IsNullOrWhiteSpace($text) -or $text -match '待填写|请替换|^replace-') {
    throw "publish.json field '$Name' must be filled before publishing."
  }
}

$homepageRoot = [System.IO.Path]::GetFullPath($HomepageRepo)
$sourcePdfPath = [System.IO.Path]::GetFullPath($SourcePdf)
$publishConfigPath = [System.IO.Path]::GetFullPath($PublishConfig)
if (-not (Test-Path -LiteralPath $homepageRoot)) { throw "Homepage repository not found: $homepageRoot" }
if (-not (Test-Path -LiteralPath $sourcePdfPath)) { throw "Source PDF not found: $sourcePdfPath" }
if (-not (Test-Path -LiteralPath $publishConfigPath)) { throw "Publish config not found: $publishConfigPath" }

$config = Get-Content -LiteralPath $publishConfigPath -Raw -Encoding UTF8 | ConvertFrom-Json
foreach ($field in @('owner', 'repository', 'slug', 'category', 'kind', 'title', 'date', 'summary', 'abstract')) {
  Assert-RealValue $field $config.$field
}
Assert-RealValue 'version.label' $config.version.label
Assert-RealValue 'version.note' $config.version.note
if (@('research', 'tools', 'applications') -notcontains [string]$config.category) {
  throw "publish.json category must be research, tools, or applications."
}
if (@($config.authors).Count -eq 0) { throw "publish.json authors must contain at least one author." }

$slug = [string]$config.slug
$detailRelative = "publications/$slug.html"
$githubUrl = "https://github.com/$($config.owner)/$($config.repository)"
$baseUrl = $HomepageBaseUrl.TrimEnd('/')
$publicDetailUrl = "$baseUrl/$detailRelative"
$configRoot = Split-Path -Parent $publishConfigPath

$versionConfigs = @()
if ($null -ne $config.versions -and @($config.versions).Count -gt 0) {
  $versionConfigs = @($config.versions)
} else {
  $versionConfigs = @([pscustomobject]@{
    label = [string]$config.version.label
    date = [string]$config.date
    note = [string]$config.version.note
    source = $sourcePdfPath
    demo = [string]$config.version.demo
  })
}

$versionObjects = @()
$pdfRelatives = @()
$sourcePdfPaths = @()
$seenLabels = @{}
for ($i = 0; $i -lt $versionConfigs.Count; $i++) {
  $entry = $versionConfigs[$i]
  Assert-RealValue "versions[$i].label" $entry.label
  Assert-RealValue "versions[$i].note" $entry.note
  $label = [string]$entry.label
  if ($seenLabels.ContainsKey($label)) { throw "Duplicate version label in publish.json: $label" }
  $seenLabels[$label] = $true
  $entryDate = if ([string]::IsNullOrWhiteSpace([string]$entry.date)) { [string]$config.date } else { [string]$entry.date }
  $entrySource = [string]$entry.source
  $resolvedSource = if ([string]::IsNullOrWhiteSpace($entrySource)) {
    $sourcePdfPath
  } elseif ([System.IO.Path]::IsPathRooted($entrySource)) {
    [System.IO.Path]::GetFullPath($entrySource)
  } else {
    [System.IO.Path]::GetFullPath((Join-Path $configRoot $entrySource))
  }
  if (-not (Test-Path -LiteralPath $resolvedSource)) { throw "Version source PDF not found: $resolvedSource" }

  $relative = "papers/$slug-$label.pdf"
  $pdfRelatives += $relative
  $sourcePdfPaths += $resolvedSource
  $versionObjects += [pscustomobject]([ordered]@{
    label = $label
    date = $entryDate
    note = [string]$entry.note
    pdf = $relative
    slides = ""
    demo = [string]$entry.demo
    release = ""
    doi = ""
  })
}
$latestVersion = $versionObjects[-1]
$publicPdfUrl = "$baseUrl/$($latestVersion.pdf)"

Push-Location $homepageRoot
try {
  if (Has-GitChanges) { throw "Homepage repository has uncommitted changes; refusing to mix publication state." }
  Invoke-Checked "git" @("pull", "--ff-only")

  for ($i = 0; $i -lt $pdfRelatives.Count; $i++) {
    $pdfRelativeNative = $pdfRelatives[$i].Replace('/', [System.IO.Path]::DirectorySeparatorChar)
    $targetPdf = Join-Path $homepageRoot $pdfRelativeNative
    New-Item -ItemType Directory -Force -Path (Split-Path -Parent $targetPdf) | Out-Null
    Copy-Item -LiteralPath $sourcePdfPaths[$i] -Destination $targetPdf -Force
  }

  $dataPath = Join-Path $homepageRoot "data\publications.json"
  if (-not (Test-Path -LiteralPath $dataPath)) { throw "Homepage data file not found: $dataPath" }
  $items = @((Get-Content -LiteralPath $dataPath -Raw -Encoding UTF8 | ConvertFrom-Json))
  $itemObject = [ordered]@{
    slug = $slug
    category = [string]$config.category
    kind = [string]$config.kind
    title = [string]$config.title
    authors = @($config.authors)
    date = [string]$config.date
    summary = [string]$config.summary
    abstract = [string]$config.abstract
    github = $githubUrl
    discussion = ""
    versions = @($versionObjects)
  }
  $updatedItems = @($items | Where-Object { [string]$_.slug -ne $slug })
  $updatedItems += [pscustomobject]$itemObject
  $json = ConvertTo-Json -InputObject @($updatedItems) -Depth 12
  [System.IO.File]::WriteAllText($dataPath, $json + [Environment]::NewLine, [System.Text.UTF8Encoding]::new($false))

  $builder = Join-Path $homepageRoot "scripts\build_publications.py"
  if (-not (Test-Path -LiteralPath $builder)) { throw "Homepage builder not found: $builder" }
  Invoke-Checked "python" @($builder)
  if (-not (Test-Path -LiteralPath (Join-Path $homepageRoot $detailRelative.Replace('/', '\')))) {
    throw "Homepage detail page was not generated: $detailRelative"
  }

  # The generator rewrites every detail page. The homepage repository was checked
  # clean before generation, so stage the complete generated publications folder
  # to avoid leaving line-ending-only changes behind on unrelated detail pages.
  $stagePaths = @($pdfRelatives) + @("data/publications.json", "publications.html", "publications")
  Invoke-Checked "git" (@("add", "--") + $stagePaths)
  & git diff --cached --quiet
  if ($LASTEXITCODE -ne 0) {
    Invoke-Checked "git" @("commit", "-m", $Message)
    Invoke-Checked "git" @("push")
  } else {
    Write-Host "Homepage already matches publish.json; no commit needed."
  }

  $homepageSlug = (& gh repo view --json nameWithOwner --jq ".nameWithOwner").Trim()
  if (-not $SkipWait -and -not [string]::IsNullOrWhiteSpace($homepageSlug)) {
    $headSha = (& git rev-parse HEAD).Trim()
    Start-Sleep -Seconds 4
    $runId = (& gh run list --repo $homepageSlug --commit $headSha --limit 1 --json databaseId --jq ".[0].databaseId" 2>$null)
    if (-not [string]::IsNullOrWhiteSpace($runId)) {
      Invoke-Checked "gh" @("run", "watch", $runId.Trim(), "--repo", $homepageSlug, "--exit-status")
    }
  }

  $publicUrls = @($publicDetailUrl) + @($versionObjects | ForEach-Object { "$baseUrl/$($_.pdf)" })
  foreach ($url in $publicUrls) {
    $response = Invoke-WebRequest -Uri $url -UseBasicParsing -Method Head
    if ([int]$response.StatusCode -ne 200) { throw "Public URL check failed: $url" }
    Write-Host "Public URL: $($response.StatusCode) $url"
  }
} finally {
  Pop-Location
}
