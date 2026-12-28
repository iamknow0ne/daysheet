#!/bin/bash
# Compiles the voice engine outside Unity and measures it.  voice.sh <threads> [quick]
set -e; cd "$(dirname "$0")/../.."; S=/Applications/Unity/Hub/Editor/6000.5.1f1/Unity.app/Contents/Resources/Scripting; N=$(ls -d $S/DotNetSdk/shared/Microsoft.NETCore.App/* | tail -1); O=Logs/voice; mkdir -p $O
NJ=$(ls Library/PackageCache/com.unity.nuget.newtonsoft-json*/Runtime/Newtonsoft.Json.dll | head -1); cp "$NJ" $O/; cp Assets/DS/Scripts/Mind/Plugins/libonnxruntime.dylib $O/
$S/DotNetSdk/dotnet $(ls $S/DotNetSdk/sdk/*/Roslyn/bincore/csc.dll | head -1) -nologo -langversion:9.0 -optimize+ -out:$O/v.dll $(for d in $N/System*.dll $N/netstandard.dll $N/mscorlib.dll; do echo -n "-r:$d "; done) -r:$O/Newtonsoft.Json.dll Assets/DS/Scripts/Mind/Ort.cs Assets/DS/Scripts/Mind/Larynx.cs Tools/Mind/VoiceTest.cs | grep -v 'warning' || true
V=$(basename $N); echo "{\"runtimeOptions\":{\"tfm\":\"net${V%%.*}.0\",\"framework\":{\"name\":\"Microsoft.NETCore.App\",\"version\":\"$V\"}}}" > $O/v.runtimeconfig.json
DOTNET_ROOT=$S/DotNetSdk $S/DotNetSdk/dotnet $O/v.dll Assets/StreamingAssets/Mind/voice $O/wav ${1:-2} $2
