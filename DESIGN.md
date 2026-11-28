---
version: 1.0
name: Hopnato Data Workshop
description: "Interní datová dílna pro e-shop Hopnato. Vychází z Linear systému: téměř černé plátno #010102, charcoal panely #0f1011 s vlasovými linkami, jediný barevný akcent levandulově modrá #5e6ad2. Hustý, technický, klidný. Žádná dekorace, žádné gradienty, čísla a tabulky jsou hlavní obsah."
colors:
  primary: "#5e6ad2"
  on-primary: "#ffffff"
  primary-hover: "#828fff"
  ink: "#f7f8f8"
  ink-muted: "#d0d6e0"
  ink-subtle: "#8a8f98"
  ink-tertiary: "#62666d"
  canvas: "#010102"
  surface-1: "#0f1011"
  surface-2: "#141516"
  surface-3: "#18191a"
  hairline: "#23252a"
  hairline-strong: "#34343a"
  success: "#27a644"
  warning: "#d9a441"
  danger: "#d9534f"
  info: "#7a7fad"
typography:
  page-title:
    fontFamily: SF Pro Display
    fontSize: 26px
    fontWeight: 600
    lineHeight: 1.2
    letterSpacing: -0.4px
  section-title:
    fontFamily: SF Pro Display
    fontSize: 15px
    fontWeight: 600
    lineHeight: 1.3
    letterSpacing: -0.1px
  body:
    fontFamily: SF Pro Text
    fontSize: 13px
    fontWeight: 400
    lineHeight: 1.5
    letterSpacing: 0px
  label:
    fontFamily: SF Pro Text
    fontSize: 11px
    fontWeight: 500
    lineHeight: 1.3
    letterSpacing: 0.4px
  metric:
    fontFamily: SF Pro Display
    fontSize: 24px
    fontWeight: 600
    lineHeight: 1.1
    letterSpacing: -0.5px
  mono:
    fontFamily: SF Mono
    fontSize: 12px
    fontWeight: 400
    lineHeight: 1.45
    letterSpacing: 0px
spacing:
  xxs: 4px
  xs: 8px
  sm: 12px
  md: 16px
  lg: 24px
  xl: 32px
  xxl: 48px
rounded:
  xs: 4px
  sm: 6px
  md: 8px
  lg: 12px
  pill: 9999px
components:
  kpi:
    background: "{colors.surface-1}"
    border: "1px solid {colors.hairline}"
    radius: "{rounded.md}"
    padding: "{spacing.md}"
  data-table:
    background: "{colors.surface-1}"
    border: "1px solid {colors.hairline}"
    headerBackground: "{colors.surface-2}"
    rowBorder: "1px solid {colors.hairline}"
    font: "{typography.mono}"
  status-pill:
    radius: "{rounded.pill}"
    font: "{typography.label}"
    okColor: "{colors.success}"
    warnColor: "{colors.warning}"
    failColor: "{colors.danger}"
  search-input:
    background: "{colors.surface-2}"
    border: "1px solid {colors.hairline-strong}"
    radius: "{rounded.sm}"
    font: "{typography.body}"
  tab:
    font: "{typography.label}"
    activeUnderline: "2px solid {colors.primary}"
    inactiveColor: "{colors.ink-subtle}"
---

## Overview

Datová dílna není dashboard pro vedení. Je to pohled do kuchyně: co jsme stáhli, odkud, kdy, kolik řádků, co nesedí a co si můžu proklepnout sám. Obrazovka má jediný úkol — dát jistotu, že čísla, o která se opíráme, jsou skutečná a čerstvá.

Tón je technický a klidný. Čísla mluví nahlas, rozhraní zůstává potichu. Nic nesvítí, nic nebliká, žádné grafy jen pro efekt.

## Colors

- **canvas** — plocha celé stránky, `{colors.canvas}`. Jediná opravdu tmavá vrstva.
- **surface-1** — panely a tabulky. Všechno, co drží data, sedí na této vrstvě.
- **surface-2** — hlavičky tabulek a vstupy, o jeden krok světlejší.
- **primary** — jediný akcent. Aktivní záložka, odkaz, fokus. Nikdy na pozadí velkých bloků.
- **success / warning / danger** — jen pro stavové pilulky, nikdy pro dekoraci.
- **ink / ink-muted / ink-subtle** — tři úrovně textu: hodnota, popisek, doplňkový údaj.

## Typography

- **page-title** — název obrazovky, jednou na stránce.
- **section-title** — nadpisy sekcí, malé a pevné.
- **body** — veškerý text a popisky.
- **label** — hlavičky sloupců, záložky a pilulky, s rozestupem písmen.
- **metric** — velká čísla v KPI kartách.
- **mono** — data v tabulkách, aby se sloupce daly porovnávat očima.

## Layout

- Maximální šířka obsahu 1200 px, zarovnání vlevo, žádné centrování karty.
- Rytmus: hlavička, pás KPI, dvě sekce stavu, prohlížeč dat.
- Mezery mezi sekcemi `{spacing.xl}`, uvnitř panelů `{spacing.md}`.
- KPI karty v mřížce, která se na mobilu sype do jednoho sloupce.

## Elevation & Depth

Hloubka se dělá vrstvami a linkami, ne stíny. Panel = `{colors.surface-1}` plus `1px` hairline. Žádné blur, žádné velké stíny.

## Shapes

- Karty a panely `{rounded.md}`.
- Vstupy a malé prvky `{rounded.sm}`.
- Pilulky stavů `{rounded.pill}`.
- Žádné jiné tvary; žádné kruhy, žádné dekorativní ikony.

## Components

- **kpi** — popisek, velké číslo, doplňkový údaj. Čtyři až šest na stránce.
- **data-table** — hlavička na `{colors.surface-2}`, řádky oddělené hairline, mono písmo, čísla zarovnaná vpravo.
- **status-pill** — ok / warn / chybí, barevný text na průhledném pozadí s hairline rámečkem.
- **search-input** — jediné vstupní pole, filtruje tabulku na straně klienta.
- **tab** — přepínání tabulek, aktivní stav podtržením `{colors.primary}`.

## Do's and Don'ts

- Do: jedno číslo, jeden popisek, žádné vysvětlování v UI. Vysvětlení patří do poznámky ve vaultu.
- Do: vždy ukaž datum posledního stažení. Číslo bez data je dohad.
- Do: stav „warn“ znamená něco, co se dá opravit, ne poplach.
- Don't: nepřidávej graf, dokud o něj někdo nepožádá konkrétní otázkou.
- Don't: nepoužívej akcent na víc než jednu věc na obrazovce.
- Don't: neskrývej chyby dat za zelenou barvu.

## Responsive Behavior

- Pod 900 px se KPI mřížka sype do dvou sloupců, pod 600 px do jednoho.
- Tabulky scrollují vodorovně, hlavička zůstává na místě.
- Popisky sekcí se nezmenšují, jen se zkracují.

## Iteration Guide

- Nová data = nová záložka v prohlížeči, ne nová obrazovka.
- Nový stav = nová hodnota v `status-pill`, ne nová barva.
- Když se mění token, mění se i tento soubor; kód a spec nesmí rozejít.

## Known Gaps

- Spec pokrývá jen maintenance obrazovku; plnohodnotný reporting bude potřebovat vlastní komponenty (graf, filtr období).
- Tmavý režim je jediný; světlá varianta není definovaná.
