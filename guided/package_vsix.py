"""Build reproducible local VSIX without npm dependencies. Python 3.11+."""
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
import json
from xml.sax.saxutils import escape
ROOT = Path(__file__).resolve().parent
EXT = ROOT / 'extension'
meta = json.loads((EXT / 'package.json').read_text(encoding='utf-8'))
name, version, publisher = (escape(meta[k]) for k in ('name','version','publisher'))
manifest = f'''<?xml version="1.0" encoding="utf-8"?>
<PackageManifest Version="2.0.0" xmlns="http://schemas.microsoft.com/developer/vsx-schema/2011" xmlns:d="http://schemas.microsoft.com/developer/vsx-schema-design/2011">
 <Metadata><Identity Language="en-US" Id="{name}" Version="{version}" Publisher="{publisher}"/><DisplayName>Spec Kit Guided</DisplayName><Description xml:space="preserve">Guided Spec-Driven Development</Description><Tags>specification,tutor,review</Tags><Categories>Other</Categories><GalleryFlags>Public</GalleryFlags><Properties><Property Id="Microsoft.VisualStudio.Code.Engine" Value="{escape(meta['engines']['vscode'])}"/><Property Id="Microsoft.VisualStudio.Code.ExtensionDependencies" Value=""/><Property Id="Microsoft.VisualStudio.Code.ExtensionPack" Value=""/><Property Id="Microsoft.VisualStudio.Code.ExtensionKind" Value="workspace"/></Properties><License>extension/LICENSE</License></Metadata>
 <Installation><InstallationTarget Id="Microsoft.VisualStudio.Code"/></Installation><Dependencies/>
 <Assets><Asset Type="Microsoft.VisualStudio.Code.Manifest" Path="extension/package.json" Addressable="true"/><Asset Type="Microsoft.VisualStudio.Services.Content.Details" Path="extension/README.md" Addressable="true"/><Asset Type="Microsoft.VisualStudio.Services.Content.License" Path="extension/LICENSE" Addressable="true"/></Assets>
</PackageManifest>'''
files = sorted(p for p in EXT.rglob('*') if p.is_file() and not any(x in ('node_modules','.git','__pycache__','tests','examples','reports','.pytest_cache') for x in p.relative_to(EXT).parts))
types = {'json':'application/json','js':'application/javascript','md':'text/markdown','svg':'image/svg+xml','css':'text/css','html':'text/html','vsixmanifest':'text/xml'}
content_types = '<?xml version="1.0" encoding="utf-8"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'+''.join(f'<Default Extension="{k}" ContentType="{v}"/>' for k,v in types.items())+'<Override PartName="/extension/LICENSE" ContentType="text/plain"/></Types>'
out = ROOT / 'dist' / f'{name}-{version}.vsix'
out.parent.mkdir(exist_ok=True)
with ZipFile(out,'w',ZIP_DEFLATED) as z:
    z.writestr('extension.vsixmanifest',manifest)
    z.writestr('[Content_Types].xml',content_types)
    for p in files: z.write(p,'extension/'+p.relative_to(EXT).as_posix())
with ZipFile(out) as z:
    assert z.testzip() is None
print(out)
