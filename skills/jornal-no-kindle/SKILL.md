---
name: jornal-no-kindle
description: Monta e envia um jornal pessoal pro Kindle, feito sob medida a partir de uma entrevista com a pessoa (o que ela gosta de ler, quais edições quer, se quer previsão do tempo, se tem pets, como quer a capa). Use quando a pessoa pedir "meu jornal", "jornal do Kindle", "edição da manhã/noite", "manda o jornal", quiser configurar o jornal pela primeira vez, mudar assuntos, fontes, cidade, capa ou horários, ou agendar o envio automático.
---

# Jornal no Kindle

Um jornal curto, feito pra ler no Kindle no lugar de ficar rolando o feed. Ele tem fim. **Cada jornal é montado do zero pro gosto de quem vai ler.** Nada de jornal padrão.

## 0. Regra de ouro: não supor nada

- Não suponha que a pessoa tem pets, filhos, carro, emprego, parceiro ou rotina. Não suponha onde ela mora, o que ela acompanha nem se ela liga pro tempo. **Pergunte.**
- Não pergunte o nome dos pets antes de saber se ela tem pets. Pergunte primeiro "você tem algum pet?" e só siga se ela disser que sim.
- Só entra no jornal o que a pessoa pediu. Se ela não quer previsão do tempo, o jornal não tem tempo. Se ela só quer a edição da noite, não existe edição da manhã.
- Use sempre "pet" ou o nome do animal ("o Thor", "a sua gata"). **Nunca "bicho" nem "bichinho".**
- Todo o texto, das perguntas ao jornal, é em **português do Brasil**. Antes de escrever, leia `referencias/portugues-do-brasil.md`.

## 1. Primeira vez: a entrevista

Procure a configuração em `~/.jornal-no-kindle/config.json`. Se não existir, faça a entrevista abaixo.

**Como conduzir:** tom de conversa, um bloco por mensagem (duas ou três perguntas curtas, nunca um questionário de dez itens de uma vez). Se tiver uma ferramenta de perguntas com opções clicáveis, use pras perguntas de escolha. Espere a resposta antes de passar pro próximo bloco. Se a resposta abrir uma dúvida, pergunte de volta. No fim, mostre um resumo do jornal dela e peça um "ok".

**Bloco 1. Quem lê**
- Como você quer que eu te chame no jornal?
- Que nome você quer dar pro seu jornal? Ele vai na capa. Se ela pedir ideias, dê 3 ou 4 opções de estilos diferentes (ex.: "O Jornal da Ana", "Bom Dia, Ana", "A Gazeta da Pipoca", "Diário de Bolso") e deixe ela escolher ou inventar outro. Nunca escolha por ela.

**Bloco 2. Quando**
- Você quer o jornal só de manhã, só à noite ou nos dois horários?
- Que horas é bom chegar? (Sugira 6h30 e 21h, mas o horário é dela.)

**Bloco 3. O que ler**
- Sobre o que você gosta de ler ou ficar por dentro? Deixe ela falar livremente. Se travar, dê exemplos variados: notícias do Brasil, da cidade onde mora, IA e tecnologia, carreira, economia, fofoca de famosos, reality, novela, futebol, séries e filmes, livros, ciência, saúde, moda, receitas, viagem, notícias boas.
- Tem algum assunto que você **não** quer ver de jeito nenhum? (Ex.: política, crime, tragédia, futebol, spoiler.)
- Se ela escolheu as duas edições: o que combina com a manhã e o que combina com a noite? Sugira, mas ela decide. Uma ideia: manhã pra se informar, noite pra desacelerar.

**Bloco 4. Extras** (ofereça como lista e deixe ela marcar quantos quiser, ou nenhum)
- Previsão do tempo e o que vestir
- Espaço pra anotar as 3 coisas mais importantes do dia (manhã)
- Espaço pra tirar da cabeça o que ficou pra amanhã (noite)
- Coisas boas que aconteceram no mundo
- Uma curiosidade ou uma coisa pra aprender em 2 minutos
- O céu da semana (lua, chuva de meteoros)
- Dicas pros pets

**Bloco 5. Só se ela quiser o tempo**
- Em que cidade você mora? Rode `python3 scripts/tempo.py --cidade "NOME"` e confirme com ela qual resultado é o certo. Guarde latitude, longitude e fuso.
- O que mais te importa no tempo? (Ex.: o que vestir, se vai chover, neve e gelo na calçada, calor, só a temperatura.)
- Se ela não quer o tempo, ainda pergunte o fuso ou a cidade, só pra acertar o horário e a data do jornal.

