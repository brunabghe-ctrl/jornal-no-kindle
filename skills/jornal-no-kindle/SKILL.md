---
name: jornal-no-kindle
description: Monta e envia um jornal pessoal pro Kindle, com capa de primeira página, edição da manhã (tempo, bichos, agenda, notícias) e edição da noite (fofoca, coisas boas, curiosidades, fechamento calmo). Use quando a pessoa pedir "meu jornal", "jornal do Kindle", "edição da manhã/noite", "manda o jornal", quiser configurar o jornal pela primeira vez, mudar fontes, cidade ou bichos, ou agendar o envio automático.
---

# Jornal no Kindle

Um jornal curto, feito pra ler no Kindle no lugar de ficar rolando o feed. Ele tem fim. Duas edições por dia, cada uma pensada pro seu horário:

- **Manhã (5 a 7 minutos):** clareza e ação. Tempo hora a hora e o que vestir, dicas pros bichos, agenda, 3 ou 4 notícias do assunto principal da pessoa, uma coisa pra aprender em 2 minutos.
- **Noite (8 a 10 minutos):** desacelerar. Fofoca e cultura pop contadas com começo, meio e fim, coisas boas, uma curiosidade, um "tira da cabeça" pra anotar no papel o que ficou pra amanhã e um "fim." bem claro.

## 1. Primeira vez: configurar

Procure a configuração em `~/.jornal-no-kindle/config.json`. Se não existir, pergunte (de uma vez, numa mensagem só, em tom de conversa):

1. **O nome do jornal, escolhido por ela.** É o que vai na capa e no título de cada edição. Não decida por ela nem use um nome padrão sem perguntar. Se ela pedir ideias, dê 3 ou 4 opções de estilos diferentes (ex.: "O Jornal da Ana", "Bom Dia, Ana", "A Gazeta da Pipoca", "Diário de Bolso") e deixe ela escolher ou inventar outro. Pergunte também como ela quer ser chamada no texto.
2. Cidade. Rode `python3 scripts/tempo.py --cidade "NOME"` e confirme com ela qual resultado é o certo; guarde latitude, longitude e fuso.
3. Bichos: nome, espécie, raça ou mistura, peso, idade, tipo de pelo e alguma data especial (aniversário).
4. Assuntos da manhã (ex.: IA, carreira, economia) e da noite (ex.: fofoca de famosos, reality, futebol, ciência leve).
5. Fontes preferidas (sites, colunas, newsletters). Se ela não souber, proponha 3 ou 4 conhecidas pro assunto e pergunte.
6. Horários das edições (padrão 6h30 e 21h).
7. O endereço "Enviar para o Kindle" (termina em @kindle.com). Fica na Amazon, em Gerenciar conteúdo e dispositivos → Preferências → Configurações de documentos pessoais. No mesmo lugar, ela precisa aprovar o e-mail que vai enviar o jornal. Essa parte é com ela.

Salve em `~/.jornal-no-kindle/config.json` no formato de `config.exemplo.json`. Esse arquivo é pessoal: nunca o coloque num repositório nem o mande pra ninguém.

## 2. Montar uma edição

1. **Tempo:** `python3 scripts/tempo.py LAT LON FUSO amanha` (manhã do dia seguinte) ou `hoje`. Use os números que o script devolve, sem arredondar pra melhor ou pior. Traduza em decisão: o que vestir, se leva guarda-chuva, se a calçada vai ter gelo.
2. **Bichos:** a partir da sensação térmica, do peso e do pelo de cada um. Bicho pequeno, filhote, idoso ou de pelo fino sente frio antes. Regras gerais pra cães: abaixo de uns -10°C de sensação, ou com sal e gelo na calçada, pensar em bota; cão pequeno ou de pelo fino perto de 0°C já pode precisar de casaco; no calor, encostar a mão no asfalto por 7 segundos. Diga o melhor horário pro passeio e lembre de limpar as patas quando tiver sal ou neve derretida. Escreva sempre que, na dúvida, vale o que o veterinário disser. Lembre datas especiais (aniversário do bicho) alguns dias antes.
3. **Notícias:** busque nas fontes da pessoa o que saiu nas últimas 24 a 48 horas. Abra cada matéria antes de usar.
4. **Escreva** um arquivo `edicao.json` no formato de `edicao.exemplo.json` e rode:
   `python3 scripts/montar.py edicao.json ~/.jornal-no-kindle/edicoes/jornal-AAAA-MM-DD.epub`
   (A capa precisa do Pillow: `pip install pillow`. Sem ele o jornal sai sem capa.)
