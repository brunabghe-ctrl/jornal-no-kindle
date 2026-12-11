# Jornal no Kindle

Um jornal só seu, que chega no Kindle com capa e tudo. Foi feito pra trocar o scroll de antes de dormir por uma leitura que **tem fim**.

Nada de jornal padrão: antes de montar o primeiro, o Claude faz uma entrevista rápida com você. Você escolhe:

- **Quando:** só de manhã, só à noite ou nos dois horários.
- **O que ler:** os assuntos que você gosta (notícias, IA, fofoca, reality, futebol, livros, o que for) e o que você **não** quer ver.
- **Os extras:** previsão do tempo e o que vestir, dicas pro passeio dos seus pets, espaço pra anotar o dia, coisas boas, curiosidades. Só entra o que você marcar.
- **A capa:** primeira página de jornal com as manchetes do dia, ou uma capa simples com um sol de manhã e uma lua à noite.

| Capa de jornal | Capa de ícone (manhã) | Capa de ícone (noite) |
| --- | --- | --- |
| ![Capa de jornal](exemplo/capa-exemplo.png) | ![Capa com sol](exemplo/capa-icone-sol.png) | ![Capa com lua](exemplo/capa-icone-lua.png) |

Quem monta é o Claude, com esta skill. Ele lê as fontes que você escolher, escreve em português do Brasil, faz a capa e manda pro seu Kindle pelo seu Gmail.

## O que você precisa

- Um Kindle com Wi-Fi (qualquer modelo; não precisa desbloquear nada).
- Um plano pago do Claude, com o app no computador (Claude Code ou Cowork).
- Uma conta do Gmail, conectada ao Claude como conector (é só clicar em "Conectar", o passo a passo está abaixo).
- Python 3 no computador. Pra ter capa, também o Pillow: `pip install pillow`.

## Passo 1: preparar o Kindle (5 minutos, na Amazon)

1. Entre em **Gerenciar conteúdo e dispositivos → Preferências → Configurações de documentos pessoais**.
2. Anote o endereço **Enviar para o Kindle** do seu aparelho (termina em `@kindle.com`).
3. Na mesma página, em **Lista de e-mails de documentos pessoais aprovados**, adicione o seu Gmail.

## Passo 2: conectar o Gmail no Claude (1 minuto)

1. No Claude, abra **Configurações → Conectores**.
2. Procure **Gmail** e clique em **Conectar**.
3. Vai abrir uma página do Google. Escolha a sua conta e clique em **Permitir**.

Pronto. Você não precisa fazer login no Gmail dentro do Claude nem digitar senha em lugar nenhum.

## Passo 3: instalar a skill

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

## Passo 4: a entrevista e o primeiro jornal

Numa conversa nova, escreva: **"quero configurar o meu jornal no Kindle"**.

O Claude vai te fazer umas perguntas, poucas de cada vez: o nome do seu jornal, os horários, o que você gosta de ler, os extras, a capa e o endereço do Kindle. Ele não supõe nada sobre você: se você não falar de pet, não tem pet no jornal.

Depois ele monta a primeira edição e **te mostra a capa e o conteúdo antes de mandar**. Você pede os ajustes que quiser. Só depois que você aprovar ele manda pro Kindle.

## Passo 5 (opcional): receber sozinho todo dia

Depois de aprovar a primeira edição, peça: **"agenda o meu jornal"**. O Claude vai te explicar as opções. Resumindo:

| Jeito | Funciona com o computador desligado? | O que precisa |
| --- | --- | --- |
| Tarefa agendada no computador | Não. O computador precisa estar ligado, acordado e com o Claude aberto no horário. | Nada além do app. |
| Uma entrega só, à noite | Precisa do computador ligado só nesse horário. A edição da noite e a da manhã seguinte chegam juntas. | Nada além do app. |
| Tarefa agendada na nuvem | Sim. Roda nos servidores do Claude. | O Gmail conectado e um ambiente com acesso completo à internet (o Claude te mostra como criar, leva 1 minuto). Não precisa de GitHub. |

## Regras que o jornal segue

- Nenhuma notícia inventada. Cada item tem data e fonte no rodapé. Se não achar nada confirmado, a seção fica menor.
- Português do Brasil, revisado antes de chegar em você.
- Manchete que se explica sozinha: quem lê só a capa entende o que aconteceu.
- A edição da noite não tem nada urgente, nada de trabalho e nada pra clicar.
- As dicas pros pets são regras gerais. Na dúvida, vale o que o veterinário disser.
- Os seus dados (cidade, pets, endereço do Kindle) ficam só no seu computador, em `~/.jornal-no-kindle/config.json`.

## A biblioteca do Kindle vai encher?

Cada edição vira um documento. Com o mesmo padrão de título, a de hoje fica sempre no topo em "mais recentes". Uma vez por mês, você pode apagar os antigos em **Gerenciar conteúdo e dispositivos → Documentos**.

## Arquivos

```
skills/jornal-no-kindle/
  SKILL.md                              instruções pro Claude (entrevista, escrita, envio)
  referencias/portugues-do-brasil.md    guia de escrita em português do Brasil
  scripts/tempo.py                      previsão do tempo (Open-Meteo, grátis)
  scripts/montar.py                     capa + EPUB
  config.exemplo.json                   modelo da configuração
  edicao.exemplo.json                   modelo de uma edição
  exemplo/                              as opções de capa
```

---

Feito por Bruna Ghetti, do [@brunahosts](https://instagram.com/brunahosts), com o Claude. Licença MIT: pode usar, mudar e compartilhar.

**English:** a Claude skill that interviews you, then writes a personal daily newspaper (morning, night or both) with a cover and sends it to your Kindle as an EPUB through your connected Gmail. Built to replace bedtime doomscrolling with reading that ends. Content is in Brazilian Portuguese.