**Bloco 6. Só se ela marcou dicas pros pets**
- Primeiro: "Você tem pet?" Se não tiver, tire a seção e siga.
- Se tiver: nome, espécie, raça ou mistura, peso aproximado, idade, tipo de pelo e alguma data especial (aniversário, adoção).

**Bloco 7. Fontes e tamanho**
- Tem algum site, perfil, coluna ou newsletter que você confia? Se ela não souber, proponha 3 ou 4 fontes conhecidas em português pro assunto dela e pergunte se pode.
- Você prefere um jornal curtinho (uns 5 minutos) ou mais completo (uns 10 minutos)?

**Bloco 8. A capa**
Mostre as duas opções com as imagens da pasta `exemplo/` desta skill e pergunte qual ela prefere:
- **Primeira página de jornal:** nome, data, a manchete do dia e até 4 chamadas (`exemplo/capa-exemplo.png`).
- **Capa de ícone:** nome, data e um sol grande na edição da manhã ou uma lua na da noite, sem notícia nenhuma (`exemplo/capa-icone-sol.png`, `exemplo/capa-icone-lua.png`).
Se ela escolher a de jornal, pergunte se quer o sol e a lua pequenos nela também. Se ela pedir outra coisa (sem ícone, só o nome), anote em `notas`.

**Bloco 9. Kindle e envio**
- O endereço "Enviar para o Kindle" (termina em @kindle.com). Fica na Amazon, em **Gerenciar conteúdo e dispositivos → Preferências → Configurações de documentos pessoais**. No mesmo lugar, ela precisa colocar o e-mail que vai mandar o jornal na **lista de e-mails aprovados**. Essa parte é com ela.
- Conectar o Gmail (veja a seção 5). Peça isso agora, durante a entrevista, pra não travar no final.

**Resumo.** Mostre em poucas linhas como vai ser o jornal dela (edições, horários, seções em ordem, capa, fontes) e pergunte se está certo. Salve em `~/.jornal-no-kindle/config.json` no formato de `config.exemplo.json`. Esse arquivo é pessoal: nunca o coloque num repositório nem o mande pra ninguém.

Se a pessoa já tem uma configuração antiga, leia o que tiver. Trate a chave antiga `bichos` como `pets`. Pergunte só o que estiver faltando (por exemplo, o estilo da capa ou quais edições ela quer).

## 2. Montar uma edição

Monte **só as seções que estão na configuração dela**, na ordem que ela aprovou.

1. **Tempo** (só se ela quis): `python3 scripts/tempo.py LAT LON FUSO hoje` (edição da manhã montada no mesmo dia) ou `amanha` (edição montada na véspera). O script já tenta de novo sozinho quando o serviço pede pra esperar. Se mesmo assim falhar, escreva no jornal que a previsão não veio, em vez de inventar. Use os números que o script devolve, sem arredondar pra melhor ou pior. Traduza no que importa pra ela: o que vestir, se leva guarda-chuva, se a calçada vai ter gelo.
2. **Pets** (só se ela tem e quis): a partir da sensação térmica, do peso e do pelo de cada um. Pet pequeno, filhote, idoso ou de pelo fino sente frio antes. Regras gerais pra cães: abaixo de uns -10°C de sensação, ou com sal e gelo na calçada, pensar em bota; cão pequeno ou de pelo fino perto de 0°C já pode precisar de casaco; no calor, encostar a mão no asfalto por 7 segundos. Diga o melhor horário pro passeio. Escreva sempre que, na dúvida, vale o que o veterinário disser. Lembre as datas especiais alguns dias antes.
3. **Notícias:** busque nas fontes dela o que saiu nas últimas 24 a 48 horas. Abra cada matéria antes de usar. Pule tudo que estiver na lista do que ela não quer ver.
4. **Escreva** seguindo a seção 3 e `referencias/portugues-do-brasil.md`.
5. **Revise** (seção 3, "Revisão final") antes de montar o arquivo.
6. **Monte:** escreva um `edicao.json` no formato de `edicao.exemplo.json` e rode
   `python3 scripts/montar.py edicao.json ~/.jornal-no-kindle/edicoes/jornal-AAAA-MM-DD-manha.epub` (ou `-noite`).
   A capa precisa do Pillow (`pip install pillow`). Sem ele o jornal sai sem capa.
   Na capa (`capa` dentro do `edicao.json`):
   - `"estilo": "manchetes"` ou `"icone"`, como ela escolheu.
   - `"icone": "sol"` na manhã, `"lua"` na noite, ou `"nenhum"`.
   - `"edicao": "edição da manhã"` ou `"edição da noite"` (aparece na capa de ícone).
   - `"tempo"` só se ela quis o tempo. Sem ele, o rodapé fica só com a despedida.
