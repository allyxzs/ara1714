# ARA 1714 — Caderno de Levantamento Olímpico

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![Demo do ARA 1714](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="Logo do ARA 1714">

**Passe o magnésio. Seu caderno de arranco e arremesso — técnica, carga e tentativas, na sua própria plataforma.**

O ARA 1714 é um caderno local e privado de levantamento olímpico. Registre
cada sessão (levantamento, peso, séries × reps, acertou ou errou, RPE, notas
de técnica por fase e falhas recorrentes) e ele calcula seu melhor arranco e
arremesso, o total, a taxa de acertos, o volume de treino, as zonas de
intensidade, a fase técnica mais fraca, as falhas mais frequentes, a montagem
de anilhas, a rampa de aquecimento e um plano de tentativas de competição. Só
biblioteca padrão do Python, zero dependências, nada sai da sua máquina.

> ⚠️ É um caderno, não um treinador nem conselho médico. Aprenda a técnica
> com um treinador qualificado, progrida a carga aos poucos e pare se algo doer.

## O que ele faz

- **Melhores marcas e total** — melhor arranco + arremesso acertados, total
  por peso corporal e progressão de recordes.
- **Taxa de acertos e volume** — tentativas acertadas/total e quilos totais.
- **Zonas de intensidade** — reps abaixo de 70%, 70–80%, 80–90% e 90%+ de
  cada melhor marca.
- **Fases da técnica** — posição inicial, puxada, virada, recepção e
  recuperação com nota 1–5, destacando a fase mais fraca.
- **Falhas recorrentes** — braço dobra cedo, barra longe, press-out, split
  curto… contadas em todo o registro.
- **Laboratório de anilhas** — arraste a carga alvo na plataforma com
  magnésio e veja a barra se montar: anilhas por lado para barra de 20 kg ou
  15 kg (incluindo anilhas de ajuste) e a rampa de aquecimento até o alvo.
- **Plano de tentativas** — abertura / segunda / terceira a partir da melhor
  marca e da taxa de acertos (taxa instável abre mais leve).
- **Trilíngue** — interface completa em inglês, português e espanhol com
  seletor; inglês por padrão, preferência salva no navegador.

## Demo

```console
$ ./bin/ara1714 demo --lang pt
ARA 1714 — Caderno de Levantamento Olímpico (demo, 2026-12-18)
- 2026-11-24 clean_jerk       98 kg 3x2 ok  RPE 7
...
- 2026-12-15 snatch           96 kg 1x1 ok  RPE 9
melhores: clean_jerk 119 kg, front_squat 118 kg, jerk 112 kg, power_snatch 74 kg, snatch 96 kg
total 215 kg (2.95x BW) · acertos 96.2% (51/53) · volume 5190 kg · fase mais fraca: turnover
falhas: shallow_dip x2, bar_away x2, split_short x2, press_out x2, early_arm_bend x1, slow_turnover x1, forward_jump x1
tentativas snatch: 88 kg (92%) / 92 kg (96%) / 97 kg (101%)
tentativas clean_jerk: 109 kg (92%) / 114 kg (96%) / 120 kg (101%)

$ ./bin/ara1714 plates 119
119 kg on a 20 kg bar: 25.0 + 20.0 + 2.5 + 2.0 kg per side
warm-up: 20 kg (17%) -> 48 kg (40%) -> 65 kg (55%) -> 83 kg (70%) -> 95 kg (80%) -> 105 kg (88%) -> 112 kg (94%) -> 119 kg (100%)
```

A demo é um bloco de treino fictício fixo (determinístico, offline).

![Interface do ARA 1714](assets/print.png)

![Melhores marcas por sessão](assets/grafico.svg)

## Como rodar

Requer Python 3.10+. Nenhuma dependência para instalar.

```bash
./bin/ara1714 demo                      # bloco de treino fictício
./bin/ara1714 notebook exemplo/treino.json   # seu registro em JSON
./bin/ara1714 plates 119                # anilhas por lado + aquecimento
./bin/ara1714 plates 63 --bar 15        # barra feminina
./bin/ara1714 grafico assets/grafico.svg
./bin/ara1714 serve                     # http://127.0.0.1:17140
./bin/ara1714 --version
make check                              # testes + diff do gráfico + demo
```

Os resumos da CLI aceitam `--lang en|pt|es` e `--bodyweight KG`.

### Formato do registro

```json
{"bodyweight_kg": 73, "entries": [
  {"date": "2026-12-15", "lift": "snatch", "weight_kg": 96, "sets": 1,
   "reps": 1, "made": true, "rpe": 9,
   "technique": {"setup": 5, "pull": 5, "turnover": 4, "catch": 5, "recovery": 5},
   "faults": []}
]}
```

Levantamentos: `snatch`, `clean_jerk`, `power_snatch`, `power_clean`,
`clean`, `jerk`, `front_squat`, `back_squat`.

## API (só local)

O servidor escuta apenas em **127.0.0.1:17140**.

| Rota | Descrição |
|---|---|
| `GET /api/health` | `{"ok": true, "agente": "ara1714", "porta": 17140}` |
| `GET /api/demo` | Análise completa do bloco demo |
| `POST /api/notebook` | `{"entries": [...], "bodyweight_kg": 73}` → análise |
| `POST /api/plates` | `{"weight_kg": 119, "bar_kg": 20}` → anilhas + aquecimento |

## Testes

```bash
make check   # suíte unittest (incl. página trilíngue + READMEs), diff do gráfico, demo
```

## Privacidade

Local por desenho: o servidor escuta só em `127.0.0.1:17140`, sem telemetria,
sem CDN e sem requisição externa. Seu registro nunca sai da máquina, a menos
que você mesmo compartilhe o arquivo.

## Limites honestos

- Sugestões de tentativas e aquecimento são regras aritméticas, não treino.
- A conta de anilhas assume o conjunto padrão (25…0,5 kg com ajuste) e
  incrementos totais de 1 kg.
- Notas de técnica e falhas são o que você registra — o caderno conta, não
  enxerga seus levantamentos.

## Licença

MIT © 2026 allyxzs — veja [LICENSE](LICENSE).
