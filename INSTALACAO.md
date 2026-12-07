# Instalação (feita uma vez)

Custo: **R$ 0** com o endereço gratuito do GitHub. Domínio próprio (ex.: serpolitica.com.br) custa cerca de R$ 40 por ano no Registro.br; confira o valor na hora.

## Como funciona
- Cada ensaio é um arquivo de texto em `content/ensaios/`.
- O **GitHub** guarda os arquivos e, a cada alteração, gera o site de novo e o publica no **GitHub Pages** (gratuito).
- O **Pages CMS** é o painel de escrita: um formulário que grava esses arquivos.
- O visual é todo gerado pela pasta `gerador/`. Quem escreve não precisa tocar nela.

## Passo a passo
1. Crie uma conta gratuita em **github.com** (a conta da pessoa que vai escrever).
2. Crie um repositório **público**. Dica: se o nome for `SEUUSUARIO.github.io`, o site fica em `https://SEUUSUARIO.github.io/`; com outro nome, fica em `https://SEUUSUARIO.github.io/NOME/`.
3. Envie todos os arquivos desta pasta para o repositório, **incluindo os ocultos** `.github` e `.pages.yml`. O jeito mais seguro é o aplicativo **GitHub Desktop**: abra a pasta e publique. Pelo navegador, arraste a pasta inteira em "Add file > Upload files" e confira depois se `.github/workflows/publicar.yml` e `.pages.yml` estão lá. Se faltarem, use "Add file > Create new file" e cole o conteúdo.
4. No repositório: **Settings > Pages > Source: GitHub Actions**.
5. Aba **Actions**: aguarde o primeiro "Publicar site" ficar verde (1 a 3 minutos). O endereço do site aparece em Settings > Pages.
6. Abra **app.pagescms.org**, entre com o GitHub e autorize o acesso ao repositório. O painel já lê o `.pages.yml`.
7. Teste: crie um ensaio de teste, salve, espere o site atualizar e depois apague.

## Domínio próprio (opcional)
1. Registre o domínio no Registro.br.
2. No repositório: Settings > Pages > Custom domain, e digite o domínio.
3. No painel de DNS do domínio, crie um registro CNAME apontando `www` para `SEUUSUARIO.github.io` (o GitHub mostra as instruções exatas).
4. Marque "Enforce HTTPS" quando ficar disponível.

## O que não foi testado
Esta versão foi montada e testada **sem acesso à internet**: o gerador roda e produz o site, mas o login do Pages CMS, a publicação no GitHub Pages e o domínio só podem ser conferidos na primeira instalação. Reserve uns minutos para o teste do passo 7.

## Limites conhecidos
- As fotos do acervo vêm da Wikimedia Commons por link; se um arquivo for removido de lá, a imagem some.
- A newsletter e o formulário de contato do site ainda são demonstração e não enviam nada.
- Regerar o site leva menos de 1 minuto.
