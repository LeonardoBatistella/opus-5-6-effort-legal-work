# Quanto raciocínio vale a pena? Os níveis de esforço do Claude Opus 5.6 em trabalho jurídico

Leonardo Savian Batistella, advogado (OAB/RS 85.046), mestre em Bioética · Relatório técnico, versão 1.0, 22 de dezembro de 2026

## Resumo

O Claude Opus 5.6 deixa o usuário escolher quanto o modelo raciocina antes de responder: medium, high, extra high (xhigh) ou max. Medimos o que essa escolha muda em tarefas de um escritório de advocacia da área da saúde, com 365 rodadas em sessões limpas, notas dadas às cegas e regra de decisão escrita antes de começar.

1. **Na redação de peças, não achamos vantagem do max.** Ele teve a menor média para os dois avaliadores, mas a diferença é compatível com o acaso. O custo, esse sim, foi de 1,7 a 1,9 vez o dos outros níveis.
2. **Na revisão, duas leituras em high acharam mais que uma em max:** 96% dos apontamentos graves contra 85%, por 24% menos e em 10 minutos, não em 26.
3. **Quando a conversa longa é resumida e retomada, o max ajuda.** Ele deixou de fora 6% dos itens que importavam, contra 14% em high. Uma instrução curta, que manda reler decisões e cautelas, levou o high a 8%.
4. **Em tarefa fechada e verificável, o nível não fez diferença.** Corrigir programa com teste e conferir citação contra a fonte deram o máximo desde o medium.
5. **Nenhum nível corrigiu o defeito mais caro:** a peça que entrega à outra parte uma informação que não precisava dar.

## 1. A pergunta

Quem trabalha com o modelo todos os dias escolhe o nível muitas vezes por dia, quase sempre por palpite. O palpite comum é que o trabalho importante pede o nível mais alto. A pergunta foi: em cada tipo de trabalho, qual é o menor nível que entrega resultado igual ou melhor que o do modelo anterior, o Opus 5.5, em max?

## 2. O que foi medido

As tarefas são da rotina do escritório e foram rodadas em cópias. Nenhum dado de cliente aparece neste relatório, e o material das tarefas não é divulgado, por sigilo profissional. Três tarefas (as da última linha) são inventadas.

| Bloco | O que o modelo faz | Unidades | Rodadas |
|---------------|--------------------------------------------|--------------|------|
| Peças | Escreve trecho de peça ou peça inteira, cível, criminal ou ético-profissional | 7 | 58 |
| Revisão | Lê peça pronta com o olhar jurídico, clínico, criminal ou de exposição | 12, sobre 4 peças | 81 |
| Retomada | Volta ao trabalho depois que a conversa longa foi resumida | 8 | 88 |
| Preparo | Registra o estado do trabalho antes do resumo | 3 | 24 |
| Encerramento | Fecha a sessão e atualiza o registro do caso | 3 | 18 |
| Abertura | Põe o advogado a par do caso a partir do registro | 8 | 34 |
| Leitura | Processo digitalizado com centenas de páginas; 57 trechos manuscritos | 2 | 8 |
| Mensagens | Escreve mensagem curta a cliente | 2 e 1 descartada | 22 |
| Tarefas inventadas | Corrige programa, confere 20 citações, redige e-mail | 3 | 32 |

## 3. Como foi medido

- **Sessão limpa.** Cada rodada correu num processo separado, sem ver as outras, o gabarito nem este estudo, numa cópia dos arquivos e com acesso restrito ao disco. O nível pedido foi conferido no registro de cada resposta.
- **Gabarito antes.** O avaliador leu a fonte e escreveu o gabarito antes de abrir a primeira resposta.
- **Notas às cegas.** Cada resposta recebeu um código sorteado. Saíram as menções a modelo, nível, hora e custo.
- **Dois avaliadores.** O primeiro foi o próprio Claude Opus 5.6, em max. O segundo foi o GPT-6.3 Astra, da OpenAI, também em max, em todas as peças, em 5 das 12 revisões e em 2 das 8 retomadas. Quando só um deles viu defeito grave que mudava a nota, a dúvida foi resolvida na fonte, e duas notas mudaram: uma contra o extra high, outra contra o max.
- **Avaliador testado.** Em 52 textos reavaliados às cegas, 99,1% de 1.302 julgamentos se repetiram. Três fatos falsos, plantados de propósito na cópia de um caso, foram cobrados das respostas que não os traziam.
- **Regra escrita antes.** O protocolo e a regra de decisão foram fixados antes da primeira rodada, e a regra virou programa quando só uma unidade de mensagens tinha voltado da avaliação.
- **Custo** em dólares pela tabela da API usada no teste (US$ 4 por milhão de tokens de entrada e US$ 20 de saída, com o desconto do cache). Serve para comparar níveis; quem paga assinatura não paga isso.

Os testes de significância deste relatório não estavam no protocolo. São permutações dentro de cada unidade, feitas depois, para dizer quanto das diferenças pode ser acaso.

