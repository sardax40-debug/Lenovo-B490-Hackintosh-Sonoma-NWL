# Texto para apresentar o projeto e tags do GitHub

## Título
Lenovo B490 — BIOS Wi-Fi whitelist removal + OpenCore Sonoma (experimental)

## Descrição curta do repositório
Documentação e scripts experimentais para investigar a remoção da whitelist Wi-Fi na BIOS H1ET85WW 1.23 do Lenovo B490 (Wistron LA48 11264-1M), com reconstrução offline, backup seletivo SPI via Linux e preparação de EFI OpenCore para macOS Sonoma.

## Texto de apresentação (português)
Este projeto registra, passo a passo, a investigação realizada em um Lenovo B490 específico, equipado com placa Wistron LA48, PCB 11264-1M e chipset Intel HM77. O trabalho documenta como identificar o módulo LenovoWmaPolicyDxe na BIOS H1ET85WW 1.23, aplicar um patch offline com verificações de hash, reconstruir uma imagem candidata usando a região BIOS extraída do próprio equipamento e registrar uma gravação seletiva realizada com flashrom no Linux.

Na unidade de referência, três leituras independentes de 4 MiB foram idênticas. A gravação seletiva terminou com `VERIFIED`, e o proprietário confirmou que a whitelist deixou de bloquear a placa Wi-Fi. O repositório não oferece uma BIOS pronta para qualquer B490: diferenças de placa, revisão, versão de BIOS, mapa SPI e dados específicos de cada equipamento tornam obrigatório reconstruir e validar uma imagem local. A gravação pode inutilizar a placa-mãe; recuperação externa comprovada é recomendada.

O projeto também contém documentação de uma EFI OpenCore 1.0.4 preparada para experimentar o macOS Sonoma. A validação `ocvalidate` passou, mas isso não equivale a confirmar instalação, aceleração gráfica Intel HD 4000, suspensão ou Wi-Fi. Os resultados ainda são experimentais.

Este é um projeto comunitário, sem vínculo com Lenovo ou Apple. Não distribui dumps SPI, firmware proprietário, instalador do macOS nem identificadores pessoais. Leia todos os avisos antes de executar qualquer procedimento.

## Project summary (English)
This repository documents an experimental Lenovo B490 project on one specific Wistron LA48 11264-1M / Intel HM77 system. It covers offline analysis and patching of LenovoWmaPolicyDxe in BIOS H1ET85WW 1.23, local BIOS-region backup, guarded image reconstruction, and a historical selective flashrom write performed under Linux. Three independent 4 MiB reads matched; flashrom reported `VERIFIED`; the owner reported that the Wi-Fi whitelist no longer blocked the replacement card.

This is not a universal BIOS image. Users must verify the exact board revision, firmware, SPI map and their own local backup. Firmware flashing can brick the motherboard; proven external recovery is strongly recommended. The repository also documents an experimental OpenCore 1.0.4 EFI for Sonoma. `ocvalidate` passed, but full Sonoma installation and graphics, sleep and Wi-Fi functionality are not yet confirmed.

## Tags / GitHub topics
Use these repository topics (GitHub accepts lowercase words and hyphens):

`lenovo-b490` `hackintosh` `opencore` `macos-sonoma` `bios-modification` `wifi-whitelist` `whitelist-removal` `flashrom` `ivy-bridge` `intel-hd-4000` `wistron-la48` `hm77` `uefi` `efi`

## Release notes suggestion
`v0.1.0-alpha — Documentation and guarded offline BIOS patch scripts. Hardware validation limited to one Lenovo B490. Sonoma EFI build passed ocvalidate; installation and post-install features remain unverified.`
