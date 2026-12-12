---
marp: true
theme: default
paginate: true
backgroundColor: #ffffff
color: #1e293b
footer: "[Index](#nav-index)"
style: |
  /* Text floor: every text element renders at 24 px or more at 1280x720. */
  section {
    font-family: 'Fira Sans', 'Segoe UI', sans-serif;
    font-size: 28px;
    display: flex;
    flex-flow: column nowrap;
    justify-content: start !important;
    align-content: start;
  }
  h1, h2, h3 { color: #1e40af; }
  h1 { font-size: 48px; }
  h2 { font-size: 40px; }
  h3 { font-size: 32px; }
  code { font-size: 24px; background: #f1f5f9; color: #15803d; }
  pre { background: #f1f5f9; }
  pre code { font-size: 24px; color: #334155; }
  a { color: #b45309; }
  strong { color: #b45309; }
  blockquote { border-left: 4px solid #d97706; color: #64748b; }
  table { font-size: 24px; width: 100%; }
  th { background: #e2e8f0; color: #1e40af; }
  td, th { border-color: #cbd5e1; }
  footer { font-size: 24px; }
  section::after { font-size: 24px; }
  img[alt*="diagram"] { display: block; margin: 0 auto; }
  /* Dark classes: title and lead */
  section.title, section.lead {
    background-color: #1e1e2e !important;
    color: #ffffff !important;
    justify-content: center !important;
  }
  section.title { text-align: center; align-items: center; }
  section.title h1, section.lead h1 { color: #ffffff; font-size: 56px; }
  section.title h2 { color: #fbbf24; }
  section.lead a, section.lead footer, section.lead::after { color: #fbbf24; }
  section.title a, section.title footer, section.title::after { color: #fbbf24; }
  /* Optional section label */
  section.optional h1::after {
    content: " (optional)";
    color: #fbbf24;
    font-size: 32px;
  }
  /* Tool reference entry: one uniform five-field layout */
  section.toolref h2 { border-bottom: 3px solid #d97706; padding-bottom: 8px; }
  section.toolref p { margin: 0.3em 0; }
---

<!-- _class: title -->

# Agentic Engineering

Placeholder: subject and audience level.

<!--
[src: user]
Placeholder.
-->

---

# Session Setup

- Placeholder: this session uses Claude from Anthropic
- Placeholder: other agents and model providers exist

<!--
[src: user]
Placeholder.
-->

---

<a id="nav-index"></a>

# Index

- [1. Background](#nav-s1)
- [2. Big picture](#nav-s2)
- [3. Inside a coding agent](#nav-s3)
- [4. SPARC](#nav-s6)
- [5. Feedback loops](#nav-s7)
- [6. Skills, agents and tools](#nav-s5)
- [7. Tower](#nav-s9)
- [8. Supporting](#nav-s10)

<!--
[src: user]
Placeholder.
-->

---

<a id="nav-s1"></a>

<!-- _class: lead -->

# 1. Background

[Back to index](#nav-index)

<!--
[arc 1 · abstract] [src: .claude/plans/AGENTIC-ENGINEERING-INTRO-01/content/stage-text.md]
Placeholder.
-->

---

# Eight Stages

![Eight stages of adoption](assets/yegge-eight-stages.png)

<!--
[arc 1 · orientation] [src: agentic-engineering-intro-01/assets/yegge-eight-stages.png, .claude/plans/AGENTIC-ENGINEERING-INTRO-01/content/stage-text.md]
Placeholder.
-->

---

# Stages 1 to 4

Placeholder: stage text.

<!--
[arc 1 · complication] [src: .claude/plans/AGENTIC-ENGINEERING-INTRO-01/content/stage-text.md]
Placeholder.
-->

---

# Stages 5 to 8

Placeholder: stage text.

<!--
[arc 1 · evaluation + resolution] [src: .claude/plans/AGENTIC-ENGINEERING-INTRO-01/content/stage-text.md]
Placeholder.
-->

---

# Where We Stand

Placeholder: coda and Yegge credit.

<!--
[arc 1 · coda] [src: credit, .claude/plans/AGENTIC-ENGINEERING-INTRO-01/content/stage-text.md]
Placeholder.
-->

---

<a id="nav-s2"></a>

<!-- _class: lead -->

# 2. Big Picture

[Back to index](#nav-index)

<!--
[arc 2 · abstract] [src: .claude/skills/daily-workflow/SKILL.md]
Placeholder.
-->

---

# Idea to Commit

Placeholder: path of one app.

<!--
[arc 2 · orientation] [src: .claude/skills/daily-workflow/SKILL.md, .claude/patterns/workflow/WORKFLOW-TYPE-NEWT-001.md, .claude/patterns/workflow/WORKFLOW-TYPE-CONT-001.md]
Placeholder.
-->

---

# Who Does What

Placeholder: human, agent or both.

<!--
[arc 2 · orientation] [src: .claude/skills/daily-workflow/SKILL.md]
Placeholder.
-->

---

# A Plain Agent

Placeholder: guesses, duplicates code, skips tests.

<!--
[arc 2 · complication] [src: .claude/skills/daily-workflow/SKILL.md]
Placeholder.
-->

---

<a id="nav-s3"></a>

<!-- _class: lead -->

# 3. Inside a Coding Agent

[Back to index](#nav-index)

<!--
[src: general]
Placeholder.
-->

---

# The Agent Loop

Placeholder.

<!--
[src: general]
word word word word word word word word word word word word word word word word word word word word word word word word word word word word word word word word word word word word word word word word word word word word word word word word word word word word word word word word word word word word word
-->

---

# What a Request Holds

Placeholder.

<!--
[src: general]
Placeholder.
-->

---

# Tools and Tool Calls

Placeholder.

<!--
[src: general]
Placeholder.
-->

---

# Context and Compaction

Placeholder.

<!--
[src: general]
Placeholder.
-->

---

# Permissions and YOLO

Placeholder.

<!--
[src: general]
Placeholder.
-->

---

# Subagents

Placeholder.

<!--
[src: general, .claude/skills/daily-workflow/SKILL.md]
Placeholder.
-->

---

<a id="nav-s6"></a>

<!-- _class: lead -->

# 4. SPARC

[Back to index](#nav-index)

<!--
[src: .claude/skills/architect/SKILL.md]
Placeholder.
-->

---

# What Guessing Costs

Placeholder: one-line recap of the complication.

<!--
[arc 2 · evaluation] [src: .claude/skills/architect/SKILL.md]
Placeholder.
-->

---

# Specification and Architecture

Placeholder.

<!--
[arc 2 · resolution] [src: .claude/skills/architect/SKILL.md, .claude/patterns/workflow/WORKFLOW-STATE-ARCHITECT-001.md]
Placeholder.
-->

---

# Pseudocode and Refinement

Placeholder.

<!--
[arc 2 · resolution] [src: .claude/skills/architect/SKILL.md, .claude/patterns/workflow/WORKFLOW-STATE-ARCHITECT-001.md]
Placeholder.
-->

---

# The Plan

Placeholder.

<!--
[arc 2 · resolution] [src: .claude/skills/impl-plan/SKILL.md]
Placeholder.
-->

---

# The Same App, Built with SPARC

Placeholder: Cohen credit.

<!--
[arc 2 · resolution + coda] [src: credit, .claude/skills/architect/SKILL.md]
Placeholder.
-->

---

<a id="nav-s7"></a>

<!-- _class: lead -->

# 5. Feedback Loops

[Back to index](#nav-index)

<!--
[arc 3 · abstract + orientation] [src: .claude/patterns/workflow/WORKFLOW-STATE-QUALITY-001.md]
Placeholder.
-->

---

# The Problem

Placeholder.

<!--
[arc 3 · complication + evaluation] [src: .claude/patterns/workflow/WORKFLOW-STATE-QUALITY-001.md]
Placeholder.
-->

---

# The Check Loop

Placeholder.

<!--
[arc 3 · resolution] [src: .claude/patterns/workflow/WORKFLOW-STATE-QUALITY-001.md, .claude/patterns/workflow/WORKFLOW-STATE-RETRY-001.md, .claude/agents/daily-workflow/quality-agent.md]
Placeholder.
-->

---

# The Reflection Loop

Placeholder: names reflect-agent.

<!--
[arc 3 · resolution + coda] [src: .claude/patterns/workflow/WORKFLOW-STATE-REFLECT-001.md, .claude/agents/daily-workflow/reflect-agent.md, .claude/patterns/MANIFEST.md]
Placeholder.
-->

---

<a id="nav-s5"></a>

<!-- _class: lead -->

# 6. Skills, Agents and Tools

[Back to index](#nav-index)

<!--
[src: .claude/skills/architect/SKILL.md]
Placeholder.
-->

---

# Definitions

Placeholder: skill, agent, tool.

<!--
[src: general, .claude/skills/architect/SKILL.md, .claude/agents/daily-workflow/reflect-agent.md]
Placeholder.
-->

---

# How an Agent Uses Tools

Placeholder.

<!--
[src: general]
Placeholder.
-->

---

# Credits

Placeholder: Spiridonov and Glebis.

<!--
[src: credit]
Placeholder.
-->

---

<a id="nav-s9"></a>

<!-- _class: lead -->

# 7. Tower

[Back to index](#nav-index)

<!--
[arc 4 · abstract + orientation] [src: .claude/skills/tower-protocol/SKILL.md]
Placeholder.
-->

---

# One Agent, Full Context

Placeholder.

<!--
[arc 4 · complication + evaluation] [src: .claude/skills/tower-protocol/SKILL.md, .claude/patterns/workflow/WORKFLOW-TYPE-COORD-001.md]
Placeholder.
-->

---

# Three Roles

Placeholder: tavuk, gatto, toro.

<!--
[arc 4 · resolution] [src: .claude/skills/tower-protocol/SKILL.md, .claude/patterns/workflow/WORKFLOW-TYPE-COORD-001.md, .claude/patterns/workflow/WORKFLOW-TYPE-WORKER-001.md]
Placeholder.
-->

---

# Tower Verbs

Placeholder.

<!--
[arc 4 · resolution] [src: .claude/skills/tower-protocol/SKILL.md, .claude/skills/tower-send/SKILL.md, .claude/skills/tower-check/SKILL.md, .claude/skills/tower-watch/SKILL.md]
Placeholder.
-->

---

# Assign, Report, Acknowledge

Placeholder.

<!--
[arc 4 · resolution + coda] [src: .claude/skills/tower-protocol/SKILL.md, .claude/patterns/workflow/WORKFLOW-COORD-OPS-001.md]
Placeholder.
-->

---

<a id="nav-s10"></a>

<!-- _class: lead optional -->

# 8. Supporting

[Back to index](#nav-index)

Optional section.

<!--
[src: general]
Placeholder.
-->

---

# MCP

Placeholder: Model Context Protocol. Starting set of tools follows.

<!--
[src: general]
Placeholder.
-->

---

<!-- _class: toolref -->

## zellij

**What**: To be confirmed

**Use when**:

- To be confirmed

**Source**: To be confirmed

**Status**: unconfirmed

<!--
[src: general]
Placeholder.
-->

---

<!-- _class: toolref -->

## agent-browser

**What**: To be confirmed

**Use when**:

- To be confirmed

**Source**: To be confirmed

**Status**: unconfirmed

<!--
[src: .claude/skills/agent-browser/SKILL.md]
Placeholder.
-->

---

<!-- _class: toolref -->

## image-creator

**What**: To be confirmed

**Use when**:

- To be confirmed

**Source**: To be confirmed

**Status**: unconfirmed

<!--
[src: .claude/skills/image-to-comic/SKILL.md]
Placeholder.
-->

---

<!-- _class: toolref -->

## tower

**What**: To be confirmed

**Use when**:

- To be confirmed

**Source**: To be confirmed

**Status**: unconfirmed

<!--
[src: .claude/skills/tower-protocol/SKILL.md]
Placeholder.
-->