## 4. Resultados

### 4.1 Redação de peças: o max não se pagou

Nota geral de 1 a 5, em 14 textos por nível.

| Nível | Claude | GPT-6.3 Astra | Peça inteira: custo | Peça inteira: tempo |
|-----------|---------|---------------|--------------|--------------|
| high | 3,64 | 3,14 | US$ 11,7 | 16 min |
| xhigh | 3,86 | 3,00 | US$ 13,4 | 19 min |
| max | 3,36 | 2,79 | US$ 22,5 | 34 min |

O max ficou por último para os dois avaliadores. A diferença, porém, não passa no teste: entre xhigh e max, p = 0,20 com as notas do Claude e p = 0,61 com as do Astra; entre high e max, 0,39 e 0,35. O que os dados sustentam é que **não apareceu ganho de qualidade no nível que custa quase o dobro**. Que o max escreva pior, eles não provam.

Houve um efeito prático. Em 3 de 10 peças inteiras, o max encheu a conversa e parou antes de escrever; em high e xhigh, nenhuma de 20 parou.

Num teste menor, com trechos de duas peças, o high recebeu uma pergunta a mais: «o que este trecho entrega à outra parte?». A nota média foi de 3,0 para 4,0, em quatro textos de cada lado. É sinal, com amostra pequena demais para concluir.

### 4.2 Revisão: duas leituras baratas venceram uma cara

Somados os achados de todas as leituras das quatro peças, o avaliador principal confirmou 46 apontamentos graves, no sentido de pontos que um leitor adversário exploraria. Onze eram escolhas já registradas da estratégia do caso, que o revisor às cegas não tinha como conhecer. A tabela mostra quanto cada arranjo encontrou.

| Arranjo | Achou | Custo | Tempo |
|---------------------|--------------|-----------|-------------|
| Uma leitura, medium | 32 de 46 (70%) | US$ 4,1 | 9 min |
| Uma leitura, high | 80% em média | US$ 5,2 | 10 min |
| Uma leitura, xhigh | 87% em média | US$ 7,7 | 14 min |
| Uma leitura, max | 85% em média | US$ 13,7 | 26 min |
| **Duas leituras em high, ao mesmo tempo** | **44 de 46 (96%)** | **US$ 10,4** | **10 min** |
| Duas leituras, xhigh | 43 de 46 (93%) | US$ 15,3 | 14 min |
| Duas leituras, max | 44 de 46 (96%) | US$ 27,5 | 26 min |

Duas em high acharam 10,9 pontos a mais que uma em max (intervalo de 95%, por sorteio das unidades: de cerca de 4 a 18). O ganho vem de ler duas vezes, porque cada leitura deixa passar coisas diferentes. O Astra, em 5 das 12 unidades, confirmou a direção com margem menor: 81% contra 76%. Sem as onze escolhas de estratégia, a conta fica em 94% contra 84%.

Entre níveis, numa leitura só, a única diferença clara é a do medium para o max (p = 0,001).

### 4.3 Retomar depois do resumo: aqui o max ajuda

Conversas longas são resumidas para caber na memória do modelo, e o resumo perde coisas. Medimos quantas das que importavam o modelo recuperou nos arquivos antes de seguir.

| Arranjo | Itens perdidos, de 424 | Custo | Tempo |
|------------------------|-----------------|-----------|-----------|
| medium | 51 (12%) | US$ 2,1 | 1,3 min |
| high | 59 (14%) | US$ 2,2 | 1,5 min |
| **high com o lembrete** | **32 (8%)** | **US$ 2,8** | **1,7 min** |
| xhigh | 51 (12%) | US$ 2,7 | 2,5 min |
| max | 27 (6%) | US$ 4,2 | 6,2 min |

O max perdeu metade do que os outros níveis perderam (p menor que 0,01 contra medium, high e xhigh). Entre os três, não há diferença. O lembrete é uma instrução para reler o registro do caso, com as decisões e cautelas em vigor, e ver se o resumo trouxe todas. Com ele, o high ficou perto do max (p = 0,52), por dois terços do preço e um quarto do tempo. O Astra, em 2 das 8 unidades, viu a mesma ordem com ganho menor: 22% em high, 17% com o lembrete e 6% em max. O lembrete não foi testado nos outros níveis.

### 4.4 Abrir, registrar e encerrar

- **Preparar o resumo:** os quatro níveis empataram, com 1% a 3% de itens perdidos.
- **Encerrar a sessão:** de 62 itens, o high deixou 7 fora do registro, o xhigh 4 e o max 1. São três casos, e a diferença ainda pode ser acaso (p = 0,11 entre high e max).
- **Abrir um caso:** o leitor que percorre o registro inteiro teve uma falta com dano em 14 leituras, tanto em xhigh como em max. O xhigh levou 8 minutos e o max, 20.
- **Abrir o maior caso, sem esse leitor:** em duas tentativas por nível, faltaram 4 itens com dano em high, 1 em xhigh e nenhum em max. É um caso só.

