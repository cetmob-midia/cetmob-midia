# Rodízio de inovação: @ufpel_uergs.cetmob

Pedido do Fábio em 22/12/2026. Cada post novo (carrossel ou Reel, local ou internacional) recebe **uma** inovação, na ordem 1 → 2 → 3 → 5. A 4 (post em parceria com UFPel/UERGS) ficou **fora** por decisão do Fábio.

**Regra de escolha:** o post leva a **primeira inovação pendente que combina com o formato dele**. Se nenhuma pendente combinar, o post sai no padrão. Quando todas estiverem feitas, o rodízio acaba e os posts voltam ao padrão (até o Fábio decidir quais viram regra fixa).

**Status:** só marque "feita" **depois** que o post for publicado, com o nº do post e a data, no mesmo push que atualiza o LOG.md. Se o post não for aprovado ou publicado, a inovação continua pendente. Na mensagem de aprovação ao Fábio, diga qual inovação o post traz.

| Ordem | Inovação | Formatos | Previsão | Status |
|---|---|---|---|---|
| 1 | Slide animado no carrossel | Carrossel | 31/12 (carrossel internacional) | feita: post07, 31/12/2026 |
| 2 | Reel com mais ritmo | Reel | 24/12 (Reel internacional) | feita: reel06, 24/12/2026 |
| 3 | Story de divulgação do post | Carrossel ou Reel | 28/12 (Reel local) | feita: reel07, 28/12/2026 |
| 5 | Quiz no final | Carrossel ou Reel | 04/01 (Reel local) | pendente |

A previsão vale se os posts saírem nas datas da cadência. Se algum atrasar ou não sair, siga a regra de escolha, não as datas.

---

## 1. Slide animado no carrossel

- **Um** slide do carrossel vira vídeo: o do número ou gráfico principal (o 2º ou o 3º). A **capa continua imagem fixa**, porque no perfil a miniatura de um vídeo é o primeiro quadro, e numa capa animada esse quadro sai quase vazio.
- MP4 1080×1350, 30 fps, 5 a 8 s, H.264 com trilha AAC silenciosa. O estado final fica parado por pelo menos 1,5 s e precisa ser legível sozinho, igual a um slide estático.
- Animações sóbrias: número contando, barra crescendo, linha ou rota se desenhando, entrada escalonada dos elementos. Nada piscando, nada girando.
- Modelo: `tools/carrossel/slide_animado_exemplo.html` (função `render(t)`). Grave com `python3 tools/carrossel/grava_slide.py <slide.html> <AAAA-MM/postNN/cetmob_postNN_slideMM.mp4> <duração> escuro|claro`. O fundo da quinzena entra automaticamente. Confira o `_ultimo.png` antes de enviar (e não o deixe na pasta do post).
- Publicação: em `create_carousel_post`, esse item vai com `video_url` (sem `alt_text`, que só vale para imagens). Os demais seguem com `image_url` e `alt_text`. Descreva o conteúdo do slide animado na legenda.

## 2. Reel com mais ritmo

- Cenas de 3 a 4 s (no máximo 5), de 7 a 9 cenas, mantendo o total de 25 a 35 s.
- Toda cena tem movimento: pelo menos um elemento animado (número contando, barra, diagrama ou rota se desenhando, entrada escalonada de linhas). Nenhuma cena só com texto parado.
- Transições curtas (até 0,3 s) e gancho nos primeiros 2 s, com o número mais forte da pauta.
- Continua valendo o resto do guia: área segura, assinatura com o @, sem música.

## 3. Story de divulgação do post

- Junto com o post, produza um Story 1080×1920: a capa ou o número principal adaptados ao formato vertical, com o texto "Post novo no perfil" e o gancho. Pode ser imagem (JPEG) ou vídeo de 5 a 15 s. Texto entre y = 250 e 1550 px.
- Salve como `story.jpg` ou `story.mp4` na pasta do post e envie a prévia **junto** com a do post. O "aprovado" do Fábio vale para os dois.
- Publicação: logo depois do post, `create_story` (`image_url` ou `video_url`, link raw do GitHub). Registre o media id do Story na mesma linha do LOG.md.
- Enquete e quiz em Story não podem ser postos pela API. Avise o Fábio de que ele pode adicionar pelo celular, se quiser.

## 5. Quiz no final

- Uma pergunta técnica ligada à lição de engenharia do post, com 3 alternativas (A, B, C) e uma só correta, que venha dos números verificados do próprio post.
- Carrossel: a pergunta fica no slide 4 e a resposta, com a explicação em 1 ou 2 linhas, no início do slide 5 (antes da linha do tempo e das fontes).
- Reel: a pergunta aparece numa cena, depois uma contagem de 3 s e então a resposta revelada, antes da assinatura.
- Legenda: "Responda A, B ou C nos comentários antes de ver a resposta!" A tarefa de moderação vai encontrar essas respostas nos comentários.