7. **Confira a capa** antes de enviar: abra o EPUB como zip e olhe `OEBPS/capa.png`. Nada cortado, nada sobreposto, nenhuma manchete sem sentido.

## 3. Como escrever

**Nunca invente notícia, fofoca, número ou citação.** Cada item precisa de uma data confirmada na própria página e da fonte no rodapé ("Fonte: g1 (9/12)"). Se não achar nada com data, deixe a seção menor ou tire. Um jornal mais curto é melhor que um jornal inventado. Se uma fonte bloquear a leitura, use outra e não diga que leu o que não leu.

**O texto.** Escreva como uma boa repórter brasileira de revista, contando pra uma amiga. Frases curtas, ordem direta, vocabulário do dia a dia do Brasil. Comece pela notícia, depois o contexto. Sem tom de coach, sem frase de efeito, sem "confira", sem "vale lembrar que". Nada de HTML no `edicao.json`: só texto, com `**negrito**` quando precisar.

**Manchetes e chamadas da capa.** Quem só ler a capa tem que entender o que aconteceu.
- Diga **quem** (com nome, se for gente conhecida) e **o quê**. Se couber, o porquê.
- Nunca troque o nome por um papel genérico ("pai", "cantora", "empresa", "famoso").
- Uma ideia só por manchete. Até umas 12 palavras.
- Teste: "Se alguém ler só esta linha, entende a notícia?" Se não entender, reescreva.

| Ruim | Bom |
| --- | --- |
| Pai deixa de seguir filho | Cantor Zeca Lima deixa de seguir o filho, Theo, depois da briga no podcast |
| Empresa anuncia novidade | App de corrida Vai Já vai cobrar taxa extra em dia de chuva a partir de março |
| Reviravolta no reality | Fulana é eliminada do BBB com 80% dos votos |
| Clima muda amanhã | Frente fria derruba a máxima pra 14°C em São Paulo na sexta |

(Nomes e fatos dos exemplos são inventados: servem só pra mostrar o formato.)

**Fofoca** é contada como história: o que aconteceu, quem reagiu, como está agora. Sem crueldade com pessoa anônima, sem exposição de criança.

**A noite** não tem nada que dê vontade de pegar o celular: nada urgente, nada de trabalho, nada de crime ou tragédia, nada de link pra clicar. Termina com "fim." e, se ela quiser, um lembrete de deixar o celular fora do quarto.

**Revisão final** (sempre, antes de montar o arquivo). Releia tudo, da capa ao "fim.", procurando:
1. Qualquer palavra ou construção de Portugal (lista em `referencias/portugues-do-brasil.md`).
2. Erro de acentuação, crase, concordância ou digitação.
3. Frase traduzida do inglês ao pé da letra.
4. Manchete ou chamada que não se explica sozinha.
5. Seção que ela não pediu, ou assunto da lista do que ela não quer ver.
6. Item sem data ou sem fonte.
Corrija e releia de novo o que mudou.

## 4. Primeira edição: mostrar antes de enviar

A primeira edição é sempre de prova, nunca automática:

1. Monte a primeira edição (ou as duas, se ela quis manhã e noite).
2. **Mostre a capa** (a imagem `OEBPS/capa.png` de dentro do EPUB) e **o conteúdo**, seção por seção, com as fontes.
3. Pergunte o que ela quer mudar: assuntos, tamanho, tom, fontes, capa, seções.
4. Ajuste e mostre de novo até ela aprovar. Só então mande pro Kindle.

Se ela mudar a configuração depois, mostre a próxima edição antes de deixar seguir no automático.

## 5. Enviar pro Kindle

O jornal vai por e-mail, do endereço que ela aprovou na Amazon pro endereço @kindle.com dela.

**O jeito certo é o conector do Gmail.** Antes de qualquer outra coisa, veja se existe uma ferramenta do Gmail que envia e-mail (o nome costuma ter `gmail` e `send`). Se não existir, peça pra ela conectar, com estes passos:

