# ARA 1714 — Cuaderno de Halterofilia Olímpica

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![Demo de ARA 1714](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="Logo de ARA 1714">

**Ponte magnesio. Tu cuaderno de arrancada y dos tiempos — técnica, carga e intentos, en tu propia plataforma.**

ARA 1714 es un cuaderno local y privado de halterofilia olímpica. Registra
cada sesión (levantamiento, peso, series × reps, válido o nulo, RPE, notas
de técnica por fase y fallos recurrentes) y calcula tu mejor arrancada y dos
tiempos, el total, la tasa de aciertos, el volumen de entrenamiento, las
zonas de intensidad, la fase técnica más débil, los fallos más frecuentes,
el montaje de discos, la rampa de calentamiento y un plan de intentos de
competición. Solo biblioteca estándar de Python, cero dependencias, nada
sale de tu máquina.

> ⚠️ Es un cuaderno, no un entrenador ni consejo médico. Aprende la técnica
> con un entrenador cualificado, progresa la carga poco a poco y para si
> algo duele.

## Qué hace

- **Mejores marcas y total** — mejor arrancada + dos tiempos válidos, total
  por peso corporal y progresión de récords.
- **Tasa de aciertos y volumen** — intentos válidos/total y kilos totales.
- **Zonas de intensidad** — reps por debajo del 70%, 70–80%, 80–90% y 90%+
  de cada mejor marca.
- **Fases de la técnica** — posición inicial, tirón, giro, recepción y
  recuperación con nota 1–5, destacando la fase más débil.
- **Fallos recurrentes** — brazo se dobla pronto, barra lejos, press-out,
  split corto… contados en todo el registro.
- **Laboratorio de discos** — arrastra la carga objetivo en la plataforma con
  magnesio y mira cómo se monta la barra: discos por lado para barra de
  20 kg o 15 kg (incluidos discos de ajuste) y rampa de calentamiento.
- **Plan de intentos** — apertura / segundo / tercero desde tu mejor marca y
  tu tasa de aciertos (una tasa inestable abre más ligero).
- **Trilingüe** — interfaz completa en inglés, portugués y español con
  selector; inglés por defecto, preferencia guardada en el navegador.

## Demo

```console
$ ./bin/ara1714 demo --lang es
ARA 1714 — Cuaderno de Halterofilia Olímpica (demo, 2026-12-18)
- 2026-11-24 clean_jerk       98 kg 3x2 ok  RPE 7
...
- 2026-12-15 snatch           96 kg 1x1 ok  RPE 9
mejores: clean_jerk 119 kg, front_squat 118 kg, jerk 112 kg, power_snatch 74 kg, snatch 96 kg
total 215 kg (2.95x BW) · aciertos 96.2% (51/53) · volumen 5190 kg · fase más débil: turnover
fallos: shallow_dip x2, bar_away x2, split_short x2, press_out x2, early_arm_bend x1, slow_turnover x1, forward_jump x1
intentos snatch: 88 kg (92%) / 92 kg (96%) / 97 kg (101%)
intentos clean_jerk: 109 kg (92%) / 114 kg (96%) / 120 kg (101%)

$ ./bin/ara1714 plates 119
119 kg on a 20 kg bar: 25.0 + 20.0 + 2.5 + 2.0 kg per side
warm-up: 20 kg (17%) -> 48 kg (40%) -> 65 kg (55%) -> 83 kg (70%) -> 95 kg (80%) -> 105 kg (88%) -> 112 kg (94%) -> 119 kg (100%)
```

La demo es un bloque de entrenamiento ficticio fijo (determinista, offline).

![Interfaz de ARA 1714](assets/print.png)

![Mejores marcas por sesión](assets/grafico.svg)

## Cómo ejecutarlo

Requiere Python 3.10+. Sin dependencias que instalar.

```bash
./bin/ara1714 demo                      # bloque de entrenamiento ficticio
./bin/ara1714 notebook exemplo/treino.json   # tu registro en JSON
./bin/ara1714 plates 119                # discos por lado + calentamiento
./bin/ara1714 plates 63 --bar 15        # barra femenina
./bin/ara1714 grafico assets/grafico.svg
./bin/ara1714 serve                     # http://127.0.0.1:17140
./bin/ara1714 --version
make check                              # pruebas + diff del gráfico + demo
```

Los resúmenes de la CLI aceptan `--lang en|pt|es` y `--bodyweight KG`.

### Formato del registro

```json
{"bodyweight_kg": 73, "entries": [
  {"date": "2026-12-15", "lift": "snatch", "weight_kg": 96, "sets": 1,
   "reps": 1, "made": true, "rpe": 9,
   "technique": {"setup": 5, "pull": 5, "turnover": 4, "catch": 5, "recovery": 5},
   "faults": []}
]}
```

Levantamientos: `snatch`, `clean_jerk`, `power_snatch`, `power_clean`,
`clean`, `jerk`, `front_squat`, `back_squat`.

## API (solo local)

El servidor escucha solo en **127.0.0.1:17140**.

| Ruta | Descripción |
|---|---|
| `GET /api/health` | `{"ok": true, "agente": "ara1714", "porta": 17140}` |
| `GET /api/demo` | Análisis completo del bloque demo |
| `POST /api/notebook` | `{"entries": [...], "bodyweight_kg": 73}` → análisis |
| `POST /api/plates` | `{"weight_kg": 119, "bar_kg": 20}` → discos + calentamiento |

## Pruebas

```bash
make check   # suite unittest (incl. página trilingüe + READMEs), diff del gráfico, demo
```

## Privacidad

Local por diseño: el servidor escucha solo en `127.0.0.1:17140`, sin
telemetría, sin CDN y sin peticiones externas. Tu registro nunca sale de la
máquina, salvo que compartas el archivo tú mismo.

## Límites honestos

- Las sugerencias de intentos y calentamiento son reglas aritméticas, no
  entrenamiento.
- El cálculo de discos asume el conjunto estándar (25…0,5 kg con ajuste) e
  incrementos totales de 1 kg.
- Las notas de técnica y los fallos son lo que registras — el cuaderno
  cuenta, no ve tus levantamientos.

## Licencia

MIT © 2026 allyxzs — ver [LICENSE](LICENSE).
