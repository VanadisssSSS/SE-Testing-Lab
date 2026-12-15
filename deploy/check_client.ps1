param(
    [string]$ClientSource = (Join-Path $PSScriptRoot '../app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/simulation/SimulationClient.java')
)
$ErrorActionPreference = 'Stop'
$client = (Resolve-Path -LiteralPath $ClientSource).Path
$test = (Resolve-Path -LiteralPath (Join-Path $PSScriptRoot 'tests/ClientSmoke.java')).Path
& docker volume inspect deploy_backend-source --format '{{.Name}}' | Out-Null
if ($LASTEXITCODE) { throw 'Build core first to provide its Jackson libraries.' }

# Use the same Jackson libraries as the local core. No source or cache is written back.
$script = @'
set -eu
cd /tmp
jar xf /src/deliverable/core/src/application/target/*-boot.jar BOOT-INF/lib
javac -J-Xmx128m -J-XX:ActiveProcessorCount=2 -cp "BOOT-INF/lib/*" -d . /in/SimulationClient.java /in/ClientSmoke.java
java -Xmx96m -XX:ActiveProcessorCount=2 -cp ".:BOOT-INF/lib/*" ClientSmoke
'@
& docker run --rm --network sconnect_net --pull never --memory 400m `
    -v deploy_backend-source:/src:ro `
    --mount "type=bind,src=$client,dst=/in/SimulationClient.java,readonly" `
    --mount "type=bind,src=$test,dst=/in/ClientSmoke.java,readonly" `
    --entrypoint bash se-testing-lab/builder:jdk25-node22 -c ($script.Replace("`r", ""))
if ($LASTEXITCODE) { throw "Client verification failed (Docker exit $LASTEXITCODE)." }