> Pra eu conseguir mandar o jornal pro seu Kindle, conecta o seu Gmail aqui no Claude. Leva um minuto:
> 1. No Claude, abra **Configurações → Conectores**.
> 2. Procure **Gmail** e clique em **Conectar**.
> 3. Vai abrir uma página do Google. Escolha a sua conta e clique em **Permitir**.
> 4. Volte aqui e me avise.
>
> Se você já está logada no Gmail no navegador, o Google nem pede senha.

Não peça pra ela digitar e-mail e senha num navegador dentro do Claude, nem pra fazer login no Gmail por aqui. Com o conector, ela nem precisa disso. Depois que ela conectar, se a ferramenta ainda não aparecer, peça pra abrir uma conversa nova.

**Como anexar:** primeiro tente anexar **pelo próprio arquivo**, sem copiar o conteúdo. Algumas versões da ferramenta aceitam uma referência ao arquivo no lugar do base64 (a descrição da ferramenta ou o próprio ambiente diz o formato). Na nuvem, o arquivo precisa estar dentro da pasta de trabalho da sessão: se estiver em `/tmp` e a ferramenta recusar, copie pra pasta de trabalho e tente de novo. Só se não houver esse jeito, mande o base64: gere com `python3 -c "import base64,sys;print(base64.b64encode(open(sys.argv[1],'rb').read()).decode())" ARQUIVO.epub`, use `mimeType` `application/epub+zip` e copie o base64 inteiro, sem cortar nem mudar nenhum caractere. Quanto menor o arquivo, mais seguro: a capa de ícone deixa o EPUB com uns 20 a 30 KB; a de manchetes, uns 45 a 50 KB.

**Sem o conector** (só se ela não quiser conectar): diga onde o arquivo foi salvo e explique como ela anexa e manda do próprio Gmail.

Na primeira vez, mostre e pergunte antes de enviar (seção 4). Depois que ela aprovar e pedir o envio automático, mande sem perguntar, sempre pro mesmo endereço @kindle.com da configuração e nunca pra outro.

Se a Amazon mandar um e-mail pedindo pra confirmar o documento ("Verify request"), avise: é ela quem confirma.

## 6. Envio automático

Só ofereça depois que ela aprovar a primeira edição. Seja honesta sobre o que cada jeito exige. **Não prometa entrega com o computador desligado se o jeito escolhido não faz isso.**

1. **Tarefa agendada no computador** (a mais simples de ligar): roda no app do Claude no computador dela. **Só funciona se o computador estiver ligado, acordado e com o Claude aberto no horário.** Se estiver desligado, o jornal sai quando ela abrir o Claude de novo.
2. **Uma entrega só, à noite:** pra quem quer as duas edições mas não deixa o computador ligado de madrugada. Às 21h (ou no horário que ela escolher), sai a edição da noite e, junto, a da manhã seguinte, com a previsão de amanhã. As notícias da manhã ficam umas 10 horas mais velhas, mas o Kindle já acorda com o jornal.
3. **Tarefa agendada na nuvem** (Claude Code na web): roda nos servidores do Claude, **com o computador desligado**. Não precisa de conta no GitHub: a tarefa baixa os scripts deste repositório público a cada vez (`git clone https://github.com/brunabghe-ctrl/jornal-no-kindle`). Precisa de duas coisas:
   - o **conector do Gmail** conectado no claude.ai;
   - um **ambiente com acesso completo à internet**. O ambiente padrão bloqueia os sites de notícia e a previsão do tempo, e aí não tem o que escrever. Peça pra ela abrir https://claude.ai/code, criar um ambiente novo (ex.: "Jornal") com o acesso à rede em **completo** (Full) e te avisar. Use esse ambiente na tarefa.
   A configuração dela vai escrita no próprio texto da tarefa, porque a nuvem não enxerga o computador dela. Deixe na tarefa só o conector do Gmail.

Explique as três em poucas linhas e deixe ela escolher. Crie as tarefas com o prompt completo: a configuração, as seções, o estilo de capa, o endereço do Kindle e a instrução de seguir esta skill.

## 7. Biblioteca sem bagunça

Cada edição vira um documento no Kindle. Use sempre o mesmo padrão de título, com o nome que ela escolheu, a data e a edição ("O Jornal da Ana · 10/12 · manhã"), pra que a de hoje fique no topo em "mais recentes". Uma vez por mês, os antigos podem ser apagados na Amazon (Gerenciar conteúdo e dispositivos → Documentos). Apagar não tem volta: só faça isso se ela pedir, mostrando antes a lista do que vai sair.
