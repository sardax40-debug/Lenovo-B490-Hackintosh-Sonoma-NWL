#!/usr/bin/env python3
import json, urllib.request, pathlib as P, tempfile, zipfile, shutil, subprocess, plistlib, uuid, os, re
home=P.Path.home(); work=P.Path(tempfile.mkdtemp(prefix='b490-efi-')); out=home/'B490-EFI-Sonoma'; assert not out.exists(), f'Renomeie {out} antes de repetir'
root=work/'EFI'; oc=root/'OC'; kdir=oc/'Kexts'
for d in [root/'BOOT',kdir,oc/'ACPI',oc/'Drivers',oc/'Tools']: d.mkdir(parents=True,exist_ok=True)
def get(url):
    return urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'B490-EFI-builder'}),timeout=90).read()
def release(repo,tag=None):
    versions={'acidanthera/Lilu':'1.7.2','acidanthera/VirtualSMC':'1.3.8','acidanthera/WhateverGreen':'1.7.1','acidanthera/AppleALC':'1.9.8','Mieze/RTL8111_driver_for_OS_X':'v2.5.0','acidanthera/VoodooPS2':'2.3.7','acidanthera/CryptexFixup':'1.0.5','acidanthera/RestrictEvents':'1.1.6'}
    tag=tag or versions[repo]
    r=json.loads(get('https://api.github.com/repos/'+repo+'/releases/tags/'+tag))
    assets=[a for a in r['assets'] if a['name'].lower().endswith('.zip') and 'debug' not in a['name'].lower()]
    assets.sort(key=lambda a:'release' not in a['name'].lower())
    if not assets: raise RuntimeError('ZIP missing: '+repo)
    a=assets[0]; cache=home/'B490-EFI-Cache'; cache.mkdir(exist_ok=True); z=cache/a['name']
    if not zipfile.is_zipfile(z): z.write_bytes(get(a['browser_download_url']))
    d=work/repo.split('/')[-1]; d.mkdir()
    with zipfile.ZipFile(z) as f: f.extractall(d)
    print(repo,tag,a['name'],flush=True); return d

pkg=release('acidanthera/OpenCorePkg','1.0.4'); x=pkg/'X64'/'EFI'; shutil.copy2(x/'BOOT'/'BOOTx64.efi',root/'BOOT'); shutil.copy2(x/'OC'/'OpenCore.efi',oc)
for n in ['OpenRuntime.efi','OpenHfsPlus.efi']: shutil.copy2(x/'OC'/'Drivers'/n,oc/'Drivers')
p=plistlib.loads((pkg/'Docs'/'Sample.plist').read_bytes())
repos=[('acidanthera/Lilu',['Lilu']),('acidanthera/VirtualSMC',['VirtualSMC','SMCBatteryManager','SMCProcessor']),('acidanthera/WhateverGreen',['WhateverGreen']),('acidanthera/AppleALC',['AppleALC']),('Mieze/RTL8111_driver_for_OS_X',['RealtekRTL8111']),('acidanthera/VoodooPS2',['VoodooPS2Controller']),('acidanthera/CryptexFixup',['CryptexFixup']),('acidanthera/RestrictEvents',['RestrictEvents'])]
for repo,names in repos:
    d=release(repo)
    for n in names:
        matches=list(d.rglob(n+'.kext')); assert matches, n; shutil.copytree(matches[0],kdir/(n+'.kext'))
# AMFIPass comes from OCLP community build; not needed for initial installer; apply after install.
# Build entries from real Info.plist; include PS2 keyboard/mouse and trackpad dependencies.
entries=[]
for _,names in repos:
    for n in names:
        base=kdir/(n+'.kext'); paths=[base]
        if n=='VoodooPS2Controller': paths+=sorted(base.rglob('*.kext'),key=lambda q: ('VoodooInput' not in q.name, len(q.parts),q.name))
        for b in paths:
            info=b/'Contents'/'Info.plist'; meta=plistlib.loads(info.read_bytes()); exe=meta.get('CFBundleExecutable',''); rel=b.relative_to(kdir).as_posix(); entries.append((meta,dict(Arch='Any',BundlePath=rel,Comment=b.name,Enabled=True,ExecutablePath='Contents/MacOS/'+exe if exe else '',MaxKernel='',MinKernel='',PlistPath='Contents/Info.plist')))
# stable topological order, parent before child except dependencies; nested VoodooInput precedes trackpad
ordered=[]; pending=entries[:]; ids={m['CFBundleIdentifier'] for m,e in entries}; done=set()
while pending:
    for m,e in pending[:]:
        ident=m['CFBundleIdentifier']; deps=set(m.get('OSBundleLibraries',{})) & ids
        if deps-{ident} <= done:
            if ident not in done: ordered.append(e); done.add(ident)
            pending.remove((m,e)); break
    else: raise RuntimeError('Dependencias circulares de kext')
