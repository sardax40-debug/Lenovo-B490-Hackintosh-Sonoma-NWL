# BIOS H1ET85WW 1.23 — procedimento documentado (PT-BR)

## Escopo exato

Este procedimento descreve apenas a unidade testada: Lenovo B490 com Wistron LA48, PCB 11264-1M (48.4TD06.01M), Intel HM77, BIOS H1ET85WW 1.23 e topologia SPI detectada de 12 MiB. **Não assuma que outro B490 possui a mesma placa, revisão, firmware, layout ou permissões.** Confirme a identificação física e SMBIOS antes de qualquer operação.

## Risco e recuperação

Gravação incorreta pode impedir o POST e exigir programador externo. No caso documentado, o CH341A não conseguiu ler os chips utilizados; não havia recuperação externa comprovada. Portanto, o sucesso histórico não transforma este procedimento em seguro. Não grave sem uma forma de recuperação testada, alimentação estável, bateria carregada e cópias do backup guardadas fora do notebook.

## O que é necessário

- LMDE/Linux compatível, `flashrom` 1.4.0 no caso documentado, `python3`, `sha256sum`, `cmp`, `tar`.
- Pacote oficial Lenovo `h9et92ww.zip` obtido da Lenovo. O pacote examinado continha `Copy machine/H1ET85WW.IMG`, além de imagens H5ET/H9ET. **Não substitua por H5ET ou H9ET.**
- UEFITool/UEFIExtract e UEFIReplace Classic 0.28.0 para extração e substituição do módulo.
- Backup local da região BIOS de 4 MiB, obtido do próprio equipamento.

## Passo 1 — identificar o hardware e o mapa SPI

Antes de seguir, recolha fabricante/modelo da placa, versão da BIOS e chipset. No equipamento de referência, flashrom informou:

- Flash total: 12 MiB (`0x000000–0xBFFFFF`)
- Descriptor: `0x000000–0x000FFF`, read-only
- Intel ME: `0x001000–0x7FFFFF`, bloqueada
- BIOS: `0x800000–0xBFFFFF`, read-write

Esses endereços são observações da unidade testada, não uma regra para todos os B490. Pare se o mapa apresentado pelo seu equipamento for diferente.

## Passo 2 — fazer e validar backup (somente leitura)

No equipamento de referência, cada leitura da região BIOS gerou 4.194.304 bytes:

```sh
mkdir -p "$HOME/B490-MOD/Backup-SPI"
cd "$HOME/B490-MOD/Backup-SPI"
sudo flashrom -p internal --ifd -i bios:BIOS-Backup-01.bin -r leitura01.bin
sudo flashrom -p internal --ifd -i bios:BIOS-Backup-02.bin -r leitura02.bin
sudo flashrom -p internal --ifd -i bios:BIOS-Backup-03.bin -r leitura03.bin
cmp BIOS-Backup-01.bin BIOS-Backup-02.bin
cmp BIOS-Backup-01.bin BIOS-Backup-03.bin
stat -c '%n %s bytes' BIOS-Backup-*.bin
sha256sum BIOS-Backup-*.bin
```

Confirme que as três leituras são idênticas e têm 4.194.304 bytes. Copie pelo menos duas cópias para mídias diferentes. O hash observado na unidade de referência foi `d0becd82fbb7b75d9be49cf07f6daf826ba2195ce51218f8421847351bf0712c`; o hash do backup de outra unidade será diferente e isso é esperado. **Não publique o backup.** Este é backup da região BIOS, não dump integral da SPI.

## Passo 3 — obter e verificar o firmware de origem

Baixe o pacote Lenovo `h9et92ww.zip` diretamente do domínio oficial da Lenovo e verifique o conteúdo:

```sh
unzip -l h9et92ww.zip
unzip -p h9et92ww.zip 'Copy machine/H1ET85WW.IMG' > H1ET85WW.IMG
sha256sum H1ET85WW.IMG
```

