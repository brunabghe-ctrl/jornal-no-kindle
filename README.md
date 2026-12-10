# Jornal no Kindle

Um jornal só seu, que chega no Kindle duas vezes por dia, com capa de primeira página. Foi feito pra trocar o scroll de antes de dormir por uma leitura que **tem fim**.

![Capa de exemplo](exemplo/capa-exemplo.png)

- **Edição da manhã (uns 5 minutos):** o tempo hora a hora e o que vestir, dicas pro passeio com os seus bichos, espaço pra agenda e as notícias do assunto que você acompanha.
- **Edição da noite (uns 10 minutos):** fofoca e cultura pop contadas com começo, meio e fim, coisas boas, uma curiosidade, um espaço pra anotar o que ficou pra amanhã e um "fim." de verdade.

Quem monta o jornal é o Claude, com esta skill. Ele lê as fontes que você escolher, escreve as edições, faz a capa e manda pro seu Kindle por e-mail.

## O que você precisa

- Um Kindle com Wi-Fi (qualquer modelo; não precisa desbloquear nada).
- Um plano pago do Claude, com o app no computador (Claude Code ou Cowork).
- Um e-mail conectado ao Claude pra fazer o envio (o conector do Gmail funciona), ou o Gmail aberto no Chrome com o Claude no Chrome.
- Python 3 no computador. Pra ter capa, também o Pillow: `pip install pillow`.

## Passo 1: preparar o Kindle (5 minutos, na Amazon)

1. Entre em **Gerenciar conteúdo e dispositivos → Preferências → Configurações de documentos pessoais**.
2. Anote o endereço **Enviar para o Kindle** do seu aparelho (termina em `@kindle.com`).
3. Na mesma página, em **Lista de e-mails de documentos pessoais aprovados**, adicione o e-mail que vai mandar o jornal.

## Passo 2: instalar a skill

**Pelo app do Claude, sem digitar nada:** vá em **Plugins → Marketplace → adicionar**, cole o endereço abaixo e instale o **jornal-no-kindle**.

```
https://github.com/brunabghe-ctrl/jornal-no-kindle
```

**Ou com uma frase:** abra uma conversa nova e mande:

> Instala pra mim o plugin jornal-no-kindle do GitHub brunabghe-ctrl/jornal-no-kindle e depois me ajuda a configurar o meu jornal no Kindle.

O Claude instala sozinho e já começa as perguntas.

**Se preferir fazer na mão:** digite

```
/plugin marketplace add brunabghe-ctrl/jornal-no-kindle
```

e depois

```
/plugin install jornal-no-kindle@jornal-no-kindle
```

**No claude.ai:** baixe este repositório (botão verde **Code → Download ZIP**), compacte só a pasta `skills/jornal-no-kindle` num arquivo .zip e envie em **Configurações → Capacidades → Skills**.

## Passo 3: pedir o primeiro jornal

Numa conversa nova, escreva: **"quero configurar o meu jornal no Kindle"**.

Primeiro você escolhe **o nome do seu jornal**, que vai na capa (se não tiver ideia, o Claude te dá algumas opções). Depois ele pergunta a cidade, os seus bichos, os assuntos da manhã e da noite, as fontes, os horários e o endereço do Kindle. Depois ele monta a primeira edição e **te mostra a capa e o conteúdo antes de mandar**. Você pede os ajustes que quiser. Só depois que você aprovar ele manda pro Kindle.

## Passo 4 (opcional): receber sozinho todo dia

Depois de aprovar a primeira edição, peça: **"agenda o meu jornal pras 6h30 e pras 21h"**.

- **Tarefa agendada no computador:** o computador precisa estar ligado, acordado e com o Claude aberto nesses horários.
- **Tarefa agendada na nuvem:** roda nos servidores do Claude, com o computador desligado. É o melhor jeito pra um jornal diário.

## Regras que o jornal segue

- Nenhuma notícia inventada. Cada item tem data e fonte no rodapé. Se não achar nada confirmado, a seção fica menor.
- A edição da noite não tem nada urgente, nada de trabalho e nada pra clicar.
- As dicas dos bichos são regras gerais. Na dúvida, vale o que o veterinário disser.
- Os seus dados (cidade, bichos, endereço do Kindle) ficam só no seu computador, em `~/.jornal-no-kindle/config.json`.

## A biblioteca do Kindle vai encher?

Cada edição vira um documento. Com o mesmo padrão de título, a de hoje fica sempre no topo em "mais recentes". Uma vez por mês, você pode apagar os antigos em **Gerenciar conteúdo e dispositivos → Documentos**.

## Arquivos

```
skills/jornal-no-kindle/
  SKILL.md               instruções pro Claude
  scripts/tempo.py       previsão do tempo (Open-Meteo, grátis)
  scripts/montar.py      capa + EPUB
  config.exemplo.json    modelo da configuração
  edicao.exemplo.json    modelo de uma edição
```

---

Feito por Bruna Ghetti, do [@brunahosts](https://instagram.com/brunahosts), com o Claude. Licença MIT: pode usar, mudar e compartilhar.

**English:** a Claude skill that writes a personal two-edition daily newspaper (morning and night) with a front-page cover and sends it to your Kindle as an EPUB. Built to replace bedtime doomscrolling with reading that ends. Content is in Brazilian Portuguese.