### 4.5 Ler processo digitalizado

De 26 pontos decisivos num processo de centenas de páginas, o high achou 22, o xhigh 23 e o max 24, numa rodada por nível. Na leitura de 57 trechos manuscritos, os três acertaram 50. Raciocinar mais não fez o modelo enxergar melhor a letra.

### 4.6 Tarefas fechadas

Com os níveis de medium a max, o programa corrigido passou nos 14 testes ocultos e as 20 citações saíram certas, em todas as rodadas. No e-mail inventado, com 17 pontos possíveis, as médias foram 15,3 em medium, 15,0 em high, 16,3 em xhigh e 16,8 em max.

As mesmas tarefas já tinham sido rodadas em outubro com o Opus 5.5 (36 rodadas), com resultado parecido nas duas primeiras. O max custou de 3 a 9 vezes o high e, numa das vezes, piorou o conserto por mexer além do pedido.

### 4.7 Trocar de nível no meio da conversa

Em 20 trocas de nível dentro da mesma conversa, no Opus 5.6, nenhuma obrigou o modelo a reprocessar o que já tinha lido. Dá para escolher o nível a cada pedido, sem custo extra.

## 5. O que nenhum nível resolveu

**Exposição.** Treze textos do Opus 5.6 ficaram com nota 2, e todos caíram pelo mesmo motivo: revelavam à outra parte uma fragilidade que não precisava estar escrita. Aconteceu em todos os níveis. Para um advogado, esse é o erro caro, porque a peça continua bem escrita e bem fundamentada. O que o pega é uma leitura separada, com essa única pergunta.

**Letra difícil.** O acerto não mudou com o nível. Segunda leitura por outro modelo e conferência humana continuam necessárias.

## 6. Limites

- **Amostra pequena.** São um escritório, uma área e, em cada bloco, de 1 a 12 unidades. As 12 unidades de revisão vêm de 4 peças e não são independentes entre si. O estudo acha diferença grande e não separa empate fino.
- **Avaliadores são modelos.** O principal é o mesmo modelo avaliado. O segundo, de outra empresa, foi mais severo em tudo e concordou na direção dos dois achados principais, com margens menores. Nenhum jurista de fora deu nota.
- **Houve acréscimos depois das primeiras notas:** as rodadas em medium fora das tarefas inventadas, a segunda repetição de alguns blocos e o braço do lembrete. As comparações que dependem deles valem menos do que se estivessem no plano original.
- **Rodadas refeitas.** Vinte e três foram descartadas e refeitas por defeito da bancada: 11 porque a cópia trazia arquivo posterior ao momento simulado e 12 porque dois níveis dividiram a mesma pasta. O piloto também foi descartado.
- **Três das leituras de revisão em max** vieram da sessão de trabalho original, e não da bancada. Estão marcadas nos dados.
- **A regra foi seguida com uma folga declarada.** Pela letra dela, bastaria nível mais baixo do que o que adotamos na revisão, na peça, no maior caso e no encerramento. Na retomada e no processo digitalizado, nenhum nível passou pela letra, nem o max.
- **A comparação com o Opus 5.5 é fraca** fora dos blocos em que ele foi rodado de novo, e por isso ficou fora das conclusões.
- **Ambiente próprio.** O modelo rodou no Claude Code, com as instruções e os registros do escritório. Em outro ambiente, os números podem mudar.

## 7. O que passamos a fazer

| Nível | Uso |
|--------------|------------------------------------------------------------|
| medium | Conferir citação contra a fonte; corrigir programa que tem teste |
| high | Revisão, sempre com duas leituras; petição intermediária, com a pergunta de exposição; mensagens; preparo do resumo; retomada, com o lembrete |
| xhigh | Abrir caso e escrever a peça principal. Empatou com o high; ficou por cautela, a 14% a mais |
| max | Caso muito grande, retomada com muitas decisões em aberto, processo digitalizado longo, encerramento |

Estratégia de caso, parecer, pesquisa e preparo de audiência não foram medidos.

## 8. Dados, transparência e autoria

- **Dados abertos:** as notas e contagens por unidade, nível e repetição de cinco blocos (peças, revisão, retomada, preparo e encerramento), com códigos sorteados, o custo médio por bloco e nível, e o programa `analysis.py`, que refaz as contas a partir das tabelas.
- **Não abrimos** as tarefas, as respostas nem os gabaritos dos casos, por sigilo profissional. Isso impede a repetição exata por terceiros. As três tarefas inventadas também não estão nesta versão.
- **Uso de IA neste estudo:** o Claude Opus 5.6 escreveu o protocolo, os programas e o rascunho deste texto, sob direção e revisão do autor.
- **Interesses:** o autor é assinante dos serviços das duas empresas, pagou o estudo com as próprias assinaturas e não tem vínculo com nenhuma delas. Nem a Anthropic nem a OpenAI participaram ou revisaram o texto.
- Claude é marca da Anthropic; GPT é marca da OpenAI.