O arquivo precisa ser exatamente o firmware H1ET85WW esperado. Não use imagem de outra versão/modelo. Guarde o ZIP original e anote a origem e o hash local.

## Passo 4 — extrair e modificar o módulo

1. Abra `H1ET85WW.IMG` no UEFIExtract.
2. Localize o módulo `LenovoWmaPolicyDxe` pelo GUID `79E0EDD7-9D1D-4F41-AE1A-F896169E5216`.
3. Extraia o conteúdo PE32 (`body.bin`), não o contêiner FFS inteiro.
4. Execute o patch offline deste repositório:

```sh
python3 BIOS/patch_module.py body.bin modified.efi
```

O script verifica o SHA-256 e os bytes esperados do módulo de entrada e saída. Se qualquer verificação falhar, interrompa. Não tente adaptar offsets manualmente.

## Passo 5 — substituir o módulo e reconstruir candidato

Com UEFIReplace Classic 0.28.0, use a imagem exata e o GUID acima. A sintaxe usada na sessão documentada foi:

```sh
UEFIReplace H1ET85WW.IMG 79E0EDD7-9D1D-4F41-AE1A-F896169E5216 10 modified.efi
```

O arquivo reconstruído foi então combinado com o backup local por meio do script:

```sh
python3 BIOS/prepare_candidate.py H1ET85WW.IMG H1ET85WW.IMG.patched BIOS-Backup-01.bin candidate.bin
```

O script valida hashes esperados e exige que o volume local correspondente seja idêntico ao firmware-base antes de compor a imagem. Ele cria um candidato de 4 MiB e não grava hardware. Se a origem, hashes, tamanho ou comparação não corresponderem, pare. Não desative as verificações.

## Passo 6 — validação antes de qualquer gravação

```sh
stat -c '%n %s bytes' candidate.bin
sha256sum candidate.bin
```

O candidato da unidade documentada teve SHA-256 `687d4056b8c3d07da512848393468157757c6901706818b1d2d920a8259dca6e`. Isso serve apenas para identificar aquele artefato de referência; uma reconstrução local só deve coincidir se todos os insumos forem exatamente iguais. Analise a estrutura UEFI e compare o candidato com o backup. Parser sem erros não garante inicialização.

## Passo 7 — gravação: histórico, não recomendação universal

Na unidade de referência, `flashrom 1.4.0` detectou uma região BIOS gravável e as regiões Descriptor/ME protegidas. O arquivo de 4 MiB foi colocado no offset `0x800000` de um arquivo de 12 MiB preenchido com `0xFF`, e a escrita foi restrita pela região IFD `bios`. O resultado foi:

```text
Erase/write done from 800000 to bfffff
Verifying flash... VERIFIED.
```

Isso é apenas o registro de um resultado histórico em uma unidade. **Não copie comandos de gravação sem verificar novamente o mapa SPI, o tamanho total, a região selecionada e a compatibilidade exata do candidato.** Os 8 MiB de preenchimento `0xFF` não são firmware válido e nunca devem ser gravados em toda a SPI. Não use `--noverify-all` para contornar um mapa desconhecido ou uma falha de verificação. Se a ferramenta indicar região diferente, proteção diferente, tamanho diferente ou erro, pare. O projeto não fornece script de gravação automática.

## Passo 8 — primeiro boot e teste

Após uma gravação verificada, o primeiro teste deve ser com a placa Wi-Fi original e configuração mínima. Verifique POST, Setup, boot e estabilidade antes de testar outra placa. Desligue completamente antes de trocar módulos internos. Registre modelo e ID da placa Wi-Fi testada. A whitelist removida não garante compatibilidade elétrica, firmware ou driver.

## Resultados e limites

O proprietário confirmou a remoção do bloqueio em uma unidade. A gravação verificada não comprova confiabilidade a longo prazo nem compatibilidade com todos os B490. Não publique ROMs, dumps, backups ou dados pessoais. Distribua apenas scripts e instruções, respeitando a licença do firmware Lenovo e dos componentes de terceiros.
