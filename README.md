<p align="center"><img src="assets/banner.svg" alt="claude-skills-public — Varela Insights" width="100%"></p>
<p align="center">
  <img src="https://img.shields.io/badge/skills-17%20razonamiento-0a0e1a?style=flat-square" alt="Skills">
  <img src="https://img.shields.io/badge/license-MIT-22c55e?style=flat-square" alt="MIT">
  <a href="https://www.varelainsights.com/"><img src="https://img.shields.io/badge/by-Varela%20Insights-6aa0ff?style=flat-square" alt="Varela Insights"></a>
</p>

# claude-skills-public

Skills de razonamiento para **Claude Code** (CLI de Anthropic) — metodologías reutilizables basadas en frameworks públicos (Lean, falsación Popperiana, ISO/IEC 42001, Pareto, CPMAI).

Versión pública y sanitizada del conjunto de skills de razonamiento. Sin credenciales, sin datos de clientes, sin infraestructura interna — solo la metodología, lista para que cualquier persona o equipo la use.

---

## Skills incluidos

| Skill | Para qué sirve | Base |
|-------|----------------|------|
| `agotar-alternativas` | Antes de declarar que algo "no existe / no se puede": agota los métodos de prueba restantes, sobre todo si el usuario disputa la negación | Epistemología operativa |
| `planteamiento` | Gate de entrada: define el problema y su causa raíz (7 campos + 5-Whys) ANTES de especificar o construir | CPMAI Fase I + 5-Whys |
| `analisis-previo-de-fallos` | Fracaso prospectivo ANTES de build/ship/deploy — imagina cómo falla antes de que falle | Premortem (Gary Klein) |
| `refutar` | Falsación popperiana operacional — mata un claim/cifra antes de construir encima | Karl Popper |
| `revision-de-desperdicios` | Elimina muda (desperdicio) en vibecoding + infra: previene acumulación y barre lo acumulado | Lean / TPS (Ohno), Poppendieck |
| `matriz-de-decision` | Matriz multicriterio ponderada para elegir entre opciones | Análisis de decisión |
| `donde-estoy` | Inventario verificado en vivo (4 tiers Kano) + objetivo + matriz de decisión + recomendación con hueco explícito | Kano + análisis de decisión |
| `aclarar-paso-a-paso` | Clarifica requisitos con preguntas de opción múltiple UNA A LA VEZ | UX conversacional |
| `documentar-avances` | Cierra y documenta una sesión de trabajo en una sola pasada | Bitácora + Trinity de manuales |
| `gestion-de-ia-iso-42001` | Playbook para aplicar ISO/IEC 42001:2023 (AI Management System) | ISO/IEC 42001:2023 |
| `niveles-de-autonomia` | Asigna nivel de autonomía T0/T1/T2 a cada tarea según riesgo | ISO 42001 A.6 + CPMAI |
| `revisar-siglas-y-afirmaciones` | Gate pre-entrega: caza acrónimos sin métricas y claims sin evidencia en PDFs/propuestas | Mueller alert |
| `reescribir-instrucciones` | Reescritura disciplinada de system prompts en producción que fallan | Ingeniería de prompts |
| `ciclo-de-trabajo` | Conductor del embudo canónico: lleva UNA tarea del problema al done verificado encadenando todos los gates (planteamiento→spec→pre-flight→premortem→build→e2e→refutar→retro) | CPMAI + ágil |
| `especificacion` | Gate SPEC: 7 campos (qué/por qué/dónde/cómo/casos borde/verificación/rollback) antes de escribir código; spec-lite por default, SDD pleno solo cuando el riesgo lo paga | Spec-driven development |
| `verificacion-previa` | Gate PRE-FLIGHT: verifica EN VIVO ubicación, tráfico, propiedad, método de deploy, rollback y radio de daño antes de tocar nada | Checklist de aviación |
| `prueba-de-extremo-a-extremo` | Gate de SALIDA (Definition of Done): verificación end-to-end por tipo de tarea que toca el truth-maker, no un proxy, con control negativo | Anti-Gettier (Sosa/Goldman) |

---

## Instalación

```bash
git clone https://github.com/varelaia/claude-skills-public.git ~/claude-skills-public
cd ~/claude-skills-public && ./install.sh
```

El instalador requiere Python 3. Instala los 17 skills para Claude Code, Codex y Antigravity en sus rutas de descubrimiento. GLM los hereda de Claude. Las instalaciones anteriores y las carpetas personales se conservan. Los archivos gestionados se actualizan al repetir la instalación; cualquier edición personal se informa y se conserva.

Para elegir uno, usa `./install.sh matriz-de-decision`. El instalador también acepta el nombre anterior `decision-matrix`. Reinicia el cliente y pide «usa matriz-de-decision» o escribe `/matriz-de-decision` en Claude.

---

## Filosofía

> **Los skills son playbooks que los agentes usan como referencia.** La mayoría no se invoca directo — se leen dentro de sesiones de agentes para dar doctrina y estructura.

Principios:
- **De-risk primero.** Ataca el supuesto que puede matar la operación.
- **Gates cableados > disciplina.** Lo opt-in se omite bajo presión de entrega.
- **Falsabilidad.** Toda métrica se mide antes/después con el mismo comando.
- **Progressive disclosure.** Descripción corta + cuerpo conciso + detalle pesado bajo demanda.

---

## Sanitización

Esta es una versión **sanitizada** de un conjunto privado más grande (~80 skills). El proceso de sanitización:

1. Selecciona solo skills de razonamiento basados en **frameworks públicos** (excluye metodología propietaria de agencia).
2. Elimina: credenciales, tokens, IPs, dominios internos, datos de clientes, paths internos.
3. Generaliza: nombres propios de usuarios, infraestructura, herramientas internas, sesiones internas.
4. Preserva: la metodología, las citas académicas, las tablas de comandos técnicos, los ejemplos genéricos.

Cada skill debe ser comprensible y útil sin conocimiento de su origen.

---

## Licencia

MIT — ver [`LICENSE`](LICENSE). Úsalo, adáptalo, compártelo.

## Créditos

Compilado y mantenido por **Irving Varela** ([@varelaia](https://github.com/varelaia)). Doctrina CPMAI + Premortem Gates.
