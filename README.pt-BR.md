# Video Production: uma skill para o Claude

*[Read in English](README.md)*

Uma skill do [Claude Code](https://claude.com/claude-code) para produzir um vídeo explicativo
narrado para o YouTube **uma etapa aprovada por vez**, da ideia ao envio agendado.

A ordem põe as decisões mais baratas primeiro. A tese, os fatos e o roteiro ficam travados
antes de qualquer desenho; todo rascunho usa uma voz grátis; a voz paga lê o roteiro final uma
vez só; e o render demorado, em alta qualidade, acontece uma vez, no fim. Cada etapa termina
com a sua aprovação explícita, registrada num diário do vídeo e numa página de revisão.

Ela nasceu na produção dos primeiros vídeos de um canal de finanças animado, sem rosto e
desenhado em código, então puxa para esse tipo de vídeo. As etapas servem para qualquer vídeo
explicativo narrado. Para o visual, o apresentador e o elenco do canal, veja a skill irmã
[channel-identity](https://github.com/AndreZAraujo/channel-identity-skill).

## O processo

| # | Etapa | Você revisa |
|---|-------|-------------|
| 0 | Briefing | duração, formato, prazo |
| 1 | Tese e ângulo | 3–4 ângulos com gancho de exemplo e os dados; os pontos-chave; uma consulta curta a pessoas do público |
| 2 | Pesquisa | tabela de fatos, cada número com a fonte |
| 3 | Estrutura | 2–3 planos de capítulos com tempos |
| 4 | Roteiro | a narração, com o que aparece na tela em cada fala, e uma revisão de retenção em sugestões numeradas |
| 5 | Voz de trabalho | a narração inteira numa voz grátis |
| 6 | Storyboard | quadros numerados e personagens novos |
| 7 | Animatic e teste com o público | os quadros no tempo da voz; opções de transição; 3–5 pessoas de fora assistem e explicam de volta |
| 8 | Animação | um capítulo por vez |
| 9 | Som e mixagem | o vídeo com música e efeitos, em cerca de −14 LUFS |
| 10 | Revisão final | dados refeitos, legibilidade, sincronia, nenhum trecho parado |
| 11 | Voz final | a voz paga, uma vez, com a animação ressincronizada |
| 12 | Master de envio | o arquivo em 2560×1440 com áudio a 48 kHz |
| 13 | Embalagem | 3 pares de título e miniatura para o teste A/B, descrição, legendas |
| 14 | Retrospectiva | o que levou rodadas e as mudanças no processo |

## Instalação

**Como plugin (Claude Code):**

```
/plugin marketplace add AndreZAraujo/video-production-skill
/plugin install video-production@video-production
```

**À mão:** copie `skills/video-production/` para `~/.claude/skills/` (ou para
`.claude/skills/` dentro de um projeto).

Depois peça algo como *"vamos fazer o próximo vídeo do meu canal"*.

### Requisitos

- ffmpeg
- Python 3 com numpy e `faster-whisper` (marcação das palavras e legendas, rodando no seu computador)
- Algo que desenhe os quadros (a skill channel-identity tem um renderizador com Chrome headless)

## O que tem dentro

```
skills/video-production/
  SKILL.md                  o processo que o Claude segue
  references/steps.md       cada etapa: o que trava, o que mostrar, armadilhas
  references/lessons.md     erros e descobertas de uso real
  references/notebook.md    como a página de revisão é organizada
  scripts/words.py          marcação das palavras de qualquer áudio (faster-whisper, local, grátis)
  scripts/make_srt.py       legendas SRT exatas, sem as repetições que a transcrição inventa
  scripts/check_video.sh    formato, volume, trechos parados e trechos pretos
  scripts/master_1440.sh    o master de envio em 2560x1440, áudio 48 kHz e cor BT.709
```

## Observações

- **Fonte em tudo.** Todo número na tela ou no roteiro tem fonte, e o que dá para recalcular a
  partir dos dados brutos é recalculado na revisão.
- **Pergunta antes de gastar.** Créditos de voz e de música pagas só são usados com o seu sim.
- **Efeitos sonoros de gravações reais** (CC0 ou domínio público, com a lista de fontes)
  funcionaram muito melhor que os sintetizados.

## Licença

MIT. Veja [LICENSE](LICENSE).
