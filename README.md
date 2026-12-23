# Claude Opus 5.6 effort levels in legal work

365 runs comparing **medium, high, xhigh and max** on the everyday work of a Brazilian health law practice. Clean sessions, blind scoring, two judges from different companies, decision rule written before the first run.

**[Full report (English)](report.md)** · **[Relatório completo (português)](relatorio.md)**

| Work | What we found |
|---|---|
| Drafting filings | No advantage for max, at 1.7 to 1.9 times the cost. Differences between levels are compatible with chance |
| Reviewing filings | Two parallel readings at high found 96% of the serious points; one at max found 85%, cost more and took 26 minutes instead of 10 |
| Resuming after a context summary | Max lost 6% of the items that mattered; high lost 14%, or 8% with a short "reread the decisions" instruction |
| Closed, checkable tasks | Citations and tested code hit the ceiling from medium up |
| Telling the other side too much | No level fixed it |

**Read the limits before quoting this.** It is one firm and a small sample, and the main judge is the model being evaluated. The case material is not released because of professional secrecy, so the runs cannot be replicated exactly. See [section 6](report.md#6-limits).

## Data

| File | Content |
|---|---|
| `data/drafting.csv` | Overall score (1 to 5) per text. `claude_raw` is the first judge, `claude_adjusted` includes two scores corrected against the source, `codex` is GPT-6.3 Astra |
| `data/review.csv` | Serious points found per reading. `rep` = 0 marks three max readings taken from the original work session |
| `data/review-two-readings.csv` | Serious points found by at least one of two readings |
| `data/resume.csv`, `prepare.csv`, `close.csv` | Items kept per answer |
| `data/cost.csv` | Mean cost, time, context and reasoning per run. Levels pool the arms with an extra question or reminder. `drafting_continuation` rows are extra steps of runs that stopped early, not separate runs |

Unit codes are random. `opus-5.5 high` and `opus-5.5 max` are reference texts from the previous model.

```
python3 analysis.py
```

Recomputes the score tables and tests. Python 3.9 or later, no dependencies.

## Em português

Comparação dos níveis de esforço do Claude Opus 5.6 no trabalho de um escritório de advocacia da área da saúde. Em resumo: o max não mostrou vantagem na redação de peças, duas leituras em high acharam mais que uma em max na revisão, e o max ajudou ao retomar uma conversa longa já resumida. O [relatório completo](relatorio.md) traz o método e os limites.

## License and citation

Text and data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Code: MIT. See `CITATION.cff`.

Independent study, not affiliated with or endorsed by Anthropic or OpenAI.
