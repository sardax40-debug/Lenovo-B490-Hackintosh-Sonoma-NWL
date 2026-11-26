# Sonoma EFI / Configuração

Test platform: Core i3-3110M, HD 4000 (8086:0166), HM77, 12 GB DDR3, SATA SSD, RTL8111 Ethernet, ALC269VC, Synaptics PS/2, Atheros AR9485 internal, TP-Link RTL8192EU USB (2357:0107).

## Build / Montagem

On Linux / No Linux:

```sh
sudo apt install python3 acpica-tools
python3 Scripts/B490-Montar-EFI.py
```

Creates `~/B490-EFI-Sonoma/EFI` and a ZIP. Generates unique SMBIOS identifiers locally; never commit those files. Uses GitHub release downloads. The original corrected builder passed OpenCore 1.0.4 ocvalidate with no issues and SSDT-EC compilation with zero errors; this pinned revision is syntax-checked, not rerun online. Validate locally before copying to a USB EFI partition. Back up existing EFI. Do not overwrite the internal disk EFI during testing.

SMBIOS MacBookPro10,2; framebuffer 03006601; alcid=3; verbose boot; picker enabled. UEFI/AHCI, Secure Boot disabled. SIP is reduced for legacy patches; this lowers security. HD 4000 lacks native Sonoma acceleration; OCLP legacy graphics patches are experimental on Hackintosh and not officially supported. USB mapping, backlight, power, sleep, audio and installation still need testing.

## Wi-Fi

The user's USB driver `com.rtlwifi.macos.driver` 1.1.2 included the exact `RTL8192EU-2357-0107` personality. That does not guarantee Sonoma operation. Driver and RTLWiFiBar are separate post-install components; Ethernet is preferred during install. Do not redistribute the downloaded driver without checking its provenance and license.