p['Kernel']['Add']=ordered; p['Kernel']['Block']=[]; p['Kernel']['Patch']=[]; p['Kernel']['Force']=[]
# ACPI paths confirmed in user's DSDT: _SB.PCI0.LPCB.H_EC and _SB.PCI0.GFX0.
ssdt=r'''DefinitionBlock ("", "SSDT", 2, "B490", "EC", 0) {
 External (\_SB.PCI0.LPCB, DeviceObj)
 Scope (\_SB.PCI0.LPCB) { Device (EC) { Name (_HID, "ACID0001") Method (_STA, 0, NotSerialized) { If (_OSI ("Darwin")) { Return (0x0F) } Return (Zero) } } }
}'''
(oc/'ACPI'/'SSDT-EC.dsl').write_text(ssdt); subprocess.run(['iasl','-p',str(oc/'ACPI'/'SSDT-EC'),str(oc/'ACPI'/'SSDT-EC.dsl')],check=True); (oc/'ACPI'/'SSDT-EC.dsl').unlink()
p['ACPI']['Add']=[dict(Comment='Fake EC; preserve H_EC',Enabled=True,Path='SSDT-EC.aml')]; p['ACPI']['Delete']=[]; p['ACPI']['Patch']=[]
p['Booter']['MmioWhitelist']=[]; p['Booter']['Patch']=[]; q=p['Booter']['Quirks']; q.update(AvoidRuntimeDefrag=True,EnableSafeModeSlide=True,EnableWriteUnprotector=True,ProvideCustomSlide=True,SetupVirtualMap=True,RebuildAppleMemoryMap=False,SyncRuntimePermissions=False)
p['DeviceProperties']={'Add':{'PciRoot(0x0)/Pci(0x2,0x0)':{'AAPL,ig-platform-id':bytes.fromhex('03006601')},'PciRoot(0x0)/Pci(0x1b,0x0)':{'layout-id':(3).to_bytes(4,'little')}},'Delete':{}}
q=p['Kernel']['Quirks']; q.update(AppleCpuPmCfgLock=True,AppleXcpmCfgLock=False,DisableIoMapper=True,PanicNoKextDump=True,PowerTimeoutKernelPanic=True,XhciPortLimit=False,ProvideCurrentCpuInfo=True)
p['Kernel']['Emulate']['Cpuid1Data']=bytes(16); p['Kernel']['Emulate']['Cpuid1Mask']=bytes(16); p['Kernel']['Emulate']['DummyPowerManagement']=False
p['Misc']['Boot'].update(ShowPicker=True,Timeout=5,HideAuxiliary=False,PickerMode='Builtin'); p['Misc']['Security'].update(SecureBootModel='Disabled',ScanPolicy=0,Vault='Optional',DmgLoading='Signed',AllowSetDefault=True,ExposeSensitiveData=6); p['Misc']['Debug'].update(AppleDebug=True,ApplePanic=True,Target=67); p['Misc']['Tools']=[]; p['Misc']['Entries']=[]
g='7C436110-AB2A-4BBB-A880-FE41995C9F82'; a=p['NVRAM']['Add'].setdefault(g,{}); a.update({'boot-args':'-v keepsyms=1 debug=0x100 -no_compat_check alcid=3','csr-active-config':bytes.fromhex('03080000')}); p['NVRAM']['Delete'].setdefault(g,[]); p['NVRAM']['Delete'][g]=list(set(p['NVRAM']['Delete'][g]+['boot-args','csr-active-config'])); p['NVRAM']['Add'].setdefault('4D1FDA02-38C7-4A6A-9CC6-4BCCA8B30102',{})['revpatch']='sbvmm'; p['NVRAM']['WriteFlash']=True
macs=[f for f in pkg.rglob('*') if f.is_file() and f.name.lower() in ('macserial.linux','macserial_linux','macserial') and f.read_bytes()[:4]==b'\x7fELF']; assert macs,'macserial Linux ausente no pacote'; macs[0].chmod(0o755); s=subprocess.check_output([str(macs[0]),'-m','MacBookPro10,2','-n','1'],text=True); serial,mlb=[v.strip() for v in s.strip().split('|')]; assert re.fullmatch('[A-Z0-9]+',serial) and re.fullmatch('[A-Z0-9]+',mlb)
p['PlatformInfo']['Automatic']=True; p['PlatformInfo']['Generic'].update(SystemProductName='MacBookPro10,2',SystemSerialNumber=serial,MLB=mlb,SystemUUID=str(uuid.uuid4()).upper(),ROM=b'\x02'+os.urandom(5),SpoofVendor=True); p['PlatformInfo'].update(UpdateDataHub=True,UpdateNVRAM=True,UpdateSMBIOS=True,UpdateSMBIOSMode='Create')
p['UEFI']['Drivers']=[dict(Arguments='',Comment='',Enabled=True,LoadEarly=False,Path=n) for n in ['OpenRuntime.efi','OpenHfsPlus.efi']]; p['UEFI']['APFS'].update(EnableJumpstart=True,MinDate=-1,MinVersion=-1); p['UEFI']['Quirks'].update(RequestBootVarRouting=True,ReleaseUsbOwnership=True,UnblockFsConnect=False); p['UEFI']['ConnectDrivers']=True
(oc/'config.plist').write_bytes(plistlib.dumps(p,sort_keys=False)); vals=[f for f in pkg.rglob('*') if f.is_file() and f.name.lower() in ('ocvalidate.linux','ocvalidate_linux','ocvalidate') and f.read_bytes()[:4]==b'\x7fELF']; assert vals,'ocvalidate Linux ausente'; vals[0].chmod(0o755); subprocess.run([str(vals[0]),str(oc/'config.plist')],check=True)
out.mkdir(); shutil.copytree(root,out/'EFI'); shutil.make_archive(str(home/'B490-EFI-Sonoma'),'zip',out); print('EFI criada:',out/'EFI','ZIP:',home/'B490-EFI-Sonoma.zip')
