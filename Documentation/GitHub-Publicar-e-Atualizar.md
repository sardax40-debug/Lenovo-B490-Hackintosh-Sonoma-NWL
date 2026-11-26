# Criar conta, publicar e atualizar este repositório no GitHub

Este guia explica como criar uma conta gratuita, publicar o projeto pela interface do navegador e enviar atualizações futuras. O GitHub exige que o próprio titular conclua o cadastro, confirme o e-mail e aceite os termos. Não compartilhe sua senha, códigos de verificação ou tokens com terceiros.

## 1. Criar sua conta gratuita

1. Abra https://github.com/signup.
2. Informe um endereço de e-mail que você controla, escolha uma senha forte e exclusiva e escolha seu nome de usuário.
3. Conclua a verificação solicitada pelo GitHub (pode incluir um desafio antirobô).
4. Abra seu e-mail e confirme o endereço, seguindo a mensagem do GitHub.
5. Entre em https://github.com/.
6. Nas configurações de segurança, ative a autenticação de dois fatores (2FA) e guarde os códigos de recuperação em local seguro.

Não é necessário contratar um plano pago para manter um repositório público comum.

## 2. Criar o repositório público

1. Entre na sua conta e acesse https://github.com/new.
2. Em **Repository name**, use `Lenovo-B490-Hackintosh-Sonoma-NWL`.
3. Em **Description**, pode usar: `Documentação comunitária para Lenovo B490: investigação da whitelist da BIOS e preparação experimental do OpenCore para macOS Sonoma`.
4. Selecione **Public**.
5. Não marque a criação automática de README, `.gitignore` ou licença, pois estes arquivos já estão no pacote.
6. Clique em **Create repository**.

## 3. Publicar o pacote pela interface web (sem terminal)

1. Baixe `Lenovo-B490-GitHub-Ready.zip` e extraia o ZIP no computador. Não envie o ZIP fechado.
2. Abra a pasta extraída `Lenovo-B490-GitHub-Ready`.
3. No repositório recém-criado, escolha **Add file → Upload files**.
4. Arraste para a página o conteúdo da pasta do projeto: `README.md`, `.gitignore`, `BIOS/`, `Scripts/` e `Documentation/`. Envie os arquivos e pastas, não uma pasta externa duplicada.
5. Aguarde o carregamento terminar.
6. Em **Commit changes**, escreva `Publica versão inicial da documentação e scripts` e confirme em **Commit changes**.
7. Volte à página principal do repositório e confira se o README e as três pastas aparecem.

Se a interface não aceitar arrastar pastas, abra cada pasta no GitHub e use **Add file → Upload files** para enviar seus arquivos. O GitHub também permite criar arquivos diretamente pelo navegador.

## 4. Como atualizar o projeto pelo navegador

Para corrigir um texto ou atualizar um arquivo individual:

1. Abra o repositório no GitHub.
2. Navegue até o arquivo, por exemplo `Documentation/Sonoma.md`.
3. Clique no ícone de lápis (**Edit this file**), faça a alteração e revise o texto.
4. Clique em **Commit changes**.

Para substituir ou adicionar vários arquivos:

1. Prepare localmente a nova versão e mantenha a mesma estrutura de pastas.
2. No repositório, abra a pasta de destino e escolha **Add file → Upload files**.
3. Arraste os arquivos novos ou substitutos.
4. Confira cuidadosamente os nomes e caminhos. O GitHub cria ou atualiza arquivos com o mesmo caminho.
5. Registre o que mudou no campo de commit, por exemplo `Atualiza instruções de instalação Sonoma`.
6. Clique em **Commit changes**.

Não apague arquivos existentes só porque não aparecem no novo pacote. Confira antes se a remoção é intencional.

## 5. Atualizar pelo terminal do LMDE (opcional)

Depois da primeira publicação, este método é mais prático para atualizações frequentes. Instale Git:

```bash
sudo apt update
sudo apt install -y git
```

Na primeira vez, clone seu repositório (substitua `SEU-USUARIO` pelo nome de usuário real):

```bash
git clone https://github.com/SEU-USUARIO/Lenovo-B490-Hackintosh-Sonoma-NWL.git
cd Lenovo-B490-Hackintosh-Sonoma-NWL
```

Copie os arquivos alterados para as pastas correspondentes dentro desse diretório. Depois revise o que será enviado:

```bash
git status
git diff
```

Adicione e publique as mudanças:

```bash
git add README.md Documentation/ BIOS/ Scripts/
git commit -m "Descreve resumidamente a atualização"
git push
```

Na primeira operação de `push`, o GitHub pode solicitar autenticação. Não use sua senha normal da conta como senha do Git via HTTPS. Siga o fluxo de autenticação do navegador ou configure um método oficial de autenticação, como Git Credential Manager ou SSH, conforme a documentação do GitHub.

## 6. O que revisar antes de cada atualização pública

- Não incluir dumps SPI, imagens completas de BIOS, arquivos `.bin`, `.rom`, `.cap` ou firmware Lenovo sem verificar direitos de redistribuição.
- Não publicar número de série, UUID, MLB, ROM, endereços MAC, logs com dados pessoais ou identificadores SMBIOS gerados para seu equipamento.
- Não publicar senhas, tokens, chaves privadas, cookies ou códigos de recuperação.
- Não incluir instaladores do macOS, imagens de instalação Apple ou kexts/drivers de terceiros sem verificar a licença e a permissão de redistribuição.
- Atualizar a documentação para separar claramente resultados comprovados, hipóteses e itens ainda não testados.
- Registrar a versão do OpenCore, kexts, ferramentas e hashes dos artefatos que realmente foram testados.
- Manter backups locais privados, fora do repositório público.

## 7. Como informar uma nova versão

Quando uma atualização importante estiver pronta:

1. Atualize o `README.md` com o que mudou e o que foi testado.
2. Atualize os documentos específicos em `Documentation/`.
3. Faça um commit com uma mensagem clara.
4. Na página do GitHub, abra **Releases → Draft a new release**.
5. Crie uma tag, por exemplo `v0.2.0-alpha`, descreva as alterações e publique a release.
6. Só anexe binários quando sua origem, licença, segurança e compatibilidade tiverem sido verificadas.

## Links oficiais

- Cadastro: https://github.com/signup
- Criar repositório: https://github.com/new
- Documentação para criar conta: https://docs.github.com/pt/account-and-profile/how-tos/account-management/creating-an-account-on-github
- Documentação para enviar arquivos: https://docs.github.com/pt/repositories/working-with-files/managing-files/adding-a-file-to-a-repository
- Documentação Git: https://docs.github.com/pt/get-started/using-git/about-git
- Autenticação Git: https://docs.github.com/pt/authentication/keeping-your-account-and-data-secure/about-authentication-to-github