5. **Confira** a capa antes de enviar: abra o EPUB como zip e olhe `OEBPS/capa.png`. Nada pode estar cortado ou sobreposto.

## 3. Regras de conteúdo (não negociáveis)

- **Nunca invente notícia, fofoca, número ou citação.** Cada item precisa de uma data confirmada na própria página e da fonte no rodapé ("Fonte: Nome do site (9/12)"). Se não achar nada com data, deixe a seção menor ou tire. Um jornal mais curto é melhor que um jornal inventado.
- Se uma fonte bloquear a leitura, use outra e não diga que leu o que não leu.
- Fofoca é contada como história: o que aconteceu, quem reagiu, como está agora. Sem crueldade com pessoa anônima, sem exposição de criança, sem notícia de crime ou tragédia na edição da noite.
- A noite não tem nada que dê vontade de pegar o celular: nada urgente, nada de trabalho, nada de link pra clicar. Termina com "fim." e, se a pessoa quiser, um lembrete de deixar o celular fora do quarto.
- Texto de amiga contando, frases curtas, português do Brasil. Sem tom de coach.
- Nada de HTML no `edicao.json`: só texto, com `**negrito**` quando precisar.

## 4. Enviar pro Kindle

O jornal vai por e-mail, do endereço que a pessoa aprovou na Amazon pro endereço @kindle.com. Escolha o que estiver disponível:

- **Conector do Gmail** (ferramenta `send_message`): anexe o EPUB em base64, com `mimeType` `application/epub+zip`. O arquivo com capa fica em torno de 60 a 70 KB.
- **Gmail aberto no navegador** (Claude no Chrome): nova mensagem, destinatário, assunto, anexar o arquivo pelo campo de arquivo da página, enviar.
- **Sem nenhum dos dois:** diga onde o arquivo foi salvo e peça pra pessoa anexar e mandar ela mesma.

Na primeira vez, mostre e pergunte antes de enviar (veja a seção 5). Depois que ela aprovar e pedir o envio automático, mande sem perguntar, sempre pro mesmo endereço @kindle.com da configuração e nunca pra outro.

Se a Amazon mandar um e-mail pedindo pra confirmar o documento ("Verify request"), avise a pessoa: é ela quem confirma.

## 5. Primeira edição: mostrar antes de aprovar

A primeira edição é sempre de prova, nunca automática:

1. Monte a edição (manhã e noite) normalmente.
2. **Mostre a capa** (a imagem `OEBPS/capa.png` de dentro do EPUB) e **o conteúdo** de cada edição, seção por seção, com as fontes.
3. Pergunte o que ela quer mudar: assuntos, tamanho, tom, fontes, bichos, capa.
4. Ajuste e mostre de novo até ela aprovar. Só então mande pro Kindle.

Só ofereça o envio automático depois que ela aprovar capa e conteúdo. Se ela mudar a configuração depois (novas fontes, novo formato), mostre de novo a primeira edição com a mudança antes de deixar seguir no automático.

## 6. Envio automático

Se a pessoa quiser receber sozinha, crie duas tarefas agendadas (manhã e noite) que rodem esta skill no horário da configuração. Avise que, em tarefas que rodam no computador, ele precisa estar ligado e com o Claude aberto nesse horário.

## 7. Biblioteca sem bagunça

Cada edição vira um documento no Kindle. Use sempre o mesmo padrão de título, com o nome que ela escolheu e a data ("O Jornal da Ana · 10/12") pra que a de hoje fique no topo em "mais recentes". Uma vez por mês, os antigos podem ser apagados na Amazon (Gerenciar conteúdo e dispositivos → Documentos). Apagar não tem volta: só faça isso se a pessoa pedir, mostrando antes a lista do que vai sair.
