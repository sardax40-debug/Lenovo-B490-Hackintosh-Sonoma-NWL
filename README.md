# Lenovo B490 — BIOS whitelist removal e Hackintosh Sonoma (experimental)

**Projeto comunitário, experimental e não afiliado à Lenovo ou à Apple.** Documenta uma investigação feita em um Lenovo B490 específico, com placa Wistron LA48, PCB 11264-1M (48.4TD06.01M), chipset Intel HM77 e BIOS H1ET85WW 1.23.

> **Aviso importante:** modificar ou gravar firmware pode inutilizar a placa-mãe. O procedimento foi observado em apenas uma unidade. Não aplique em outro B490 sem confirmar placa, revisão, chips SPI, região e versão exata do firmware. Um resultado `VERIFIED` confirma os bytes gravados, não garante POST ou funcionamento. É fortemente recomendável ter recuperação externa comprovada antes de gravar.

## O que foi efetivamente observado

- Três leituras da região BIOS, cada uma com 4.194.304 bytes, produziram o mesmo SHA-256: `d0becd82fbb7b75d9be49cf07f6daf826ba2195ce51218f8421847351bf0712c`.
- O flashrom 1.4.0 detectou 12 MiB no conjunto SPI; no equipamento testado, o descriptor era somente leitura, a região ME estava bloqueada e a região BIOS (4 MiB, endereço SPI `0x800000–0xBFFFFF`) era gravável.
- A gravação seletiva da região BIOS terminou com `Erase/write done from 800000 to bfffff` e `Verifying flash... VERIFIED.`
- O proprietário confirmou que a whitelist deixou de bloquear a placa Wi-Fi após o procedimento.
- Foi construída uma EFI OpenCore 1.0.4 e `ocvalidate` não apontou problemas de configuração. Isso **não** comprova instalação completa do Sonoma, aceleração da HD 4000, suspensão, áudio ou Wi-Fi.

## Hardware documentado

- Lenovo B490; placa Wistron LA48, PCB 11264-1M (48.4TD06.01M)
- Intel HM77; Core i3-3110M Ivy Bridge; Intel HD Graphics 4000
- Ethernet Realtek RTL8111; áudio Realtek ALC269VC
- Wi-Fi interno Atheros AR9485
- Adaptador USB TP-Link TL-WN821N V5/V6, USB ID `2357:0107`, identificado como RTL8192EU. O `Info.plist` do driver fornecido pelo usuário continha uma personality para esse ID; funcionamento em Sonoma não foi confirmado.

## Comece aqui

1. Leia [BIOS: limites, preparação e procedimento](Documentation/BIOS.md).
2. Leia [Sonoma e EFI](Documentation/Sonoma.md). O instalador e a EFI continuam experimentais.
3. Consulte [fontes e licenças de terceiros](Documentation/Third-party.md).
4. Para criar conta, publicar e atualizar este repositório, leia [Guia GitHub](Documentation/GitHub-Publicar-e-Atualizar.md).

## O que este repositório distribui

Scripts e documentação para reconstrução offline e diagnóstico. **Não distribui dump SPI, BIOS Lenovo modificada, instalador macOS, SMBIOS pessoal nem kexts de terceiros.** O utilizador deve obter o firmware de origem por meios legítimos, criar e guardar o próprio backup, e verificar licenças e compatibilidade dos componentes externos.

## Limites conhecidos

- A modificação de BIOS foi verificada em uma única unidade e numa configuração exata; não é um firmware universal.
- A remoção de whitelist não significa que qualquer placa Wi-Fi seja eletricamente ou logicamente compatível.
- A EFI gerada passou pelo `ocvalidate` correspondente ao OpenCore 1.0.4; isso não substitui testes reais.
- Intel HD 4000 não tem aceleração gráfica nativa no Sonoma; qualquer patch legado é externo, não oficial e pode quebrar após atualizações.
- Sonoma em hardware Ivy Bridge não é suportado oficialmente pela Apple.

## Tópicos sugeridos para GitHub

`lenovo-b490` · `hackintosh` · `opencore` · `macos-sonoma` · `bios-modification` · `whitelist-removal` · `flashrom` · `ivy-bridge` · `intel-hd-4000` · `wistron`

## Contribuições

Correções de documentação, logs anonimizados, compatibilidade de componentes e melhorias de scripts são bem-vindos. Não envie dumps SPI, números de série, UUID/MLB/ROM, endereços MAC, tokens, senhas ou firmware proprietário. Leia [CONTRIBUTING.md](CONTRIBUTING.md) antes de abrir uma contribuição.
