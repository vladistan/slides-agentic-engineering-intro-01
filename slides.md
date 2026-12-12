---
marp: true
theme: default
paginate: true
backgroundColor: #fbfdff
color: #101820
footer: "[☰](#nav-index)"
style: |
  /* Text floor: every text element renders at 24 px or more at 1280x720. */
  section {
    font-family: system-ui, -apple-system, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif;
    font-size: 28px;
    display: flex;
    flex-flow: column nowrap;
    justify-content: start !important;
    align-content: start;
  }
  h1, h2, h3 { color: #0b3447; }
  h1 { font-size: 48px; }
  h2 { font-size: 40px; }
  h3 { font-size: 32px; }
  code { font-size: 24px; background: #e9f2f8; color: #101820; }
  pre { background: #e9f2f8; }
  pre code { font-size: 24px; color: #101820; }
  a { color: #00678f; }
  strong { color: #0b3447; }
  blockquote { border-left: 4px solid #009edb; color: #445b6b; }
  table { font-size: 24px; display: table; width: 100%; }
  th { background: #e4f0f8; color: #0b3447; }
  td, th { border-color: #c3d7e4; padding: .35em .7em; }
  li { margin: .45em 0; line-height: 1.55; }
  h2 { margin: 0 0 .7em; }
  footer { font-size: 24px; }
  footer a { color: #3f5666; text-decoration: none; }
  section::after { font-size: 24px; color: #445b6b; }
  img[alt*="diagram"] { display: block; margin: 0 auto; }
  section img { mix-blend-mode: multiply; }
  /* Header: section progress bar over a thin label bar */
  header { left: 0; right: 0; top: 0; padding: 0; }
  header { text-align: left; }
  header .pb { display: flex; gap: 4px; height: 8px; }
  header .pb a { flex: 1; background: #c3d7e4; }
  header .pb a.on { background: #00678f; }
  header .hb { position: absolute; left: 0; right: 0; top: 672px; height: 48px; font-size: 24px; line-height: 48px; padding: 0 78px; color: #e6edf3; background: linear-gradient(135deg, #141112 0%, #0d3a4d 100%); }
  section:not(.lead):not(.title) { padding-top: 104px; padding-bottom: 70px; }
  section:not(.lead):not(.title) > h1 { position: absolute; top: 8px; left: 0; right: 0; margin: 0; padding: 0 78px; height: 66px; line-height: 66px; font-size: 36px; border-bottom: 1px solid #c3d7e4; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
  section:not(.lead):not(.title) footer { left: 28px; bottom: 0; height: 48px; line-height: 48px; padding: 0; z-index: 2; }
  section:not(.lead):not(.title) footer a { color: #b3adaf; }
  section:not(.lead):not(.title)::after { right: 28px; bottom: 0; height: 48px; line-height: 48px; padding: 0; color: #e6edf3; z-index: 2; }
  section.title header .pb a { background: #4a4446; }
  section.title header .pb a.on { background: #4cc3ee; }
  section.title header .hb { color: #b3adaf; border-bottom-color: #4a4446; }
  section.lead header { display: none; }
  section.title header { display: none; }
  /* Dark classes: title and lead */
  section.title, section.lead {
    background: linear-gradient(135deg, #141112 0%, #0d3a4d 100%) !important;
    color: #e6edf3 !important;
    justify-content: center !important;
  }
  section.title { text-align: center; align-items: center; }
  section.title h1, section.lead h1 { color: #e6edf3; font-size: 56px; }
  section.title h2 { color: #4cc3ee; }
  section.lead a, section.lead footer, section.lead::after { color: #4cc3ee; }
  section.title a, section.title footer, section.title::after { color: #4cc3ee; }
  section.title footer a, section.lead footer a { color: #b3adaf; }
  /* Optional section label */
  section.optional h1::after {
    content: " (optional)";
    color: #4cc3ee;
    font-size: 32px;
  }
  /* Tool reference entry: one uniform five-field layout */
  .stage { display: flex; gap: 48px; flex: 1; align-items: stretch; }
  .stage.r { flex-direction: row-reverse; }
  .stage > p { width: 46%; margin: 0; align-self: center; }
  .stage img { width: 100%; }
  .stage .txt { flex: 1; display: flex; flex-direction: column; position: relative; }
  .stage .txt > :not(.num) { position: relative; z-index: 1; }
  .stage .num { position: absolute; left: 50%; top: 50%; transform: translate(-50%, -50%); font-size: 300px; font-weight: 800; line-height: 1; color: rgba(0, 158, 219, 0.07); z-index: 0; pointer-events: none; }
  .credit { margin: auto 0 40px; font-size: 16px; text-align: right; }
  section.toolref h2 { border-bottom: 3px solid #009edb; padding-bottom: 8px; }
  section.toolref p { margin: 0.3em 0; }
  .stage .pic { width:46%; align-self:center; display:flex; justify-content:center; }
  .stage .pic svg { width:320px; height:320px; fill:none; stroke:#8fb3c7; stroke-width:1.5; stroke-linecap:round; stroke-linejoin:round; }
  .tl.w5 { margin:34px -20px 0; }
  .tl.w5 .bx { width:196px; }
  .tl.w3 { margin:34px 40px 0; }
  .tl.w3 .bx { width:290px; }
  .tl.w3 .bx::after { display:none; }
  .tl.w3 .pc { height:190px; }
  .tl.w3 .pc svg { width:130px; height:130px; }
  .tl.w3 .pc img { height:170px; }
  .tl.w3 .hd { font-size:30px; padding:12px 0; }
  .tl .ds { border-top:2px solid #c3d7e4; padding:12px 0; text-align:center; font-size:26px; font-weight:600; color:#445b6b; }
  .dg { margin-top:24px; }
  .dg svg { display:block; width:100%; height:auto; }
  .dg .nd { stroke:#c3d7e4; stroke-width:2; }
  .dg .pg { fill:none; stroke:#8fb3c7; stroke-width:2.6; stroke-linecap:round; stroke-linejoin:round; }
  .dg text { font-size:28px; font-weight:700; fill:#0b3447; }
  .dg text.lb { font-size:24px; font-weight:600; fill:#445b6b; text-anchor:middle; }
  .dg .aw { fill:none; stroke:#009edb; stroke-width:4; }
  .an { display:flex; gap:40px; align-items:center; margin-top:30px; border:2px solid #c3d7e4; border-radius:12px; background:#fff; padding:26px 34px; }
  .an > img { width:230px; flex:none; }
  .an .nm { font-size:38px; font-weight:800; color:#0b3447; margin-bottom:18px; }
  .an .rw { display:flex; flex-wrap:wrap; align-items:center; gap:10px; margin-top:14px; }
  .an .rw b { width:110px; font-size:26px; color:#445b6b; }
  .an .rw span { border:2px solid #c3d7e4; background:#e9f2f8; border-radius:22px; padding:6px 18px; font-size:26px; font-weight:600; color:#0b3447; }
  .an .rw span.off { background:#fff; color:#9fb3c0; border-style:dashed; text-decoration:line-through; }
  .pr { display:grid; grid-template-columns:1fr 60px 1fr; gap:16px 8px; align-items:stretch; margin-top:6px; }
  .pr .ph { font-size:24px; font-weight:700; color:#445b6b; }
  .pr .cd { border:2px solid #c3d7e4; border-radius:10px; background:#e9f2f8; display:flex; align-items:center; gap:22px; padding:10px 22px; font-size:30px; font-weight:600; color:#0b3447; line-height:1.15; }
  .pr .ar + .cd { background:#fff; color:#101820; }
  .pr .cd svg { flex:none; width:84px; height:84px; fill:none; stroke:#8fb3c7; stroke-width:2.2; stroke-linecap:round; stroke-linejoin:round; }
  .pr .cd img { flex:none; width:84px; height:84px; object-fit:cover; object-position:top; border-radius:6px; }
  .pr .ar { align-self:center; justify-self:center; border-left:20px solid #009edb; border-top:14px solid transparent; border-bottom:14px solid transparent; }
  .tl.w2 { margin:34px 180px 0; }
  .tl.w2 .bx { width:300px; }
  .tl.w2 .bx:not(:last-child)::after { right:-150px; border-left-width:24px; border-top-width:18px; border-bottom-width:18px; margin-top:-18px; }
  .tl.w2 .pc { height:170px; }
  .tl.w2 .pc svg { width:120px; height:120px; }
  .tl.w2 .hd { font-size:28px; padding:10px 0; }
  .dg text.mono { font-family:ui-monospace, Menlo, monospace; font-size:24px; font-weight:600; fill:#00678f; }
  .vb { display:grid; grid-template-columns:repeat(4,1fr); gap:18px; margin-top:30px; }
  .vb .v { border:2px solid #c3d7e4; border-radius:10px; background:#e9f2f8; padding:22px 10px; text-align:center; }
  .vb .v b { display:block; font-size:30px; color:#0b3447; letter-spacing:0.5px; }
  .vb .v span { display:block; margin-top:8px; font-size:24px; color:#445b6b; }
  .vb .v.on { background:#00678f; border-color:#00678f; }
  .vb .v.on b, .vb .v.on span { color:#fff; }
  .vb .v.off { background:#fff; border-style:dashed; }
  .vb .v.off b { color:#9fb3c0; text-decoration:line-through; }
  .tl.fb .pc { height:92px; }
  .tl.fb .pc svg { width:64px; height:64px; }
  .tl .sr { display:flex; gap:6px; justify-content:center; align-items:center; padding:8px 0; border-top:2px solid #c3d7e4; min-height:44px; }
  .tl .sr span { font-size:24px; font-weight:700; line-height:1.2; border-radius:8px; padding:1px 10px; border:2px solid #c3d7e4; background:#fff; color:#445b6b; }
  .tl .sr span.ok { background:#e3f6e8; border-color:#27ae60; color:#1e8449; }
  .tl .sr span.bad { background:#fdecea; border-color:#c0392b; color:#c0392b; text-decoration:line-through; }
  .tl.w6 .bx::after { display:none; }
  .tl.w6 .bx.old { opacity:0.45; }
  .tl.w6 .pc img { height:96px; }
  .tl.w6 .hd { font-size:26px; padding:10px 0; }
  .dg .hid { visibility:hidden; }
  .brk { display:grid; grid-template-columns:repeat(7,154px); justify-content:space-between; margin:14px -52px 0; }
  .brk .rm { grid-column:3 / 7; height:118px; }
  .brk .rm svg { width:100%; height:100%; fill:none; stroke:#8fb3c7; stroke-width:1.5; stroke-linecap:round; stroke-linejoin:round; }
  section.index ul { columns:2; column-gap:60px; margin-top:10px; }
  section.index li { break-inside:avoid; margin:0; padding:.45em 0; }
  .tl.w2.alt .bx::after { display:none; }
  .tl .bx .hd a { color:#00678f; text-decoration:underline; }
  .danger { display:flex; gap:34px; align-items:center; margin:6px -40px 0; }
  .danger img { width:690px; border-radius:10px; }
  .danger .q { flex:1; border-left:6px solid #c0392b; padding-left:24px; }
  .danger .q p { font-size:26px; line-height:1.35; color:#0b3447; font-weight:600; margin:0; }
  .danger .q p.by { font-size:24px; font-weight:400; margin-top:18px; }
  section.title .au { margin-top:56px; font-size:28px; line-height:1.5; color:#e6edf3; }
  section.title .au a { font-size:24px; }
  .adp { text-align:left; }
  .adp .k { font-size:24px; color:#b3adaf; margin-bottom:10px; }
  .adp .w { font-size:34px; font-weight:600; color:#e6edf3; line-height:1.3; }
  .adp .a { font-size:28px; font-weight:400; color:#e6edf3; line-height:1.4; }
  .adp .l { font-size:24px; line-height:1.6; margin-top:22px; }
  .adp .l a { color:#4cc3ee; }
  .qa { text-align:center; font-size:230px; font-weight:800; color:#0b3447; line-height:1; margin-top:110px; letter-spacing:10px; }
  .thx { display:flex; align-items:center; justify-content:space-between; margin:70px -10px 0; }
  .thx img { width:300px; border-radius:16px; }
  .thx .m { text-align:center; flex:1; }
  .thx .t { font-size:84px; font-weight:800; color:#0b3447; line-height:1.1; }
  .thx .n { font-size:32px; font-weight:600; color:#101820; margin-top:30px; }
  .thx .l { font-size:24px; line-height:1.6; margin-top:8px; }
  /* bub-start */
  .dg .bub { offset-rotate:0deg; fill:#fbfdff; stroke:#00678f; stroke-width:4.5; }
  .dg .bubA { offset-distance:0%; animation:bubA 62.4s linear infinite; }
  .dg .bubB { offset-distance:0%; opacity:0; animation:bubB 62.4s linear infinite; }
  @keyframes bubA { 0.000% { offset-distance:0.000% } 0.247% { offset-distance:0.381% } 1.237% { offset-distance:1.907% } 12.150% { offset-distance:18.723% } 14.625% { offset-distance:22.536% } 15.480% { offset-distance:23.854% } 18.044% { offset-distance:23.854% } 20.834% { offset-distance:28.153% } 23.399% { offset-distance:28.153% } 23.995% { offset-distance:29.072% } 26.448% { offset-distance:32.851% } 27.044% { offset-distance:33.770% } 29.609% { offset-distance:33.770% } 32.061% { offset-distance:37.549% } 34.626% { offset-distance:37.549% } 35.223% { offset-distance:38.468% } 37.675% { offset-distance:42.247% } 38.271% { offset-distance:43.166% } 40.836% { offset-distance:43.166% } 43.289% { offset-distance:46.945% } 45.854% { offset-distance:46.945% } 47.282% { offset-distance:49.147% } 47.908% { offset-distance:50.111% } 49.033% { offset-distance:51.844% } 51.598% { offset-distance:51.844% } 52.723% { offset-distance:53.578% } 53.348% { offset-distance:54.542% } 53.989% { offset-distance:54.542% } 54.181% { offset-distance:54.837% } 54.946% { offset-distance:56.016% } 62.539% { offset-distance:67.717% } 63.473% { offset-distance:69.156% } 66.038% { offset-distance:69.156% } 69.053% { offset-distance:73.802% } 71.618% { offset-distance:73.802% } 73.046% { offset-distance:76.004% } 73.672% { offset-distance:76.968% } 74.797% { offset-distance:78.701% } 77.362% { offset-distance:78.701% } 78.487% { offset-distance:80.435% } 79.112% { offset-distance:81.399% } 79.753% { offset-distance:81.399% } 81.047% { offset-distance:83.392% } 82.442% { offset-distance:85.542% } 85.007% { offset-distance:85.542% } 87.527% { offset-distance:89.425% } 89.130% { offset-distance:89.425% } 91.650% { offset-distance:93.308% } 93.045% { offset-distance:95.458% } 95.216% { offset-distance:98.804% } 95.992% { offset-distance:100.000% } 100.000% { offset-distance:100.000% } }
  @keyframes bubB { 0.000% { offset-distance:0.000%; opacity:0 } 47.282% { offset-distance:0.000%; opacity:0 } 47.314% { offset-distance:0.000%; opacity:1 } 49.033% { offset-distance:50.000%; opacity:1 } 51.598% { offset-distance:50.000%; opacity:1 } 53.348% { offset-distance:100.000%; opacity:1 } 53.829% { offset-distance:100.000%; opacity:0 } 53.989% { offset-distance:0.000%; opacity:0 } 73.046% { offset-distance:0.000%; opacity:0 } 73.078% { offset-distance:0.000%; opacity:1 } 74.797% { offset-distance:50.000%; opacity:1 } 77.362% { offset-distance:50.000%; opacity:1 } 79.112% { offset-distance:100.000%; opacity:1 } 79.593% { offset-distance:100.000%; opacity:0 } 79.753% { offset-distance:0.000%; opacity:0 } 100.000% { offset-distance:0.000%; opacity:0 } }
  /* bub-end */
  .strip { display:grid; grid-template-columns:1fr 1fr 1fr; gap:18px; margin:0 -44px; position:relative; top:90px; align-items:start; }
  .strip .pn { border:3px solid #0b3447; border-radius:6px; background:#fff; overflow:hidden; }
  .strip .pn.old { opacity:0.45; }
  .strip .pn img { display:block; width:100%; aspect-ratio:3/2; object-fit:cover; object-position:top; mix-blend-mode:normal; }
  .strip .cap { border-top:3px solid #0b3447; padding:10px 12px; font-size:24px; font-weight:700; color:#0b3447; text-align:center; line-height:1.2; min-height:58px; display:flex; align-items:center; justify-content:center; }
  .tl { display:flex; justify-content:space-between; margin:34px -52px 0; }
  .tl .bx { position:relative; width:154px; border:2px solid #c3d7e4; border-radius:10px; background:#fff; overflow:visible; }
  .tl .bx:not(:last-child)::after { content:''; position:absolute; right:-16px; top:50%; margin-top:-10px; border-left:12px solid #009edb; border-top:10px solid transparent; border-bottom:10px solid transparent; }
  .tl .bx.h { visibility:hidden; }
  .tl .bx.last::after { display:none; }
  .tl .hd { white-space:nowrap; letter-spacing:-0.3px; background:#e9f2f8; border-bottom:2px solid #c3d7e4; border-radius:8px 8px 0 0; padding:8px 0; text-align:center; font-size:22px; font-weight:700; color:#0b3447; line-height:1.1; }
  .tl .hd b { display:block; color:#009edb; font-size:24px; }
  .tl .pc { height:120px; display:flex; align-items:center; justify-content:center; }
  .tl .pc svg { width:84px; height:84px; fill:none; stroke:#8fb3c7; stroke-width:2.5; stroke-linecap:round; stroke-linejoin:round; }
  .tl .who { display:flex; gap:6px; justify-content:center; padding:8px 0; border-top:2px solid #c3d7e4; }
  .tl .who i { width:62px; height:62px; border:2px dashed #c3d7e4; border-radius:6px; display:block; overflow:hidden; }
  .tl .who i.y { border:2px solid #c3d7e4; }
  .tl .who i img { width:100%; height:100%; object-fit:cover; object-position:top; }
---

<!-- header: '<div class="pb"><a href="#nav-s1"></a><a href="#nav-s2"></a><a href="#nav-s3"></a><a href="#nav-s4"></a><a href="#nav-s5"></a><a href="#nav-s6"></a><a href="#nav-s7"></a><a href="#nav-s8"></a><a href="#nav-s9"></a><a href="#nav-s10"></a><a href="#nav-s11"></a><a href="#nav-s12"></a></div><div class="hb">Agentic Engineering</div>' -->

<!-- _class: title -->

# Agentic Engineering

## For developers early in agentic development

<p class="au">Vlad Korolev<br><a href="https://www.linkedin.com/in/vladkorolev/" target="_blank" rel="noopener">linkedin.com/in/vladkorolev</a><br><a href="https://github.com/vladistan" target="_blank" rel="noopener">github.com/vladistan</a></p>

<!--
[src: user]
This deck teaches agentic engineering. The audience is developers who are early in agentic development. Say who you are and how the session runs. Tell the room that the index slide lets you jump to any section and return.
-->

<script>if(/(vladistan\.com|github\.io)$/.test(location.hostname)){var g=document.createElement('script');g.async=true;g.src='https://www.googletagmanager.com/gtag/js?id=G-4KG00QCXJD';document.head.appendChild(g);window.dataLayer=window.dataLayer||[];window.gtag=function(){dataLayer.push(arguments)};gtag('js',new Date());gtag('config','G-4KG00QCXJD')}</script>

---

# Session Setup

- This session uses Claude from Anthropic
- Other coding agents and model providers exist
- The ideas apply to any of them

<!--
[src: user]
Name the tool for this session: Claude from Anthropic. Say that other agents and model providers exist. The ideas in the deck apply to any coding agent, so the audience can use what they learn with their own tools.
-->

---

<a id="nav-index"></a>

<!-- _class: index -->

# Index

- [Stages of Agentic Developer](#nav-s1)
- [2. Big picture](#nav-s2)
- [3. Problems](#nav-s3)
- [4. Inside a coding agent](#nav-s4)
- [5. Harness](#nav-s5)
- [6. SPARC](#nav-s6)
- [7. Feedback loops](#nav-s7)
- [8. Agentic factory](#nav-s8)
- [9. Tower](#nav-s9)
- [10. More widgets](#nav-s10)
- [11. Work environment](#nav-s11)
- [12. Popular skills and agents](#nav-s12)

<!--
[src: user]
Pick the sections this session needs. Each section reads on its own. Press back after a jump to return here. If back fails, use the small index glyph in the footer.
-->

---

<!-- header: '<div class="pb"><a href="#nav-s1" class="on"></a><a href="#nav-s2"></a><a href="#nav-s3"></a><a href="#nav-s4"></a><a href="#nav-s5"></a><a href="#nav-s6"></a><a href="#nav-s7"></a><a href="#nav-s8"></a><a href="#nav-s9"></a><a href="#nav-s10"></a><a href="#nav-s11"></a><a href="#nav-s12"></a></div><div class="hb">Stages of Agentic Developer</div>' -->

<a id="nav-s1"></a>

<!-- _class: lead -->

# Stages of Agentic Developer

<!--
[arc 1 · abstract] [src: .claude/plans/AGENTIC-ENGINEERING-INTRO-01/content/stage-text.md]
Developers move from chat questions to building their own orchestrators. The next eight slides show that path, one stage per slide.
-->

---

<!-- _class: lead -->

<div class="adp"><div class="k">The material in this section is adapted from</div><div class="w">Welcome to Gas Town</div><div class="a">Steve Yegge</div><div class="l"><a href="https://steve-yegge.medium.com/welcome-to-gas-town-4f25ee16dd04" target="_blank" rel="noopener">steve-yegge.medium.com/welcome-to-gas-town</a></div></div>

<!--
[src: general]
The eight stages in this section come from this article. The pictures are redrawn for this deck.
-->

---

# Zero or near-zero AI

<div class="stage">

![Stage 1](assets/stages/stage-1.svg)

<div class="txt">

<div class="num">1</div>


Code completions

Chatbot questions

<p class="credit"><a href="https://steve-yegge.medium.com/welcome-to-gas-town-4f25ee16dd04" target="_blank" rel="noopener">Adapted from Steve Yegge</a></p>

</div>

</div>

<!--
[arc 1 · orientation] [src: agentic-engineering-intro-01/assets/stages/stage-1.svg, .claude/plans/AGENTIC-ENGINEERING-INTRO-01/content/stage-text.md]
Ask the room where each person stands today. Stage 1 is the starting point: completions and chat questions.
-->

---

# Coding agent in the IDE, permissions on

<div class="stage r">

![Stage 2](assets/stages/stage-2.svg)

<div class="txt">

<div class="num">2</div>


Narrow agent in a sidebar

Asks permission to run tools

<p class="credit"><a href="https://steve-yegge.medium.com/welcome-to-gas-town-4f25ee16dd04" target="_blank" rel="noopener">Adapted from Steve Yegge</a></p>

</div>

</div>

<!--
[arc 1 · complication] [src: agentic-engineering-intro-01/assets/stages/stage-2.svg, .claude/plans/AGENTIC-ENGINEERING-INTRO-01/content/stage-text.md]
The agent now acts, but you approve each tool call.
-->

---

# Agent in the IDE, YOLO mode

<div class="stage">

![Stage 3](assets/stages/stage-3.svg)

<div class="txt">

<div class="num">3</div>


Trust goes up

Permissions off

Wider agent

<p class="credit"><a href="https://steve-yegge.medium.com/welcome-to-gas-town-4f25ee16dd04" target="_blank" rel="noopener">Adapted from Steve Yegge</a></p>

</div>

</div>

<!--
[arc 1 · complication] [src: agentic-engineering-intro-01/assets/stages/stage-3.svg, .claude/plans/AGENTIC-ENGINEERING-INTRO-01/content/stage-text.md]
Trust grows. Permissions go off and the agent widens.
-->

---

# In the IDE, wide agent

<div class="stage r">

![Stage 4](assets/stages/stage-4.svg)

<div class="txt">

<div class="num">4</div>


Agent fills the screen

Code is just diffs

<p class="credit"><a href="https://steve-yegge.medium.com/welcome-to-gas-town-4f25ee16dd04" target="_blank" rel="noopener">Adapted from Steve Yegge</a></p>

</div>

</div>

<!--
[arc 1 · complication] [src: agentic-engineering-intro-01/assets/stages/stage-4.svg, .claude/plans/AGENTIC-ENGINEERING-INTRO-01/content/stage-text.md]
The agent fills the screen. Code becomes diffs to read.
-->

---

# CLI, single agent, YOLO

<div class="stage">

![Stage 5](assets/stages/stage-5.svg)

<div class="txt">

<div class="num">5</div>


Diffs scroll by

Maybe you look at them

<p class="credit"><a href="https://steve-yegge.medium.com/welcome-to-gas-town-4f25ee16dd04" target="_blank" rel="noopener">Adapted from Steve Yegge</a></p>

</div>

</div>

<!--
[arc 1 · complication] [src: agentic-engineering-intro-01/assets/stages/stage-5.svg, .claude/plans/AGENTIC-ENGINEERING-INTRO-01/content/stage-text.md]
The move to the command line. One agent, diffs scroll by.
-->

---

# CLI, multi-agent, YOLO

<div class="stage r">

![Stage 6](assets/stages/stage-6.svg)

<div class="txt">

<div class="num">6</div>


3 to 5 parallel agents

Very fast

<p class="credit"><a href="https://steve-yegge.medium.com/welcome-to-gas-town-4f25ee16dd04" target="_blank" rel="noopener">Adapted from Steve Yegge</a></p>

</div>

</div>

<!--
[arc 1 · evaluation] [src: agentic-engineering-intro-01/assets/stages/stage-6.svg, .claude/plans/AGENTIC-ENGINEERING-INTRO-01/content/stage-text.md]
Speed rises with 3 to 5 parallel agents.
-->

---

# 10+ agents, hand-managed

<div class="stage">

![Stage 7](assets/stages/stage-7.svg)

<div class="txt">

<div class="num">7</div>


10+ agents

Hand-management hits its limit

<p class="credit"><a href="https://steve-yegge.medium.com/welcome-to-gas-town-4f25ee16dd04" target="_blank" rel="noopener">Adapted from Steve Yegge</a></p>

</div>

</div>

<!--
[arc 1 · evaluation] [src: agentic-engineering-intro-01/assets/stages/stage-7.svg, .claude/plans/AGENTIC-ENGINEERING-INTRO-01/content/stage-text.md]
Hand-management reaches its limit here.
-->

---

# Building your own orchestrator

<div class="stage r">

![Stage 8](assets/stages/stage-8.svg)

<div class="txt">

<div class="num">8</div>


On the frontier

Automate your workflow

<p class="credit"><a href="https://steve-yegge.medium.com/welcome-to-gas-town-4f25ee16dd04" target="_blank" rel="noopener">Adapted from Steve Yegge</a></p>

</div>

</div>

<!--
[arc 1 · resolution] [src: agentic-engineering-intro-01/assets/stages/stage-8.svg, .claude/plans/AGENTIC-ENGINEERING-INTRO-01/content/stage-text.md]
The answer at the limit is to build your own orchestrator. The rest of the deck gives the parts you need.
-->

---

# Danger

<div class="danger"><img src="assets/stages/danger.png" alt="robots ganging up on a developer"><div class="q"><p>"Gas Town is an industrialized coding factory manned by superintelligent robot chimps, and when they feel like it, they can wreck your shit in an instant. ... They'll rip your face off if you aren't already an experienced chimp-wrangler."</p><p class="by"><a href="https://steve-yegge.medium.com/welcome-to-gas-town-4f25ee16dd04" target="_blank" rel="noopener">Steve Yegge, Welcome to Gas Town</a></p></div></div>

<!--
[arc 1 · coda] [src: general]
Yegge's own warning about the top stages.
-->

---

<!-- header: '<div class="pb"><a href="#nav-s1"></a><a href="#nav-s2" class="on"></a><a href="#nav-s3"></a><a href="#nav-s4"></a><a href="#nav-s5"></a><a href="#nav-s6"></a><a href="#nav-s7"></a><a href="#nav-s8"></a><a href="#nav-s9"></a><a href="#nav-s10"></a><a href="#nav-s11"></a><a href="#nav-s12"></a></div><div class="hb">2. Big Picture</div>' -->

<a id="nav-s2"></a>

<!-- _class: lead -->

# 2. Big Picture

<!--
[arc 2 · abstract] [src: .claude/skills/daily-workflow/SKILL.md]
This section follows one app from idea to commit. Each step has an owner: the human, the agent, or both.
-->

---
# Idea to Shipped Product

<div class="tl"><div class="bx last"><div class="hd"><b>1</b>Idea</div><div class="pc"><svg viewBox="0 0 64 64"><path d="M32 8a16 16 0 0 0-9 29c2 2 3 4 3 7h12c0-3 1-5 3-7A16 16 0 0 0 32 8z"/><path d="M26 50h12M28 56h8"/></svg></div><div class="who"><i class="y"><img src="assets/characters/zelda.png" alt="zelda"></i><i></i></div></div><div class="bx h"><div class="hd"><b>2</b>Requirements</div><div class="pc"><svg viewBox="0 0 64 64"><path d="M16 6h22l10 10v42H16z"/><path d="M38 6v10h10M23 28h18M23 36h18M23 44h18M23 20h8"/></svg></div><div class="who"><i class="y"><img src="assets/characters/zelda.png" alt="zelda"></i><i class="y"><img src="assets/characters/robot.png" alt="robot"></i></div></div><div class="bx h"><div class="hd"><b>3</b>Design</div><div class="pc"><svg viewBox="0 0 64 64"><rect x="6" y="10" width="20" height="14" rx="2"/><rect x="38" y="10" width="20" height="14" rx="2"/><rect x="22" y="42" width="20" height="14" rx="2"/><path d="M26 17h12M34 14l4 3-4 3M48 24v8H40M32 32v10M29 38l3 4 3-4M16 24v8h10"/></svg></div><div class="who"><i class="y"><img src="assets/characters/zelda.png" alt="zelda"></i><i class="y"><img src="assets/characters/robot.png" alt="robot"></i></div></div><div class="bx h"><div class="hd"><b>4</b>Plan</div><div class="pc"><svg viewBox="0 0 64 64"><rect x="14" y="10" width="36" height="48" rx="3"/><path d="M24 10V6h16v4M20 26h6v6h-6zM30 29h14M20 40h6v6h-6zM30 43h14"/><path d="M21 29l2 2 3-4"/></svg></div><div class="who"><i></i><i class="y"><img src="assets/characters/robot.png" alt="robot"></i></div></div><div class="bx h"><div class="hd"><b>5</b>Build</div><div class="pc"><svg viewBox="0 0 64 64"><path d="M18 58V16M30 58V16M18 58h12M18 26l12-10M18 40l12-10M18 50l12-10M12 16h46M14 16l-4 8h8M50 16v18M46 34h8v6h-8z"/></svg></div><div class="who"><i></i><i class="y"><img src="assets/characters/robot.png" alt="robot"></i></div></div><div class="bx h"><div class="hd"><b>6</b>Verify</div><div class="pc"><svg viewBox="0 0 64 64"><circle cx="32" cy="32" r="24"/><path d="M20 33l9 9 16-18"/></svg></div><div class="who"><i class="y"><img src="assets/characters/zelda.png" alt="zelda"></i><i class="y"><img src="assets/characters/robot.png" alt="robot"></i></div></div><div class="bx h"><div class="hd"><b>7</b>Ship</div><div class="pc"><svg viewBox="0 0 64 64"><path d="M6 40h52l-8 14H14zM32 40V30"/><path d="M12 40V30h12v10M24 30V20h12v10M36 30h14v10M24 20h0"/><path d="M4 58c6 3 10 3 14 0s10-3 14 0 10 3 14 0 10-3 14 0"/></svg></div><div class="who"><i></i><i class="y"><img src="assets/characters/robot.png" alt="robot"></i></div></div></div>

<!--
[arc 2 · orientation] [src: .claude/skills/daily-workflow/SKILL.md, .claude/patterns/workflow/WORKFLOW-TYPE-NEWT-001.md, .claude/patterns/workflow/WORKFLOW-TYPE-CONT-001.md]
The human starts with an idea. The agent has no part yet.
-->

---

# Idea to Shipped Product

<div class="tl"><div class="bx"><div class="hd"><b>1</b>Idea</div><div class="pc"><svg viewBox="0 0 64 64"><path d="M32 8a16 16 0 0 0-9 29c2 2 3 4 3 7h12c0-3 1-5 3-7A16 16 0 0 0 32 8z"/><path d="M26 50h12M28 56h8"/></svg></div><div class="who"><i class="y"><img src="assets/characters/zelda.png" alt="zelda"></i><i></i></div></div><div class="bx last"><div class="hd"><b>2</b>Requirements</div><div class="pc"><svg viewBox="0 0 64 64"><path d="M16 6h22l10 10v42H16z"/><path d="M38 6v10h10M23 28h18M23 36h18M23 44h18M23 20h8"/></svg></div><div class="who"><i class="y"><img src="assets/characters/zelda.png" alt="zelda"></i><i class="y"><img src="assets/characters/robot.png" alt="robot"></i></div></div><div class="bx h"><div class="hd"><b>3</b>Design</div><div class="pc"><svg viewBox="0 0 64 64"><rect x="6" y="10" width="20" height="14" rx="2"/><rect x="38" y="10" width="20" height="14" rx="2"/><rect x="22" y="42" width="20" height="14" rx="2"/><path d="M26 17h12M34 14l4 3-4 3M48 24v8H40M32 32v10M29 38l3 4 3-4M16 24v8h10"/></svg></div><div class="who"><i class="y"><img src="assets/characters/zelda.png" alt="zelda"></i><i class="y"><img src="assets/characters/robot.png" alt="robot"></i></div></div><div class="bx h"><div class="hd"><b>4</b>Plan</div><div class="pc"><svg viewBox="0 0 64 64"><rect x="14" y="10" width="36" height="48" rx="3"/><path d="M24 10V6h16v4M20 26h6v6h-6zM30 29h14M20 40h6v6h-6zM30 43h14"/><path d="M21 29l2 2 3-4"/></svg></div><div class="who"><i></i><i class="y"><img src="assets/characters/robot.png" alt="robot"></i></div></div><div class="bx h"><div class="hd"><b>5</b>Build</div><div class="pc"><svg viewBox="0 0 64 64"><path d="M18 58V16M30 58V16M18 58h12M18 26l12-10M18 40l12-10M18 50l12-10M12 16h46M14 16l-4 8h8M50 16v18M46 34h8v6h-8z"/></svg></div><div class="who"><i></i><i class="y"><img src="assets/characters/robot.png" alt="robot"></i></div></div><div class="bx h"><div class="hd"><b>6</b>Verify</div><div class="pc"><svg viewBox="0 0 64 64"><circle cx="32" cy="32" r="24"/><path d="M20 33l9 9 16-18"/></svg></div><div class="who"><i class="y"><img src="assets/characters/zelda.png" alt="zelda"></i><i class="y"><img src="assets/characters/robot.png" alt="robot"></i></div></div><div class="bx h"><div class="hd"><b>7</b>Ship</div><div class="pc"><svg viewBox="0 0 64 64"><path d="M6 40h52l-8 14H14zM32 40V30"/><path d="M12 40V30h12v10M24 30V20h12v10M36 30h14v10M24 20h0"/><path d="M4 58c6 3 10 3 14 0s10-3 14 0 10 3 14 0 10-3 14 0"/></svg></div><div class="who"><i></i><i class="y"><img src="assets/characters/robot.png" alt="robot"></i></div></div></div>

<!--
[arc 2 · orientation] [src: .claude/skills/daily-workflow/SKILL.md, .claude/patterns/workflow/WORKFLOW-TYPE-NEWT-001.md, .claude/patterns/workflow/WORKFLOW-TYPE-CONT-001.md]
The human and the agent work out requirements together.
-->

---

# Idea to Shipped Product

<div class="tl"><div class="bx"><div class="hd"><b>1</b>Idea</div><div class="pc"><svg viewBox="0 0 64 64"><path d="M32 8a16 16 0 0 0-9 29c2 2 3 4 3 7h12c0-3 1-5 3-7A16 16 0 0 0 32 8z"/><path d="M26 50h12M28 56h8"/></svg></div><div class="who"><i class="y"><img src="assets/characters/zelda.png" alt="zelda"></i><i></i></div></div><div class="bx"><div class="hd"><b>2</b>Requirements</div><div class="pc"><svg viewBox="0 0 64 64"><path d="M16 6h22l10 10v42H16z"/><path d="M38 6v10h10M23 28h18M23 36h18M23 44h18M23 20h8"/></svg></div><div class="who"><i class="y"><img src="assets/characters/zelda.png" alt="zelda"></i><i class="y"><img src="assets/characters/robot.png" alt="robot"></i></div></div><div class="bx last"><div class="hd"><b>3</b>Design</div><div class="pc"><svg viewBox="0 0 64 64"><rect x="6" y="10" width="20" height="14" rx="2"/><rect x="38" y="10" width="20" height="14" rx="2"/><rect x="22" y="42" width="20" height="14" rx="2"/><path d="M26 17h12M34 14l4 3-4 3M48 24v8H40M32 32v10M29 38l3 4 3-4M16 24v8h10"/></svg></div><div class="who"><i class="y"><img src="assets/characters/zelda.png" alt="zelda"></i><i class="y"><img src="assets/characters/robot.png" alt="robot"></i></div></div><div class="bx h"><div class="hd"><b>4</b>Plan</div><div class="pc"><svg viewBox="0 0 64 64"><rect x="14" y="10" width="36" height="48" rx="3"/><path d="M24 10V6h16v4M20 26h6v6h-6zM30 29h14M20 40h6v6h-6zM30 43h14"/><path d="M21 29l2 2 3-4"/></svg></div><div class="who"><i></i><i class="y"><img src="assets/characters/robot.png" alt="robot"></i></div></div><div class="bx h"><div class="hd"><b>5</b>Build</div><div class="pc"><svg viewBox="0 0 64 64"><path d="M18 58V16M30 58V16M18 58h12M18 26l12-10M18 40l12-10M18 50l12-10M12 16h46M14 16l-4 8h8M50 16v18M46 34h8v6h-8z"/></svg></div><div class="who"><i></i><i class="y"><img src="assets/characters/robot.png" alt="robot"></i></div></div><div class="bx h"><div class="hd"><b>6</b>Verify</div><div class="pc"><svg viewBox="0 0 64 64"><circle cx="32" cy="32" r="24"/><path d="M20 33l9 9 16-18"/></svg></div><div class="who"><i class="y"><img src="assets/characters/zelda.png" alt="zelda"></i><i class="y"><img src="assets/characters/robot.png" alt="robot"></i></div></div><div class="bx h"><div class="hd"><b>7</b>Ship</div><div class="pc"><svg viewBox="0 0 64 64"><path d="M6 40h52l-8 14H14zM32 40V30"/><path d="M12 40V30h12v10M24 30V20h12v10M36 30h14v10M24 20h0"/><path d="M4 58c6 3 10 3 14 0s10-3 14 0 10 3 14 0 10-3 14 0"/></svg></div><div class="who"><i></i><i class="y"><img src="assets/characters/robot.png" alt="robot"></i></div></div></div>

<!--
[arc 2 · orientation] [src: .claude/skills/daily-workflow/SKILL.md, .claude/patterns/workflow/WORKFLOW-TYPE-NEWT-001.md, .claude/patterns/workflow/WORKFLOW-TYPE-CONT-001.md]
The human and the agent design it together. The human approves each phase.
-->

---

# Idea to Shipped Product

<div class="tl"><div class="bx"><div class="hd"><b>1</b>Idea</div><div class="pc"><svg viewBox="0 0 64 64"><path d="M32 8a16 16 0 0 0-9 29c2 2 3 4 3 7h12c0-3 1-5 3-7A16 16 0 0 0 32 8z"/><path d="M26 50h12M28 56h8"/></svg></div><div class="who"><i class="y"><img src="assets/characters/zelda.png" alt="zelda"></i><i></i></div></div><div class="bx"><div class="hd"><b>2</b>Requirements</div><div class="pc"><svg viewBox="0 0 64 64"><path d="M16 6h22l10 10v42H16z"/><path d="M38 6v10h10M23 28h18M23 36h18M23 44h18M23 20h8"/></svg></div><div class="who"><i class="y"><img src="assets/characters/zelda.png" alt="zelda"></i><i class="y"><img src="assets/characters/robot.png" alt="robot"></i></div></div><div class="bx"><div class="hd"><b>3</b>Design</div><div class="pc"><svg viewBox="0 0 64 64"><rect x="6" y="10" width="20" height="14" rx="2"/><rect x="38" y="10" width="20" height="14" rx="2"/><rect x="22" y="42" width="20" height="14" rx="2"/><path d="M26 17h12M34 14l4 3-4 3M48 24v8H40M32 32v10M29 38l3 4 3-4M16 24v8h10"/></svg></div><div class="who"><i class="y"><img src="assets/characters/zelda.png" alt="zelda"></i><i class="y"><img src="assets/characters/robot.png" alt="robot"></i></div></div><div class="bx last"><div class="hd"><b>4</b>Plan</div><div class="pc"><svg viewBox="0 0 64 64"><rect x="14" y="10" width="36" height="48" rx="3"/><path d="M24 10V6h16v4M20 26h6v6h-6zM30 29h14M20 40h6v6h-6zM30 43h14"/><path d="M21 29l2 2 3-4"/></svg></div><div class="who"><i></i><i class="y"><img src="assets/characters/robot.png" alt="robot"></i></div></div><div class="bx h"><div class="hd"><b>5</b>Build</div><div class="pc"><svg viewBox="0 0 64 64"><path d="M18 58V16M30 58V16M18 58h12M18 26l12-10M18 40l12-10M18 50l12-10M12 16h46M14 16l-4 8h8M50 16v18M46 34h8v6h-8z"/></svg></div><div class="who"><i></i><i class="y"><img src="assets/characters/robot.png" alt="robot"></i></div></div><div class="bx h"><div class="hd"><b>6</b>Verify</div><div class="pc"><svg viewBox="0 0 64 64"><circle cx="32" cy="32" r="24"/><path d="M20 33l9 9 16-18"/></svg></div><div class="who"><i class="y"><img src="assets/characters/zelda.png" alt="zelda"></i><i class="y"><img src="assets/characters/robot.png" alt="robot"></i></div></div><div class="bx h"><div class="hd"><b>7</b>Ship</div><div class="pc"><svg viewBox="0 0 64 64"><path d="M6 40h52l-8 14H14zM32 40V30"/><path d="M12 40V30h12v10M24 30V20h12v10M36 30h14v10M24 20h0"/><path d="M4 58c6 3 10 3 14 0s10-3 14 0 10 3 14 0 10-3 14 0"/></svg></div><div class="who"><i></i><i class="y"><img src="assets/characters/robot.png" alt="robot"></i></div></div></div>

<!--
[arc 2 · orientation] [src: .claude/skills/daily-workflow/SKILL.md, .claude/patterns/workflow/WORKFLOW-TYPE-NEWT-001.md, .claude/patterns/workflow/WORKFLOW-TYPE-CONT-001.md]
The agent writes the plan.
-->

---

# Idea to Shipped Product

<div class="tl"><div class="bx"><div class="hd"><b>1</b>Idea</div><div class="pc"><svg viewBox="0 0 64 64"><path d="M32 8a16 16 0 0 0-9 29c2 2 3 4 3 7h12c0-3 1-5 3-7A16 16 0 0 0 32 8z"/><path d="M26 50h12M28 56h8"/></svg></div><div class="who"><i class="y"><img src="assets/characters/zelda.png" alt="zelda"></i><i></i></div></div><div class="bx"><div class="hd"><b>2</b>Requirements</div><div class="pc"><svg viewBox="0 0 64 64"><path d="M16 6h22l10 10v42H16z"/><path d="M38 6v10h10M23 28h18M23 36h18M23 44h18M23 20h8"/></svg></div><div class="who"><i class="y"><img src="assets/characters/zelda.png" alt="zelda"></i><i class="y"><img src="assets/characters/robot.png" alt="robot"></i></div></div><div class="bx"><div class="hd"><b>3</b>Design</div><div class="pc"><svg viewBox="0 0 64 64"><rect x="6" y="10" width="20" height="14" rx="2"/><rect x="38" y="10" width="20" height="14" rx="2"/><rect x="22" y="42" width="20" height="14" rx="2"/><path d="M26 17h12M34 14l4 3-4 3M48 24v8H40M32 32v10M29 38l3 4 3-4M16 24v8h10"/></svg></div><div class="who"><i class="y"><img src="assets/characters/zelda.png" alt="zelda"></i><i class="y"><img src="assets/characters/robot.png" alt="robot"></i></div></div><div class="bx"><div class="hd"><b>4</b>Plan</div><div class="pc"><svg viewBox="0 0 64 64"><rect x="14" y="10" width="36" height="48" rx="3"/><path d="M24 10V6h16v4M20 26h6v6h-6zM30 29h14M20 40h6v6h-6zM30 43h14"/><path d="M21 29l2 2 3-4"/></svg></div><div class="who"><i></i><i class="y"><img src="assets/characters/robot.png" alt="robot"></i></div></div><div class="bx last"><div class="hd"><b>5</b>Build</div><div class="pc"><svg viewBox="0 0 64 64"><path d="M18 58V16M30 58V16M18 58h12M18 26l12-10M18 40l12-10M18 50l12-10M12 16h46M14 16l-4 8h8M50 16v18M46 34h8v6h-8z"/></svg></div><div class="who"><i></i><i class="y"><img src="assets/characters/robot.png" alt="robot"></i></div></div><div class="bx h"><div class="hd"><b>6</b>Verify</div><div class="pc"><svg viewBox="0 0 64 64"><circle cx="32" cy="32" r="24"/><path d="M20 33l9 9 16-18"/></svg></div><div class="who"><i class="y"><img src="assets/characters/zelda.png" alt="zelda"></i><i class="y"><img src="assets/characters/robot.png" alt="robot"></i></div></div><div class="bx h"><div class="hd"><b>7</b>Ship</div><div class="pc"><svg viewBox="0 0 64 64"><path d="M6 40h52l-8 14H14zM32 40V30"/><path d="M12 40V30h12v10M24 30V20h12v10M36 30h14v10M24 20h0"/><path d="M4 58c6 3 10 3 14 0s10-3 14 0 10 3 14 0 10-3 14 0"/></svg></div><div class="who"><i></i><i class="y"><img src="assets/characters/robot.png" alt="robot"></i></div></div></div>

<!--
[arc 2 · orientation] [src: .claude/skills/daily-workflow/SKILL.md, .claude/patterns/workflow/WORKFLOW-TYPE-NEWT-001.md, .claude/patterns/workflow/WORKFLOW-TYPE-CONT-001.md]
The agent builds it.
-->

---

# Idea to Shipped Product

<div class="tl"><div class="bx"><div class="hd"><b>1</b>Idea</div><div class="pc"><svg viewBox="0 0 64 64"><path d="M32 8a16 16 0 0 0-9 29c2 2 3 4 3 7h12c0-3 1-5 3-7A16 16 0 0 0 32 8z"/><path d="M26 50h12M28 56h8"/></svg></div><div class="who"><i class="y"><img src="assets/characters/zelda.png" alt="zelda"></i><i></i></div></div><div class="bx"><div class="hd"><b>2</b>Requirements</div><div class="pc"><svg viewBox="0 0 64 64"><path d="M16 6h22l10 10v42H16z"/><path d="M38 6v10h10M23 28h18M23 36h18M23 44h18M23 20h8"/></svg></div><div class="who"><i class="y"><img src="assets/characters/zelda.png" alt="zelda"></i><i class="y"><img src="assets/characters/robot.png" alt="robot"></i></div></div><div class="bx"><div class="hd"><b>3</b>Design</div><div class="pc"><svg viewBox="0 0 64 64"><rect x="6" y="10" width="20" height="14" rx="2"/><rect x="38" y="10" width="20" height="14" rx="2"/><rect x="22" y="42" width="20" height="14" rx="2"/><path d="M26 17h12M34 14l4 3-4 3M48 24v8H40M32 32v10M29 38l3 4 3-4M16 24v8h10"/></svg></div><div class="who"><i class="y"><img src="assets/characters/zelda.png" alt="zelda"></i><i class="y"><img src="assets/characters/robot.png" alt="robot"></i></div></div><div class="bx"><div class="hd"><b>4</b>Plan</div><div class="pc"><svg viewBox="0 0 64 64"><rect x="14" y="10" width="36" height="48" rx="3"/><path d="M24 10V6h16v4M20 26h6v6h-6zM30 29h14M20 40h6v6h-6zM30 43h14"/><path d="M21 29l2 2 3-4"/></svg></div><div class="who"><i></i><i class="y"><img src="assets/characters/robot.png" alt="robot"></i></div></div><div class="bx"><div class="hd"><b>5</b>Build</div><div class="pc"><svg viewBox="0 0 64 64"><path d="M18 58V16M30 58V16M18 58h12M18 26l12-10M18 40l12-10M18 50l12-10M12 16h46M14 16l-4 8h8M50 16v18M46 34h8v6h-8z"/></svg></div><div class="who"><i></i><i class="y"><img src="assets/characters/robot.png" alt="robot"></i></div></div><div class="bx last"><div class="hd"><b>6</b>Verify</div><div class="pc"><svg viewBox="0 0 64 64"><circle cx="32" cy="32" r="24"/><path d="M20 33l9 9 16-18"/></svg></div><div class="who"><i class="y"><img src="assets/characters/zelda.png" alt="zelda"></i><i class="y"><img src="assets/characters/robot.png" alt="robot"></i></div></div><div class="bx h"><div class="hd"><b>7</b>Ship</div><div class="pc"><svg viewBox="0 0 64 64"><path d="M6 40h52l-8 14H14zM32 40V30"/><path d="M12 40V30h12v10M24 30V20h12v10M36 30h14v10M24 20h0"/><path d="M4 58c6 3 10 3 14 0s10-3 14 0 10 3 14 0 10-3 14 0"/></svg></div><div class="who"><i></i><i class="y"><img src="assets/characters/robot.png" alt="robot"></i></div></div></div>

<!--
[arc 2 · orientation] [src: .claude/skills/daily-workflow/SKILL.md, .claude/patterns/workflow/WORKFLOW-TYPE-NEWT-001.md, .claude/patterns/workflow/WORKFLOW-TYPE-CONT-001.md]
The agent verifies the work, and the human reviews it with the agent.
-->

---

# Idea to Shipped Product

<div class="tl"><div class="bx"><div class="hd"><b>1</b>Idea</div><div class="pc"><svg viewBox="0 0 64 64"><path d="M32 8a16 16 0 0 0-9 29c2 2 3 4 3 7h12c0-3 1-5 3-7A16 16 0 0 0 32 8z"/><path d="M26 50h12M28 56h8"/></svg></div><div class="who"><i class="y"><img src="assets/characters/zelda.png" alt="zelda"></i><i></i></div></div><div class="bx"><div class="hd"><b>2</b>Requirements</div><div class="pc"><svg viewBox="0 0 64 64"><path d="M16 6h22l10 10v42H16z"/><path d="M38 6v10h10M23 28h18M23 36h18M23 44h18M23 20h8"/></svg></div><div class="who"><i class="y"><img src="assets/characters/zelda.png" alt="zelda"></i><i class="y"><img src="assets/characters/robot.png" alt="robot"></i></div></div><div class="bx"><div class="hd"><b>3</b>Design</div><div class="pc"><svg viewBox="0 0 64 64"><rect x="6" y="10" width="20" height="14" rx="2"/><rect x="38" y="10" width="20" height="14" rx="2"/><rect x="22" y="42" width="20" height="14" rx="2"/><path d="M26 17h12M34 14l4 3-4 3M48 24v8H40M32 32v10M29 38l3 4 3-4M16 24v8h10"/></svg></div><div class="who"><i class="y"><img src="assets/characters/zelda.png" alt="zelda"></i><i class="y"><img src="assets/characters/robot.png" alt="robot"></i></div></div><div class="bx"><div class="hd"><b>4</b>Plan</div><div class="pc"><svg viewBox="0 0 64 64"><rect x="14" y="10" width="36" height="48" rx="3"/><path d="M24 10V6h16v4M20 26h6v6h-6zM30 29h14M20 40h6v6h-6zM30 43h14"/><path d="M21 29l2 2 3-4"/></svg></div><div class="who"><i></i><i class="y"><img src="assets/characters/robot.png" alt="robot"></i></div></div><div class="bx"><div class="hd"><b>5</b>Build</div><div class="pc"><svg viewBox="0 0 64 64"><path d="M18 58V16M30 58V16M18 58h12M18 26l12-10M18 40l12-10M18 50l12-10M12 16h46M14 16l-4 8h8M50 16v18M46 34h8v6h-8z"/></svg></div><div class="who"><i></i><i class="y"><img src="assets/characters/robot.png" alt="robot"></i></div></div><div class="bx"><div class="hd"><b>6</b>Verify</div><div class="pc"><svg viewBox="0 0 64 64"><circle cx="32" cy="32" r="24"/><path d="M20 33l9 9 16-18"/></svg></div><div class="who"><i class="y"><img src="assets/characters/zelda.png" alt="zelda"></i><i class="y"><img src="assets/characters/robot.png" alt="robot"></i></div></div><div class="bx last"><div class="hd"><b>7</b>Ship</div><div class="pc"><svg viewBox="0 0 64 64"><path d="M6 40h52l-8 14H14zM32 40V30"/><path d="M12 40V30h12v10M24 30V20h12v10M36 30h14v10M24 20h0"/><path d="M4 58c6 3 10 3 14 0s10-3 14 0 10 3 14 0 10-3 14 0"/></svg></div><div class="who"><i></i><i class="y"><img src="assets/characters/robot.png" alt="robot"></i></div></div></div>

<!--
[arc 2 · orientation] [src: .claude/skills/daily-workflow/SKILL.md, .claude/patterns/workflow/WORKFLOW-TYPE-NEWT-001.md, .claude/patterns/workflow/WORKFLOW-TYPE-CONT-001.md]
The agent ships the product. Walk back over the whole path once.
-->

---

<!-- header: '<div class="pb"><a href="#nav-s1"></a><a href="#nav-s2"></a><a href="#nav-s3" class="on"></a><a href="#nav-s4"></a><a href="#nav-s5"></a><a href="#nav-s6"></a><a href="#nav-s7"></a><a href="#nav-s8"></a><a href="#nav-s9"></a><a href="#nav-s10"></a><a href="#nav-s11"></a><a href="#nav-s12"></a></div><div class="hb">3. Problems</div>' -->

<a id="nav-s3"></a>

<!-- _class: lead -->

# 3. Problems

<!--
[src: general]
This section lists what goes wrong when an agent works alone. Each slide shows one problem.
-->

---

<div class="strip"><div class="pn"><img src="assets/comics/panel-1.png" alt="panel 1"><div class="cap">Done in 30 minutes.</div></div><div></div><div></div></div>

<!--
[arc 2 · complication] [src: general]
The agent finished the app in 30 minutes and everybody is happy. Zelda's mood drops with each panel from here.
-->

---

<div class="strip"><div class="pn old"><img src="assets/comics/panel-1.png" alt="panel 1"><div class="cap">Done in 30 minutes.</div></div><div class="pn"><img src="assets/comics/panel-2.png" alt="panel 2"><div class="cap">No authentication.</div></div><div></div></div>

<!--
[arc 2 · complication] [src: general]
The agent arrives. It is bright and eager, and nobody has told it anything.
-->

---

<div class="strip"><div class="pn old"><img src="assets/comics/panel-1.png" alt="panel 1"><div class="cap">Done in 30 minutes.</div></div><div class="pn old"><img src="assets/comics/panel-2.png" alt="panel 2"><div class="cap">No authentication.</div></div><div class="pn"><img src="assets/comics/panel-3.png" alt="panel 3"><div class="cap">Build own login screen.</div></div></div>

<!--
[arc 2 · complication] [src: general]
Asked for a login, the agent builds one by hand and is proud of it.
-->

---

<div class="strip"><div class="pn old"><img src="assets/comics/panel-2.png" alt="panel 2"><div class="cap">No authentication.</div></div><div class="pn old"><img src="assets/comics/panel-3.png" alt="panel 3"><div class="cap">Build own login screen.</div></div><div class="pn"><img src="assets/comics/panel-4.png" alt="panel 4"><div class="cap">Existing customers locked out.</div></div></div>

<!--
[arc 2 · complication] [src: general]
Only now show what was already there: Auth0, with the whole user base behind it. The users cannot get in through the new login, and nobody is happy.
-->

---

<div class="strip"><div class="pn old"><img src="assets/comics/panel-3.png" alt="panel 3"><div class="cap">Build own login screen.</div></div><div class="pn old"><img src="assets/comics/panel-4.png" alt="panel 4"><div class="cap">Existing customers locked out.</div></div><div class="pn"><img src="assets/comics/panel-5.png" alt="panel 5"><div class="cap">Use wrong tools.</div></div></div>

<!--
[arc 2 · complication] [src: general]
The agent built the app in Django. The organization's standard is FastAPI and React.
-->

---

<div class="strip"><div class="pn old"><img src="assets/comics/panel-4.png" alt="panel 4"><div class="cap">Existing customers locked out.</div></div><div class="pn old"><img src="assets/comics/panel-5.png" alt="panel 5"><div class="cap">Use wrong tools.</div></div><div class="pn"><img src="assets/comics/panel-6.png" alt="panel 6"><div class="cap">No logs. No traces.</div></div></div>

<!--
[arc 2 · complication] [src: general]
The app crashed, and the laptop says so. App Metrics shows a green check and three panels that say no data, so nobody can see why.
-->

---

<div class="strip"><div class="pn old"><img src="assets/comics/panel-5.png" alt="panel 5"><div class="cap">Use wrong tools.</div></div><div class="pn old"><img src="assets/comics/panel-6.png" alt="panel 6"><div class="cap">No logs. No traces.</div></div><div class="pn"><img src="assets/comics/panel-7.png" alt="panel 7"><div class="cap">"Make it faster."</div></div></div>

<!--
[arc 2 · complication] [src: general]
A vague request with no goal. The result is rubble, a confused agent and a frustrated human.
-->

---

<div class="strip"><div class="pn old"><img src="assets/comics/panel-6.png" alt="panel 6"><div class="cap">No logs. No traces.</div></div><div class="pn old"><img src="assets/comics/panel-7.png" alt="panel 7"><div class="cap">"Make it faster."</div></div><div class="pn"><img src="assets/comics/panel-loop.png" alt="panel 8"><div class="cap">Fix one. Break another.</div></div></div>

<!--
[arc 2 · complication] [src: general]
The agent changes something and something else breaks. Then it fixes that and the cycle repeats without end.
-->

---

<div class="strip"><div class="pn old"><img src="assets/comics/panel-7.png" alt="panel 7"><div class="cap">"Make it faster."</div></div><div class="pn old"><img src="assets/comics/panel-loop.png" alt="panel 8"><div class="cap">Fix one. Break another.</div></div><div class="pn"><img src="assets/comics/panel-8.png" alt="panel 9"><div class="cap">Close guidance every step.</div></div></div>

<!--
[arc 2 · complication] [src: general]
The human ends up steering the agent by hand through every step.
-->

---

<div class="strip"><div class="pn old"><img src="assets/comics/panel-loop.png" alt="panel 8"><div class="cap">Fix one. Break another.</div></div><div class="pn old"><img src="assets/comics/panel-8.png" alt="panel 9"><div class="cap">Close guidance every step.</div></div><div class="pn"><img src="assets/comics/panel-9.png" alt="panel 10"><div class="cap">Brilliant. And it knows nothing about us.</div></div></div>

<!--
[arc 2 · complication] [src: general]
Name the point and stop. The agent is capable and has no context. Leave it unsolved.
-->

---

<div class="strip"><div class="pn old"><img src="assets/comics/panel-8.png" alt="panel 9"><div class="cap">Close guidance every step.</div></div><div class="pn"><img src="assets/comics/panel-9.png" alt="panel 10"><div class="cap">Brilliant. And it knows nothing about us.</div></div><div></div></div>

<!--
[arc 2 · complication] [src: general]
Hold on the last panel. Let the room sit with the problem before the next section.
-->

---

<!-- header: '<div class="pb"><a href="#nav-s1"></a><a href="#nav-s2"></a><a href="#nav-s3"></a><a href="#nav-s4" class="on"></a><a href="#nav-s5"></a><a href="#nav-s6"></a><a href="#nav-s7"></a><a href="#nav-s8"></a><a href="#nav-s9"></a><a href="#nav-s10"></a><a href="#nav-s11"></a><a href="#nav-s12"></a></div><div class="hb">4. Inside a Coding Agent</div>' -->

<a id="nav-s4"></a>

<!-- _class: lead -->

# 4. Inside a Coding Agent

<!--
[src: general]
This section opens the box. It starts with the language model and its context, then names the parts of any coding agent. It reads on its own and applies to any product.
-->

---

# An LLM

<div class="dg"><svg viewBox="0 0 1100 400"><defs><marker id="ah34" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0L10 5L0 10z" fill="#009edb"/></marker></defs><rect class="nd" x="20" y="34" width="1060" height="92" rx="12" fill="#fff"/><text class="lb" x="74" y="24">Context</text><image href="assets/characters/zelda.png" x="32" y="48" width="64" height="64"/><rect x="110" y="54" width="115" height="52" rx="8" fill="#cfe6f2" stroke="#c3d7e4" stroke-width="2"/><text class="lb" x="167" y="89">Hello</text><rect x="235" y="54" width="115" height="52" rx="8" fill="#cfe6f2" stroke="#c3d7e4" stroke-width="2"/><text class="lb" x="292" y="89">Robot</text><rect x="360" y="54" width="47" height="52" rx="8" fill="#cfe6f2" stroke="#c3d7e4" stroke-width="2"/><text class="lb" x="383" y="89">!</text><g fill="#e9f2f8" stroke="#8fb3c7" stroke-width="3"><path d="M30 188V348a100.0 18 0 0 0 200 0V188"/><ellipse cx="130.0" cy="188" rx="100.0" ry="18" fill="#fff"/><path d="M30 241a100.0 18 0 0 0 200 0" fill="none"/><path d="M30 295a100.0 18 0 0 0 200 0" fill="none"/></g><rect x="56" y="221" width="18" height="6" rx="3" fill="#8fb3c7" opacity="0.7"/><rect x="86" y="220" width="18" height="6" rx="3" fill="#8fb3c7" opacity="0.7"/><rect x="116" y="222" width="18" height="6" rx="3" fill="#8fb3c7" opacity="0.7"/><rect x="146" y="217" width="18" height="6" rx="3" fill="#8fb3c7" opacity="0.7"/><rect x="176" y="219" width="18" height="6" rx="3" fill="#8fb3c7" opacity="0.7"/><rect x="56" y="272" width="18" height="6" rx="3" fill="#8fb3c7" opacity="0.7"/><rect x="86" y="274" width="18" height="6" rx="3" fill="#8fb3c7" opacity="0.7"/><rect x="116" y="275" width="18" height="6" rx="3" fill="#8fb3c7" opacity="0.7"/><rect x="146" y="275" width="18" height="6" rx="3" fill="#8fb3c7" opacity="0.7"/><rect x="176" y="275" width="18" height="6" rx="3" fill="#8fb3c7" opacity="0.7"/><rect x="56" y="326" width="18" height="6" rx="3" fill="#8fb3c7" opacity="0.7"/><rect x="86" y="325" width="18" height="6" rx="3" fill="#8fb3c7" opacity="0.7"/><rect x="116" y="327" width="18" height="6" rx="3" fill="#8fb3c7" opacity="0.7"/><rect x="146" y="323" width="18" height="6" rx="3" fill="#8fb3c7" opacity="0.7"/><rect x="176" y="323" width="18" height="6" rx="3" fill="#8fb3c7" opacity="0.7"/><text class="lb" x="130" y="392">Knowledge</text><path class="aw" d="M230 268H322" marker-end="url(#ah34)"/><path class="aw" d="M430 126V212" marker-end="url(#ah34)"/><rect class="nd" x="330" y="220" width="200" height="96" rx="10" fill="#fff"/><svg class="pg" x="344" y="242" width="52" height="52" viewBox="0 0 64 64"><rect x="16" y="16" width="32" height="32" rx="4"/><rect x="25" y="25" width="14" height="14"/><path d="M24 16V8M32 16V8M40 16V8M24 56v-8M32 56v-8M40 56v-8M16 24H8M16 32H8M16 40H8M56 24h-8M56 32h-8M56 40h-8"/></svg><text x="414" y="277">LLM</text><path class="aw" d="M530 268H602" marker-end="url(#ah34)"/><text x="620" y="230">Greetings</text><rect x="800" y="200" width="149" height="40" rx="6" fill="#00678f"/><text class="lb" x="989" y="229">62%</text><text x="620" y="282" style="fill:#8fa3b0">Hi</text><rect x="800" y="252" width="58" height="40" rx="6" fill="#cfe6f2"/><text class="lb" x="898" y="281">24%</text><text x="620" y="334" style="fill:#8fa3b0">Beep</text><rect x="800" y="304" width="22" height="40" rx="6" fill="#cfe6f2"/><text class="lb" x="862" y="333">9%</text></svg></div>

<!--
[src: general]
A language model holds a large bank of knowledge from its training. It takes text, called the context, and gives the most probable next token. The human typed Hello Robot. The most probable next token is Greetings.
-->

---

# An LLM

<div class="dg"><svg viewBox="0 0 1100 400"><defs><marker id="ah35" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0L10 5L0 10z" fill="#009edb"/></marker></defs><rect class="nd" x="20" y="34" width="1060" height="92" rx="12" fill="#fff"/><text class="lb" x="74" y="24">Context</text><image href="assets/characters/zelda.png" x="32" y="48" width="64" height="64"/><rect x="110" y="54" width="115" height="52" rx="8" fill="#cfe6f2" stroke="#c3d7e4" stroke-width="2"/><text class="lb" x="167" y="89">Hello</text><rect x="235" y="54" width="115" height="52" rx="8" fill="#cfe6f2" stroke="#c3d7e4" stroke-width="2"/><text class="lb" x="292" y="89">Robot</text><rect x="360" y="54" width="47" height="52" rx="8" fill="#cfe6f2" stroke="#c3d7e4" stroke-width="2"/><text class="lb" x="383" y="89">!</text><image href="assets/characters/robot.png" x="425" y="48" width="64" height="64"/><rect x="501" y="54" width="183" height="52" rx="8" fill="#00678f" stroke="#c3d7e4" stroke-width="2"/><text class="lb" x="592" y="89" style="fill:#fff">Greetings</text><g fill="#e9f2f8" stroke="#8fb3c7" stroke-width="3"><path d="M30 188V348a100.0 18 0 0 0 200 0V188"/><ellipse cx="130.0" cy="188" rx="100.0" ry="18" fill="#fff"/><path d="M30 241a100.0 18 0 0 0 200 0" fill="none"/><path d="M30 295a100.0 18 0 0 0 200 0" fill="none"/></g><rect x="56" y="221" width="18" height="6" rx="3" fill="#8fb3c7" opacity="0.7"/><rect x="86" y="220" width="18" height="6" rx="3" fill="#8fb3c7" opacity="0.7"/><rect x="116" y="222" width="18" height="6" rx="3" fill="#8fb3c7" opacity="0.7"/><rect x="146" y="217" width="18" height="6" rx="3" fill="#8fb3c7" opacity="0.7"/><rect x="176" y="219" width="18" height="6" rx="3" fill="#8fb3c7" opacity="0.7"/><rect x="56" y="272" width="18" height="6" rx="3" fill="#8fb3c7" opacity="0.7"/><rect x="86" y="274" width="18" height="6" rx="3" fill="#8fb3c7" opacity="0.7"/><rect x="116" y="275" width="18" height="6" rx="3" fill="#8fb3c7" opacity="0.7"/><rect x="146" y="275" width="18" height="6" rx="3" fill="#8fb3c7" opacity="0.7"/><rect x="176" y="275" width="18" height="6" rx="3" fill="#8fb3c7" opacity="0.7"/><rect x="56" y="326" width="18" height="6" rx="3" fill="#8fb3c7" opacity="0.7"/><rect x="86" y="325" width="18" height="6" rx="3" fill="#8fb3c7" opacity="0.7"/><rect x="116" y="327" width="18" height="6" rx="3" fill="#8fb3c7" opacity="0.7"/><rect x="146" y="323" width="18" height="6" rx="3" fill="#8fb3c7" opacity="0.7"/><rect x="176" y="323" width="18" height="6" rx="3" fill="#8fb3c7" opacity="0.7"/><text class="lb" x="130" y="392">Knowledge</text><path class="aw" d="M230 268H322" marker-end="url(#ah35)"/><path class="aw" d="M430 126V212" marker-end="url(#ah35)"/><rect class="nd" x="330" y="220" width="200" height="96" rx="10" fill="#fff"/><svg class="pg" x="344" y="242" width="52" height="52" viewBox="0 0 64 64"><rect x="16" y="16" width="32" height="32" rx="4"/><rect x="25" y="25" width="14" height="14"/><path d="M24 16V8M32 16V8M40 16V8M24 56v-8M32 56v-8M40 56v-8M16 24H8M16 32H8M16 40H8M56 24h-8M56 32h-8M56 40h-8"/></svg><text x="414" y="277">LLM</text><path class="aw" d="M530 268H602" marker-end="url(#ah35)"/><text x="620" y="230">Human</text><rect x="800" y="200" width="170" height="40" rx="6" fill="#00678f"/><text class="lb" x="1010" y="229">71%</text><text x="620" y="282" style="fill:#8fa3b0">friend</text><rect x="800" y="252" width="43" height="40" rx="6" fill="#cfe6f2"/><text class="lb" x="883" y="281">18%</text><text x="620" y="334" style="fill:#8fa3b0">!</text><rect x="800" y="304" width="14" height="40" rx="6" fill="#cfe6f2"/><text class="lb" x="854" y="333">6%</text></svg></div>

<!--
[src: general]
The chosen token is added to the context and the model runs again on the longer text. Now the most probable next token is Human. This loop is called autoregression.
-->

---

# An LLM

<div class="dg"><svg viewBox="0 0 1100 400"><defs><marker id="ah36" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0L10 5L0 10z" fill="#009edb"/></marker></defs><rect class="nd" x="20" y="34" width="1060" height="92" rx="12" fill="#fff"/><text class="lb" x="74" y="24">Context</text><image href="assets/characters/zelda.png" x="32" y="48" width="64" height="64"/><rect x="110" y="54" width="115" height="52" rx="8" fill="#cfe6f2" stroke="#c3d7e4" stroke-width="2"/><text class="lb" x="167" y="89">Hello</text><rect x="235" y="54" width="115" height="52" rx="8" fill="#cfe6f2" stroke="#c3d7e4" stroke-width="2"/><text class="lb" x="292" y="89">Robot</text><rect x="360" y="54" width="47" height="52" rx="8" fill="#cfe6f2" stroke="#c3d7e4" stroke-width="2"/><text class="lb" x="383" y="89">!</text><image href="assets/characters/robot.png" x="425" y="48" width="64" height="64"/><rect x="501" y="54" width="183" height="52" rx="8" fill="#e9f2f8" stroke="#c3d7e4" stroke-width="2"/><text class="lb" x="592" y="89">Greetings</text><rect x="694" y="54" width="115" height="52" rx="8" fill="#00678f" stroke="#c3d7e4" stroke-width="2"/><text class="lb" x="751" y="89" style="fill:#fff">Human</text><g fill="#e9f2f8" stroke="#8fb3c7" stroke-width="3"><path d="M30 188V348a100.0 18 0 0 0 200 0V188"/><ellipse cx="130.0" cy="188" rx="100.0" ry="18" fill="#fff"/><path d="M30 241a100.0 18 0 0 0 200 0" fill="none"/><path d="M30 295a100.0 18 0 0 0 200 0" fill="none"/></g><rect x="56" y="221" width="18" height="6" rx="3" fill="#8fb3c7" opacity="0.7"/><rect x="86" y="220" width="18" height="6" rx="3" fill="#8fb3c7" opacity="0.7"/><rect x="116" y="222" width="18" height="6" rx="3" fill="#8fb3c7" opacity="0.7"/><rect x="146" y="217" width="18" height="6" rx="3" fill="#8fb3c7" opacity="0.7"/><rect x="176" y="219" width="18" height="6" rx="3" fill="#8fb3c7" opacity="0.7"/><rect x="56" y="272" width="18" height="6" rx="3" fill="#8fb3c7" opacity="0.7"/><rect x="86" y="274" width="18" height="6" rx="3" fill="#8fb3c7" opacity="0.7"/><rect x="116" y="275" width="18" height="6" rx="3" fill="#8fb3c7" opacity="0.7"/><rect x="146" y="275" width="18" height="6" rx="3" fill="#8fb3c7" opacity="0.7"/><rect x="176" y="275" width="18" height="6" rx="3" fill="#8fb3c7" opacity="0.7"/><rect x="56" y="326" width="18" height="6" rx="3" fill="#8fb3c7" opacity="0.7"/><rect x="86" y="325" width="18" height="6" rx="3" fill="#8fb3c7" opacity="0.7"/><rect x="116" y="327" width="18" height="6" rx="3" fill="#8fb3c7" opacity="0.7"/><rect x="146" y="323" width="18" height="6" rx="3" fill="#8fb3c7" opacity="0.7"/><rect x="176" y="323" width="18" height="6" rx="3" fill="#8fb3c7" opacity="0.7"/><text class="lb" x="130" y="392">Knowledge</text><path class="aw" d="M230 268H322" marker-end="url(#ah36)"/><path class="aw" d="M430 126V212" marker-end="url(#ah36)"/><rect class="nd" x="330" y="220" width="200" height="96" rx="10" fill="#fff"/><svg class="pg" x="344" y="242" width="52" height="52" viewBox="0 0 64 64"><rect x="16" y="16" width="32" height="32" rx="4"/><rect x="25" y="25" width="14" height="14"/><path d="M24 16V8M32 16V8M40 16V8M24 56v-8M32 56v-8M40 56v-8M16 24H8M16 32H8M16 40H8M56 24h-8M56 32h-8M56 40h-8"/></svg><text x="414" y="277">LLM</text><path class="aw" d="M530 268H602" marker-end="url(#ah36)"/><text x="620" y="230">(end)</text><rect x="800" y="200" width="211" height="40" rx="6" fill="#00678f"/><text class="lb" x="1051" y="229">88%</text><text x="620" y="282" style="fill:#8fa3b0">!</text><rect x="800" y="252" width="22" height="40" rx="6" fill="#cfe6f2"/><text class="lb" x="862" y="281">9%</text><text x="620" y="334" style="fill:#8fa3b0">being</text><rect x="800" y="304" width="5" height="40" rx="6" fill="#cfe6f2"/><text class="lb" x="845" y="333">2%</text></svg></div>

<!--
[src: general]
The loop repeats until the most probable token is the end marker. The reply is Greetings Human. The model wrote it one token at a time, and everything it knows about the task is in the context.
-->

---

# Prompts

<div class="dg"><svg viewBox="0 0 1100 452"><defs><marker id="ah37" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0L10 5L0 10z" fill="#009edb"/></marker></defs><text x="30" y="48">Turn 1</text><rect x="230" y="10" width="134" height="58" rx="8" fill="#00678f" stroke="#c3d7e4" stroke-width="2"/><text class="lb" x="297" y="48" style="fill:#fff">Prompt 1</text><rect x="370" y="10" width="134" height="58" rx="8" fill="#fff" stroke="#c3d7e4" stroke-width="2"/><text class="lb" x="437" y="48">Answer 1</text><text x="30" y="138">Turn 2</text><rect x="230" y="100" width="134" height="58" rx="8" fill="#cfe6f2" stroke="#c3d7e4" stroke-width="2"/><text class="lb" x="297" y="138">Prompt 1</text><rect x="370" y="100" width="134" height="58" rx="8" fill="#fff" stroke="#c3d7e4" stroke-width="2"/><text class="lb" x="437" y="138">Answer 1</text><rect x="510" y="100" width="134" height="58" rx="8" fill="#00678f" stroke="#c3d7e4" stroke-width="2"/><text class="lb" x="577" y="138" style="fill:#fff">Prompt 2</text><rect x="650" y="100" width="134" height="58" rx="8" fill="#fff" stroke="#c3d7e4" stroke-width="2"/><text class="lb" x="717" y="138">Answer 2</text><text x="30" y="228">Turn 3</text><rect x="230" y="190" width="134" height="58" rx="8" fill="#cfe6f2" stroke="#c3d7e4" stroke-width="2"/><text class="lb" x="297" y="228">Prompt 1</text><rect x="370" y="190" width="134" height="58" rx="8" fill="#fff" stroke="#c3d7e4" stroke-width="2"/><text class="lb" x="437" y="228">Answer 1</text><rect x="510" y="190" width="134" height="58" rx="8" fill="#cfe6f2" stroke="#c3d7e4" stroke-width="2"/><text class="lb" x="577" y="228">Prompt 2</text><rect x="650" y="190" width="134" height="58" rx="8" fill="#fff" stroke="#c3d7e4" stroke-width="2"/><text class="lb" x="717" y="228">Answer 2</text><rect x="790" y="190" width="134" height="58" rx="8" fill="#00678f" stroke="#c3d7e4" stroke-width="2"/><text class="lb" x="857" y="228" style="fill:#fff">Prompt 3</text><rect x="930" y="190" width="134" height="58" rx="8" fill="#fff" stroke="#c3d7e4" stroke-width="2"/><text class="lb" x="997" y="228">Answer 3</text><g fill="#e9f2f8" stroke="#8fb3c7" stroke-width="3"><path d="M230 307V405a85.0 15 0 0 0 170 0V307"/><ellipse cx="315.0" cy="307" rx="85.0" ry="15" fill="#fff"/><path d="M230 340a85.0 15 0 0 0 170 0" fill="none"/><path d="M230 372a85.0 15 0 0 0 170 0" fill="none"/></g><text class="lb" x="315" y="446">Knowledge</text><path class="aw" d="M400 356H472" marker-end="url(#ah37)"/><path class="aw" d="M580 256V308" marker-end="url(#ah37)"/><rect class="nd" x="480" y="316" width="200" height="80" rx="10" fill="#fff"/><svg class="pg" x="494" y="330" width="52" height="52" viewBox="0 0 64 64"><rect x="16" y="16" width="32" height="32" rx="4"/><rect x="25" y="25" width="14" height="14"/><path d="M24 16V8M32 16V8M40 16V8M24 56v-8M32 56v-8M40 56v-8M16 24H8M16 32H8M16 40H8M56 24h-8M56 32h-8M56 40h-8"/></svg><text x="564" y="365">LLM</text><path class="aw" d="M680 356H752" marker-end="url(#ah37)"/><rect x="760" y="327" width="134" height="58" rx="8" fill="#fff" stroke="#c3d7e4" stroke-width="2"/><text class="lb" x="827" y="365">Answer 3</text></svg></div>

<!--
[src: general]
A prompt is text you add to the context. The model answers, and the answer is added too. Each new prompt is added to everything that came before, so the context only grows. The model never sees your prompt alone.
-->

---

# The Agent Loop

<div class="dg"><svg viewBox="0 0 1100 410"><defs><marker id="ah38" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0L10 5L0 10z" fill="#009edb"/></marker></defs><image href="assets/characters/zelda.png" x="40" y="116" width="150" height="150"/><text class="lb" x="115" y="296">Human</text><rect x="300" y="10" width="780" height="390" rx="16" fill="none" stroke="#8fb3c7" stroke-width="3" stroke-dasharray="10 8"/><text class="lb" x="945" y="388">Hidden from the human</text><rect class="nd" x="340" y="114" width="200" height="90" rx="10" fill="#e9f2f8"/><svg class="pg" x="356" y="133" width="52" height="52" viewBox="0 0 64 64"><path d="M8 10h48v32H30L18 54V42H8z"/><path d="M18 22h28M18 31h18"/></svg><text x="424" y="168">Context</text><rect class="nd" x="620" y="114" width="190" height="90" rx="10" fill="#fff"/><svg class="pg" x="636" y="133" width="52" height="52" viewBox="0 0 64 64"><rect x="16" y="16" width="32" height="32" rx="4"/><rect x="25" y="25" width="14" height="14"/><path d="M24 16V8M32 16V8M40 16V8M24 56v-8M32 56v-8M40 56v-8M16 24H8M16 32H8M16 40H8M56 24h-8M56 32h-8M56 40h-8"/></svg><text x="704" y="168">Model</text><rect class="nd" x="880" y="114" width="170" height="90" rx="10" fill="#e9f2f8"/><svg class="pg" x="896" y="133" width="52" height="52" viewBox="0 0 64 64"><path d="M40 8a14 14 0 0 0-13 19L8 46l10 10 19-19a14 14 0 0 0 19-13l-9 9-8-2-2-8 9-9a14 14 0 0 0-6-1z"/></svg><text x="964" y="168">Tool</text><path class="aw" d="M190 159H332" marker-end="url(#ah38)"/><text class="lb" x="245" y="144">prompt</text><path class="aw" d="M540 159H612" marker-end="url(#ah38)"/><path class="aw" d="M810 159H872" marker-end="url(#ah38)"/><text class="lb" x="841" y="144">call</text><path class="aw" d="M965 114V60H440V106" marker-end="url(#ah38)"/><text class="lb" x="700" y="46">result</text><rect class="nd" x="620" y="296" width="190" height="74" rx="10" fill="#fff"/><svg class="pg" x="636" y="307" width="52" height="52" viewBox="0 0 64 64"><path d="M8 10h48v32H30L18 54V42H8z"/><path d="M18 22h28M18 31h18"/></svg><text x="704" y="342">Answer</text><path class="aw" d="M715 204V288" marker-end="url(#ah38)"/><text class="lb" x="800" y="254">no tool call</text><path class="aw" d="M620 333H240V246H198" marker-end="url(#ah38)"/><text class="lb" x="450" y="318">final result</text></svg></div>

<!--
[src: general]
The human enters the loop with one prompt. Inside, the model reads its context and calls a tool. The result joins the context and the cycle repeats. The human does not see this inner loop. When the model makes no more tool calls, the final result goes back to the human.
-->

---

# Tools and Tool Calls

<div class="dg"><svg viewBox="0 0 1100 400"><defs><marker id="ah39" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0L10 5L0 10z" fill="#009edb"/></marker><marker id="ahs39" viewBox="0 0 10 10" refX="2" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M10 0L0 5L10 10z" fill="#009edb"/></marker></defs><rect class="nd" x="30" y="110" width="250" height="110" rx="10" fill="#fff"/><image href="assets/characters/robot.png" x="44" y="127" width="76" height="76"/><text x="130" y="174">Model</text><rect class="nd" x="820" y="110" width="250" height="110" rx="10" fill="#e9f2f8"/><svg class="pg" x="838" y="135" width="60" height="60" viewBox="0 0 64 64"><path d="M40 8a14 14 0 0 0-13 19L8 46l10 10 19-19a14 14 0 0 0 19-13l-9 9-8-2-2-8 9-9a14 14 0 0 0-6-1z"/></svg><text x="920" y="174">Tool</text><path class="aw" d="M280 140H812" marker-end="url(#ah39)"/><path class="aw" d="M820 190H288" marker-end="url(#ah39)"/><text class="lb" x="550" y="96">Call</text><text class="mono" x="550" y="128" text-anchor="middle">read_file("config.yaml")</text><text class="lb" x="550" y="232">Result</text><text class="mono" x="550" y="264" text-anchor="middle">the file text</text><text class="lb" x="550" y="322">Tools</text><rect x="35" y="336" width="196" height="54" rx="27" fill="#00678f" stroke="#c3d7e4" stroke-width="2"/><text class="mono" x="133" y="371" text-anchor="middle" style="fill:#fff">read_file</text><rect x="243" y="336" width="196" height="54" rx="27" fill="#e9f2f8" stroke="#c3d7e4" stroke-width="2"/><text class="mono" x="341" y="371" text-anchor="middle">edit_file</text><rect x="451" y="336" width="196" height="54" rx="27" fill="#e9f2f8" stroke="#c3d7e4" stroke-width="2"/><text class="mono" x="549" y="371" text-anchor="middle">list_dir</text><rect x="659" y="336" width="196" height="54" rx="27" fill="#e9f2f8" stroke="#c3d7e4" stroke-width="2"/><text class="mono" x="757" y="371" text-anchor="middle">run_command</text><rect x="867" y="336" width="196" height="54" rx="27" fill="#e9f2f8" stroke="#c3d7e4" stroke-width="2"/><text class="mono" x="965" y="371" text-anchor="middle">search_text</text></svg></div>

<!--
[src: general]
A tool call is a structured request. The model asks, a program outside the model runs it, and the result comes back as text. The example reads a file. Other common tools edit a file, list a directory, run a command and search text.
-->

---

# What a Request Holds

<div class="dg"><svg viewBox="0 0 1100 350"><defs><marker id="ah40" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0L10 5L0 10z" fill="#009edb"/></marker><marker id="ahs40" viewBox="0 0 10 10" refX="2" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M10 0L0 5L10 10z" fill="#009edb"/></marker></defs><rect class="nd" x="30" y="6" width="520" height="336" rx="12" fill="#fff"/><text class="lb" x="290" y="40">Request</text><rect class="nd" x="50" y="58" width="480" height="56" rx="8" fill="#e9f2f8"/><text x="290" y="95" text-anchor="middle">System prompt</text><rect class="nd" x="50" y="126" width="480" height="56" rx="8" fill="#e9f2f8"/><text x="290" y="163" text-anchor="middle">Instruction files</text><rect class="nd" x="50" y="194" width="480" height="56" rx="8" fill="#e9f2f8"/><text x="290" y="231" text-anchor="middle">Conversation</text><rect class="nd" x="50" y="262" width="480" height="56" rx="8" fill="#e9f2f8"/><text x="290" y="299" text-anchor="middle">Tool results</text><path class="aw" d="M550 175H802" marker-end="url(#ah40)"/><text class="lb" x="676" y="160">every time</text><rect class="nd" x="810" y="120" width="250" height="110" rx="10" fill="#fff"/><image href="assets/characters/robot.png" x="824" y="137" width="76" height="76"/><text x="910" y="184">Model</text></svg></div>

<!--
[src: general]
Each model request carries all four parts. The model keeps no memory between requests, so the full list repeats every time.
-->

---

# Context and Compaction

<div class="dg"><svg viewBox="0 0 1100 300"><defs><marker id="ah41" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0L10 5L0 10z" fill="#009edb"/></marker><marker id="ahs41" viewBox="0 0 10 10" refX="2" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M10 0L0 5L10 10z" fill="#009edb"/></marker></defs><text x="30" y="48">Start</text><rect class="nd" x="330" y="10" width="740" height="58" rx="8" fill="#fff"/><rect x="330" y="10" width="220" height="58" rx="8" fill="#cfe6f2" stroke="#c3d7e4" stroke-width="2"/><text class="lb" x="440" y="48">Turns</text><text x="30" y="158">Near the limit</text><rect class="nd" x="330" y="120" width="740" height="58" rx="8" fill="#fff"/><rect x="330" y="120" width="700" height="58" rx="8" fill="#8fc7e0" stroke="#c3d7e4" stroke-width="2"/><text class="lb" x="680" y="158">Turns and results</text><text x="30" y="268">After compaction</text><rect class="nd" x="330" y="230" width="740" height="58" rx="8" fill="#fff"/><rect x="330" y="230" width="150" height="58" rx="8" fill="#00678f" stroke="#c3d7e4" stroke-width="2"/><rect x="480" y="230" width="180" height="58" rx="8" fill="#cfe6f2" stroke="#c3d7e4" stroke-width="2"/><text class="lb" x="570" y="268">Recent</text><text class="lb" x="405" y="268" style="fill:#fff">Summary</text><path class="aw" d="M700 180V226" marker-end="url(#ah41)"/></svg></div>

<!--
[src: general]
The context window is the working space of the model. It fills as the session grows. Near the limit, compaction replaces old turns with a summary, and the summary can lose detail.
-->

---

<!-- header: '<div class="pb"><a href="#nav-s1"></a><a href="#nav-s2"></a><a href="#nav-s3"></a><a href="#nav-s4"></a><a href="#nav-s5" class="on"></a><a href="#nav-s6"></a><a href="#nav-s7"></a><a href="#nav-s8"></a><a href="#nav-s9"></a><a href="#nav-s10"></a><a href="#nav-s11"></a><a href="#nav-s12"></a></div><div class="hb">5. Harness</div>' -->

<a id="nav-s5"></a>

<!-- _class: lead -->

# 5. Harness

<!--
[src: .claude/skills/architect/SKILL.md]
The harness is the onboarding the agent never got in the story. It has three building blocks: skills, agents and tools. The examples come from this repository.
-->

---

# Three Building Blocks

<div class="tl w3"><div class="bx"><div class="hd">Skill</div><div class="pc"><svg viewBox="0 0 64 64"><path d="M10 10h38a6 6 0 0 1 6 6v38H16a6 6 0 0 1-6-6zM10 48a6 6 0 0 1 6-6h38"/></svg></div><div class="ds">Procedure</div></div><div class="bx"><div class="hd">Agent</div><div class="pc"><img src="assets/characters/robot.png" alt="robot"></div><div class="ds">Worker</div></div><div class="bx"><div class="hd">Tool</div><div class="pc"><svg viewBox="0 0 64 64"><path d="M40 8a14 14 0 0 0-13 19L8 46l10 10 19-19a14 14 0 0 0 19-13l-9 9-8-2-2-8 9-9a14 14 0 0 0-6-1z"/></svg></div><div class="ds">Action</div></div></div>

<p class="credit">Adapted from <a href="https://github.com/proffesor-for-testing" target="_blank" rel="noopener">Dragan Spiridonov</a> and <a href="https://github.com/glebis" target="_blank" rel="noopener">Glebis</a></p>

<!--
[src: credit, general, .claude/skills/architect/SKILL.md, .claude/agents/daily-workflow/reflect-agent.md]
A skill is a written procedure that an agent loads for one kind of work. An agent is a worker with its own role, tool list and model. A tool is one action, such as Read or Bash. Credit Dragan Spiridonov and Glebis as sources of skills and agents.
-->

---

# Three More

<div class="tl w6"><div class="bx old"><div class="hd">Skill</div><div class="pc"><svg viewBox="0 0 64 64"><path d="M10 10h38a6 6 0 0 1 6 6v38H16a6 6 0 0 1-6-6zM10 48a6 6 0 0 1 6-6h38"/></svg></div><div class="ds">Procedure</div></div><div class="bx old"><div class="hd">Agent</div><div class="pc"><img src="assets/characters/robot.png" alt="robot"></div><div class="ds">Worker</div></div><div class="bx old"><div class="hd">Tool</div><div class="pc"><svg viewBox="0 0 64 64"><path d="M40 8a14 14 0 0 0-13 19L8 46l10 10 19-19a14 14 0 0 0 19-13l-9 9-8-2-2-8 9-9a14 14 0 0 0-6-1z"/></svg></div><div class="ds">Action</div></div><div class="bx"><div class="hd">Template</div><div class="pc"><svg viewBox="0 0 64 64"><path d="M16 6h22l10 10v42H16z"/><path d="M38 6v10h10M23 28h18M23 36h18M23 44h18M23 20h8"/></svg></div><div class="ds">Copy</div></div><div class="bx"><div class="hd">Pattern</div><div class="pc"><svg viewBox="0 0 64 64"><rect x="6" y="10" width="20" height="14" rx="2"/><rect x="38" y="10" width="20" height="14" rx="2"/><rect x="22" y="42" width="20" height="14" rx="2"/><path d="M26 17h12M34 14l4 3-4 3M48 24v8H40M32 32v10M29 38l3 4 3-4M16 24v8h10"/></svg></div><div class="ds">Blueprint</div></div><div class="bx"><div class="hd">Workflow</div><div class="pc"><svg viewBox="0 0 64 64"><circle cx="12" cy="32" r="7"/><circle cx="32" cy="32" r="7"/><circle cx="52" cy="32" r="7"/><path d="M19 32h6M39 32h6"/></svg></div><div class="ds">Steps</div></div></div>

<!--
[src: general, .claude/patterns/MANIFEST.md, .claude/skills/daily-workflow/SKILL.md]
Three more blocks complete the harness. A template is copied as is. A pattern is a blueprint the agent adapts. A workflow chains the steps so the agent moves on without a prompt. The next slides show the problem each one solves.
-->

---

# Skill

<div class="dg"><svg viewBox="0 0 1100 370"><defs><marker id="ah45" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0L10 5L0 10z" fill="#009edb"/></marker></defs><text x="20" y="98" style="fill:#445b6b">Every day</text><text class="lb" x="362" y="48">Monday</text><rect class="nd" x="230" y="56" width="265" height="70" rx="14" fill="#e9f2f8"/><text class="mono" x="362" y="100" text-anchor="middle">Test. Build. Push.</text><text class="lb" x="647" y="48">Tuesday</text><rect class="nd" x="515" y="56" width="265" height="70" rx="14" fill="#e9f2f8"/><text class="mono" x="647" y="100" text-anchor="middle">Test. Build. Push.</text><text class="lb" x="932" y="48">Wednesday</text><rect class="nd" x="800" y="56" width="265" height="70" rx="14" fill="#e9f2f8"/><text class="mono" x="932" y="100" text-anchor="middle">Test. Build. Push.</text><g class="hid"><path class="aw" d="M560 168V204" marker-end="url(#ah45)"/><text x="20" y="298">Skill</text><rect class="nd" x="230" y="244" width="250" height="96" rx="10" fill="#e9f2f8"/><svg class="pg" x="244" y="266" width="52" height="52" viewBox="0 0 64 64"><path d="M10 10h38a6 6 0 0 1 6 6v38H16a6 6 0 0 1-6-6zM10 48a6 6 0 0 1 6-6h38"/></svg><text x="314" y="301">deploy</text><path class="aw" d="M480 292H552" marker-end="url(#ah45)"/><text class="lb" x="635" y="248">Mon</text><rect x="560" y="258" width="150" height="62" rx="31" fill="#00678f"/><text class="mono" x="635" y="298" text-anchor="middle" style="fill:#fff">/deploy</text><text class="lb" x="805" y="248">Tue</text><rect x="730" y="258" width="150" height="62" rx="31" fill="#00678f"/><text class="mono" x="805" y="298" text-anchor="middle" style="fill:#fff">/deploy</text><text class="lb" x="975" y="248">Wed</text><rect x="900" y="258" width="150" height="62" rx="31" fill="#00678f"/><text class="mono" x="975" y="298" text-anchor="middle" style="fill:#fff">/deploy</text></g></svg></div>

<!--
[src: general, .claude/skills/architect/SKILL.md]
The first problem. The human types the same prompt every day: test, build, push. It is tedious, and each day the wording drifts a little.
-->

---

# Skill

<div class="dg"><svg viewBox="0 0 1100 370"><defs><marker id="ah46" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0L10 5L0 10z" fill="#009edb"/></marker></defs><text x="20" y="98" style="fill:#445b6b">Every day</text><text class="lb" x="362" y="48">Monday</text><rect class="nd" x="230" y="56" width="265" height="70" rx="14" fill="#e9f2f8"/><text class="mono" x="362" y="100" text-anchor="middle">Test. Build. Push.</text><text class="lb" x="647" y="48">Tuesday</text><rect class="nd" x="515" y="56" width="265" height="70" rx="14" fill="#e9f2f8"/><text class="mono" x="647" y="100" text-anchor="middle">Test. Build. Push.</text><text class="lb" x="932" y="48">Wednesday</text><rect class="nd" x="800" y="56" width="265" height="70" rx="14" fill="#e9f2f8"/><text class="mono" x="932" y="100" text-anchor="middle">Test. Build. Push.</text><g><path class="aw" d="M560 168V204" marker-end="url(#ah46)"/><text x="20" y="298">Skill</text><text class="lb" x="315" y="246">You call it</text><rect x="230" y="258" width="170" height="62" rx="31" fill="#00678f"/><text class="mono" x="315" y="298" text-anchor="middle" style="fill:#fff">/deploy</text><text class="lb" x="545" y="246">Or the agent picks it</text><rect class="nd" x="420" y="258" width="250" height="62" rx="14" fill="#e9f2f8"/><text class="mono" x="545" y="298" text-anchor="middle">Ship the fix.</text><path class="aw" d="M670 289H752" marker-end="url(#ah46)"/><rect class="nd" x="760" y="244" width="250" height="96" rx="10" fill="#e9f2f8"/><svg class="pg" x="774" y="266" width="52" height="52" viewBox="0 0 64 64"><path d="M10 10h38a6 6 0 0 1 6 6v38H16a6 6 0 0 1-6-6zM10 48a6 6 0 0 1 6-6h38"/></svg><text x="844" y="301">deploy</text></g></svg></div>

<!--
[src: general, .claude/skills/architect/SKILL.md]
Write the procedure down once as a skill. The human can call it by name with a slash command. Often the agent picks the skill itself, because the request matches the skill's description. Either way the same steps run.
-->

---

# Template

<div class="dg"><svg viewBox="0 0 1100 380"><defs><marker id="ah47" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0L10 5L0 10z" fill="#009edb"/></marker></defs><text x="20" y="119" style="fill:#445b6b">LLM</text><text class="lb" x="265" y="66">Same request</text><rect class="nd" x="150" y="75" width="230" height="70" rx="14" fill="#e9f2f8"/><text class="mono" x="265" y="119" text-anchor="middle">Add an endpoint</text><path class="aw" d="M380 110H402" marker-end="url(#ah47)"/><rect class="nd" x="410" y="70" width="140" height="80" rx="10" fill="#fff"/><svg class="pg" x="422" y="86" width="48" height="48" viewBox="0 0 64 64"><rect x="16" y="16" width="32" height="32" rx="4"/><rect x="25" y="25" width="14" height="14"/><path d="M24 16V8M32 16V8M40 16V8M24 56v-8M32 56v-8M40 56v-8M16 24H8M16 32H8M16 40H8M56 24h-8M56 32h-8M56 40h-8"/></svg><text x="480" y="119">LLM</text><path class="aw" d="M550 110H582" marker-end="url(#ah47)"/><text class="lb" x="480" y="180">200 output tokens</text><rect class="nd" x="590" y="54" width="162" height="112" rx="8" fill="#fff"/><text x="600" y="86" style="font-family:ui-monospace,Menlo,monospace;font-size:12.5px;font-weight:600;fill:#0b3447">def get_user(id):</text><text x="615" y="112" style="font-family:ui-monospace,Menlo,monospace;font-size:12.5px;font-weight:600;fill:#0b3447">u = db.get(id)</text><text x="615" y="138" style="font-family:ui-monospace,Menlo,monospace;font-size:12.5px;font-weight:600;fill:#0b3447">return u</text><rect class="nd" x="759" y="54" width="162" height="112" rx="8" fill="#fff"/><text x="769" y="86" style="font-family:ui-monospace,Menlo,monospace;font-size:12.5px;font-weight:600;fill:#0b3447">async def user(i):</text><text x="784" y="112" style="font-family:ui-monospace,Menlo,monospace;font-size:12.5px;font-weight:600;fill:#0b3447">q = &quot;SELECT *&quot;</text><text x="784" y="138" style="font-family:ui-monospace,Menlo,monospace;font-size:12.5px;font-weight:600;fill:#0b3447">return run(q, i)</text><rect class="nd" x="928" y="54" width="162" height="112" rx="8" fill="#fff"/><text x="938" y="86" style="font-family:ui-monospace,Menlo,monospace;font-size:12.5px;font-weight:600;fill:#0b3447">class UserView:</text><text x="953" y="112" style="font-family:ui-monospace,Menlo,monospace;font-size:12.5px;font-weight:600;fill:#0b3447">def get(s, pk):</text><text x="968" y="138" style="font-family:ui-monospace,Menlo,monospace;font-size:12.5px;font-weight:600;fill:#0b3447">return U[pk]</text><g class="hid"><text x="20" y="315">Template</text><rect class="nd" x="150" y="266" width="230" height="80" rx="10" fill="#e9f2f8"/><svg class="pg" x="162" y="282" width="48" height="48" viewBox="0 0 64 64"><path d="M16 6h22l10 10v42H16z"/><path d="M38 6v10h10M23 28h18M23 36h18M23 44h18M23 20h8"/></svg><text x="220" y="315">Template</text><path class="aw" d="M380 306H582" marker-end="url(#ah47)"/><text class="lb" x="480" y="290">6 output tokens</text><text class="mono" x="480" y="338" text-anchor="middle">cp</text><rect class="nd" x="590" y="250" width="162" height="112" rx="8" fill="#fff"/><text x="600" y="282" style="font-family:ui-monospace,Menlo,monospace;font-size:12.5px;font-weight:600;fill:#0b3447">@router.get(&quot;/u&quot;)</text><text x="600" y="308" style="font-family:ui-monospace,Menlo,monospace;font-size:12.5px;font-weight:600;fill:#0b3447">def user(id):</text><text x="615" y="334" style="font-family:ui-monospace,Menlo,monospace;font-size:12.5px;font-weight:600;fill:#0b3447">return svc(id)</text><rect class="nd" x="759" y="250" width="162" height="112" rx="8" fill="#fff"/><text x="769" y="282" style="font-family:ui-monospace,Menlo,monospace;font-size:12.5px;font-weight:600;fill:#0b3447">@router.get(&quot;/u&quot;)</text><text x="769" y="308" style="font-family:ui-monospace,Menlo,monospace;font-size:12.5px;font-weight:600;fill:#0b3447">def user(id):</text><text x="784" y="334" style="font-family:ui-monospace,Menlo,monospace;font-size:12.5px;font-weight:600;fill:#0b3447">return svc(id)</text><rect class="nd" x="928" y="250" width="162" height="112" rx="8" fill="#fff"/><text x="938" y="282" style="font-family:ui-monospace,Menlo,monospace;font-size:12.5px;font-weight:600;fill:#0b3447">@router.get(&quot;/u&quot;)</text><text x="938" y="308" style="font-family:ui-monospace,Menlo,monospace;font-size:12.5px;font-weight:600;fill:#0b3447">def user(id):</text><text x="953" y="334" style="font-family:ui-monospace,Menlo,monospace;font-size:12.5px;font-weight:600;fill:#0b3447">return svc(id)</text></g></svg></div>

<!--
[src: general]
The second problem. A language model is not deterministic. For the same request it writes every line again, about 200 output tokens, and the code comes out different each time. The codebase turns inconsistent.
-->

---

# Template

<div class="dg"><svg viewBox="0 0 1100 380"><defs><marker id="ah48" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0L10 5L0 10z" fill="#009edb"/></marker></defs><text x="20" y="119" style="fill:#445b6b">LLM</text><text class="lb" x="265" y="66">Same request</text><rect class="nd" x="150" y="75" width="230" height="70" rx="14" fill="#e9f2f8"/><text class="mono" x="265" y="119" text-anchor="middle">Add an endpoint</text><path class="aw" d="M380 110H402" marker-end="url(#ah48)"/><rect class="nd" x="410" y="70" width="140" height="80" rx="10" fill="#fff"/><svg class="pg" x="422" y="86" width="48" height="48" viewBox="0 0 64 64"><rect x="16" y="16" width="32" height="32" rx="4"/><rect x="25" y="25" width="14" height="14"/><path d="M24 16V8M32 16V8M40 16V8M24 56v-8M32 56v-8M40 56v-8M16 24H8M16 32H8M16 40H8M56 24h-8M56 32h-8M56 40h-8"/></svg><text x="480" y="119">LLM</text><path class="aw" d="M550 110H582" marker-end="url(#ah48)"/><text class="lb" x="480" y="180">200 output tokens</text><rect class="nd" x="590" y="54" width="162" height="112" rx="8" fill="#fff"/><text x="600" y="86" style="font-family:ui-monospace,Menlo,monospace;font-size:12.5px;font-weight:600;fill:#0b3447">def get_user(id):</text><text x="615" y="112" style="font-family:ui-monospace,Menlo,monospace;font-size:12.5px;font-weight:600;fill:#0b3447">u = db.get(id)</text><text x="615" y="138" style="font-family:ui-monospace,Menlo,monospace;font-size:12.5px;font-weight:600;fill:#0b3447">return u</text><rect class="nd" x="759" y="54" width="162" height="112" rx="8" fill="#fff"/><text x="769" y="86" style="font-family:ui-monospace,Menlo,monospace;font-size:12.5px;font-weight:600;fill:#0b3447">async def user(i):</text><text x="784" y="112" style="font-family:ui-monospace,Menlo,monospace;font-size:12.5px;font-weight:600;fill:#0b3447">q = &quot;SELECT *&quot;</text><text x="784" y="138" style="font-family:ui-monospace,Menlo,monospace;font-size:12.5px;font-weight:600;fill:#0b3447">return run(q, i)</text><rect class="nd" x="928" y="54" width="162" height="112" rx="8" fill="#fff"/><text x="938" y="86" style="font-family:ui-monospace,Menlo,monospace;font-size:12.5px;font-weight:600;fill:#0b3447">class UserView:</text><text x="953" y="112" style="font-family:ui-monospace,Menlo,monospace;font-size:12.5px;font-weight:600;fill:#0b3447">def get(s, pk):</text><text x="968" y="138" style="font-family:ui-monospace,Menlo,monospace;font-size:12.5px;font-weight:600;fill:#0b3447">return U[pk]</text><g><text x="20" y="315">Template</text><rect class="nd" x="150" y="266" width="230" height="80" rx="10" fill="#e9f2f8"/><svg class="pg" x="162" y="282" width="48" height="48" viewBox="0 0 64 64"><path d="M16 6h22l10 10v42H16z"/><path d="M38 6v10h10M23 28h18M23 36h18M23 44h18M23 20h8"/></svg><text x="220" y="315">Template</text><path class="aw" d="M380 306H582" marker-end="url(#ah48)"/><text class="lb" x="480" y="290">6 output tokens</text><text class="mono" x="480" y="338" text-anchor="middle">cp</text><rect class="nd" x="590" y="250" width="162" height="112" rx="8" fill="#fff"/><text x="600" y="282" style="font-family:ui-monospace,Menlo,monospace;font-size:12.5px;font-weight:600;fill:#0b3447">@router.get(&quot;/u&quot;)</text><text x="600" y="308" style="font-family:ui-monospace,Menlo,monospace;font-size:12.5px;font-weight:600;fill:#0b3447">def user(id):</text><text x="615" y="334" style="font-family:ui-monospace,Menlo,monospace;font-size:12.5px;font-weight:600;fill:#0b3447">return svc(id)</text><rect class="nd" x="759" y="250" width="162" height="112" rx="8" fill="#fff"/><text x="769" y="282" style="font-family:ui-monospace,Menlo,monospace;font-size:12.5px;font-weight:600;fill:#0b3447">@router.get(&quot;/u&quot;)</text><text x="769" y="308" style="font-family:ui-monospace,Menlo,monospace;font-size:12.5px;font-weight:600;fill:#0b3447">def user(id):</text><text x="784" y="334" style="font-family:ui-monospace,Menlo,monospace;font-size:12.5px;font-weight:600;fill:#0b3447">return svc(id)</text><rect class="nd" x="928" y="250" width="162" height="112" rx="8" fill="#fff"/><text x="938" y="282" style="font-family:ui-monospace,Menlo,monospace;font-size:12.5px;font-weight:600;fill:#0b3447">@router.get(&quot;/u&quot;)</text><text x="938" y="308" style="font-family:ui-monospace,Menlo,monospace;font-size:12.5px;font-weight:600;fill:#0b3447">def user(id):</text><text x="953" y="334" style="font-family:ui-monospace,Menlo,monospace;font-size:12.5px;font-weight:600;fill:#0b3447">return svc(id)</text></g></svg></div>

<!--
[src: general]
A template is a file the agent copies as is. Copying is cheap: one copy command, about 6 output tokens. Every result starts from the same text, so the output is the same every time.
-->

---

# Pattern

<div class="dg"><svg viewBox="0 0 1100 380"><defs><marker id="ah49" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0L10 5L0 10z" fill="#009edb"/></marker></defs><text x="20" y="101" style="fill:#445b6b">Template</text><rect class="nd" x="150" y="52" width="230" height="80" rx="10" fill="#e9f2f8"/><svg class="pg" x="162" y="68" width="48" height="48" viewBox="0 0 64 64"><path d="M16 6h22l10 10v42H16z"/><path d="M38 6v10h10M23 28h18M23 36h18M23 44h18M23 20h8"/></svg><text x="220" y="101">Template</text><path class="aw" d="M380 92H582" marker-end="url(#ah49)"/><text class="mono" x="480" y="78" text-anchor="middle">cp</text><rect x="590" y="30" width="162" height="124" rx="8" fill="#fff" stroke="#c3d7e4" stroke-width="2"/><rect x="590" y="30" width="162" height="32" rx="8" fill="#cfe6f2" stroke="#c3d7e4" stroke-width="2"/><text class="lb" x="671" y="54">API</text><text x="600" y="88" style="font-family:ui-monospace,Menlo,monospace;font-size:12.5px;font-weight:600;fill:#00678f">@router.get(&quot;/u&quot;)</text><text x="600" y="112" style="font-family:ui-monospace,Menlo,monospace;font-size:12.5px;font-weight:600;fill:#0b3447">def user(id):</text><text x="615" y="136" style="font-family:ui-monospace,Menlo,monospace;font-size:12.5px;font-weight:600;fill:#0b3447">return svc(id)</text><rect x="759" y="30" width="162" height="124" rx="8" fill="#fff" stroke="#c0392b" stroke-width="2"/><rect x="759" y="30" width="162" height="32" rx="8" fill="#fdecea" stroke="#c0392b" stroke-width="2"/><text class="lb" x="840" y="54" style="fill:#c0392b">CLI</text><text x="769" y="88" style="font-family:ui-monospace,Menlo,monospace;font-size:12.5px;font-weight:600;fill:#00678f">@router.get(&quot;/u&quot;)</text><text x="769" y="112" style="font-family:ui-monospace,Menlo,monospace;font-size:12.5px;font-weight:600;fill:#0b3447">def user(id):</text><text x="784" y="136" style="font-family:ui-monospace,Menlo,monospace;font-size:12.5px;font-weight:600;fill:#0b3447">return svc(id)</text><rect x="928" y="30" width="162" height="124" rx="8" fill="#fff" stroke="#c0392b" stroke-width="2"/><rect x="928" y="30" width="162" height="32" rx="8" fill="#fdecea" stroke="#c0392b" stroke-width="2"/><text class="lb" x="1009" y="54" style="fill:#c0392b">Job</text><text x="938" y="88" style="font-family:ui-monospace,Menlo,monospace;font-size:12.5px;font-weight:600;fill:#00678f">@router.get(&quot;/u&quot;)</text><text x="938" y="112" style="font-family:ui-monospace,Menlo,monospace;font-size:12.5px;font-weight:600;fill:#0b3447">def user(id):</text><text x="953" y="136" style="font-family:ui-monospace,Menlo,monospace;font-size:12.5px;font-weight:600;fill:#0b3447">return svc(id)</text><g class="hid"><text x="20" y="311">Pattern</text><rect class="nd" x="150" y="262" width="230" height="80" rx="10" fill="#e9f2f8"/><svg class="pg" x="162" y="278" width="48" height="48" viewBox="0 0 64 64"><rect x="6" y="10" width="20" height="14" rx="2"/><rect x="38" y="10" width="20" height="14" rx="2"/><rect x="22" y="42" width="20" height="14" rx="2"/><path d="M26 17h12M34 14l4 3-4 3M48 24v8H40M32 32v10M29 38l3 4 3-4M16 24v8h10"/></svg><text x="220" y="311">Pattern</text><path class="aw" d="M380 302H402" marker-end="url(#ah49)"/><rect class="nd" x="410" y="262" width="140" height="80" rx="10" fill="#fff"/><svg class="pg" x="422" y="278" width="48" height="48" viewBox="0 0 64 64"><rect x="16" y="16" width="32" height="32" rx="4"/><rect x="25" y="25" width="14" height="14"/><path d="M24 16V8M32 16V8M40 16V8M24 56v-8M32 56v-8M40 56v-8M16 24H8M16 32H8M16 40H8M56 24h-8M56 32h-8M56 40h-8"/></svg><text x="480" y="311">LLM</text><path class="aw" d="M550 302H582" marker-end="url(#ah49)"/><rect x="590" y="240" width="162" height="124" rx="8" fill="#fff" stroke="#c3d7e4" stroke-width="2"/><rect x="590" y="240" width="162" height="32" rx="8" fill="#cfe6f2" stroke="#c3d7e4" stroke-width="2"/><text class="lb" x="671" y="264">API</text><text x="600" y="298" style="font-family:ui-monospace,Menlo,monospace;font-size:12.5px;font-weight:600;fill:#00678f">@router.get(&quot;/u&quot;)</text><text x="600" y="322" style="font-family:ui-monospace,Menlo,monospace;font-size:12.5px;font-weight:600;fill:#0b3447">def user(id):</text><text x="615" y="346" style="font-family:ui-monospace,Menlo,monospace;font-size:12.5px;font-weight:600;fill:#0b3447">return svc(id)</text><rect x="759" y="240" width="162" height="124" rx="8" fill="#fff" stroke="#c3d7e4" stroke-width="2"/><rect x="759" y="240" width="162" height="32" rx="8" fill="#cfe6f2" stroke="#c3d7e4" stroke-width="2"/><text class="lb" x="840" y="264">CLI</text><text x="769" y="298" style="font-family:ui-monospace,Menlo,monospace;font-size:12.5px;font-weight:600;fill:#00678f">@app.command()</text><text x="769" y="322" style="font-family:ui-monospace,Menlo,monospace;font-size:12.5px;font-weight:600;fill:#0b3447">def user(id):</text><text x="784" y="346" style="font-family:ui-monospace,Menlo,monospace;font-size:12.5px;font-weight:600;fill:#0b3447">return svc(id)</text><rect x="928" y="240" width="162" height="124" rx="8" fill="#fff" stroke="#c3d7e4" stroke-width="2"/><rect x="928" y="240" width="162" height="32" rx="8" fill="#cfe6f2" stroke="#c3d7e4" stroke-width="2"/><text class="lb" x="1009" y="264">Job</text><text x="938" y="298" style="font-family:ui-monospace,Menlo,monospace;font-size:12.5px;font-weight:600;fill:#00678f">@job.every(&quot;1h&quot;)</text><text x="938" y="322" style="font-family:ui-monospace,Menlo,monospace;font-size:12.5px;font-weight:600;fill:#0b3447">def user(id):</text><text x="953" y="346" style="font-family:ui-monospace,Menlo,monospace;font-size:12.5px;font-weight:600;fill:#0b3447">return svc(id)</text></g></svg></div>

<!--
[src: general, .claude/patterns/MANIFEST.md]
A template gives one shape for every case. Copy the API template for a command line tool or a batch job, and the code is wrong: both get a web route.
-->

---

# Pattern

<div class="dg"><svg viewBox="0 0 1100 380"><defs><marker id="ah50" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0L10 5L0 10z" fill="#009edb"/></marker></defs><text x="20" y="101" style="fill:#445b6b">Template</text><rect class="nd" x="150" y="52" width="230" height="80" rx="10" fill="#e9f2f8"/><svg class="pg" x="162" y="68" width="48" height="48" viewBox="0 0 64 64"><path d="M16 6h22l10 10v42H16z"/><path d="M38 6v10h10M23 28h18M23 36h18M23 44h18M23 20h8"/></svg><text x="220" y="101">Template</text><path class="aw" d="M380 92H582" marker-end="url(#ah50)"/><text class="mono" x="480" y="78" text-anchor="middle">cp</text><rect x="590" y="30" width="162" height="124" rx="8" fill="#fff" stroke="#c3d7e4" stroke-width="2"/><rect x="590" y="30" width="162" height="32" rx="8" fill="#cfe6f2" stroke="#c3d7e4" stroke-width="2"/><text class="lb" x="671" y="54">API</text><text x="600" y="88" style="font-family:ui-monospace,Menlo,monospace;font-size:12.5px;font-weight:600;fill:#00678f">@router.get(&quot;/u&quot;)</text><text x="600" y="112" style="font-family:ui-monospace,Menlo,monospace;font-size:12.5px;font-weight:600;fill:#0b3447">def user(id):</text><text x="615" y="136" style="font-family:ui-monospace,Menlo,monospace;font-size:12.5px;font-weight:600;fill:#0b3447">return svc(id)</text><rect x="759" y="30" width="162" height="124" rx="8" fill="#fff" stroke="#c0392b" stroke-width="2"/><rect x="759" y="30" width="162" height="32" rx="8" fill="#fdecea" stroke="#c0392b" stroke-width="2"/><text class="lb" x="840" y="54" style="fill:#c0392b">CLI</text><text x="769" y="88" style="font-family:ui-monospace,Menlo,monospace;font-size:12.5px;font-weight:600;fill:#00678f">@router.get(&quot;/u&quot;)</text><text x="769" y="112" style="font-family:ui-monospace,Menlo,monospace;font-size:12.5px;font-weight:600;fill:#0b3447">def user(id):</text><text x="784" y="136" style="font-family:ui-monospace,Menlo,monospace;font-size:12.5px;font-weight:600;fill:#0b3447">return svc(id)</text><rect x="928" y="30" width="162" height="124" rx="8" fill="#fff" stroke="#c0392b" stroke-width="2"/><rect x="928" y="30" width="162" height="32" rx="8" fill="#fdecea" stroke="#c0392b" stroke-width="2"/><text class="lb" x="1009" y="54" style="fill:#c0392b">Job</text><text x="938" y="88" style="font-family:ui-monospace,Menlo,monospace;font-size:12.5px;font-weight:600;fill:#00678f">@router.get(&quot;/u&quot;)</text><text x="938" y="112" style="font-family:ui-monospace,Menlo,monospace;font-size:12.5px;font-weight:600;fill:#0b3447">def user(id):</text><text x="953" y="136" style="font-family:ui-monospace,Menlo,monospace;font-size:12.5px;font-weight:600;fill:#0b3447">return svc(id)</text><g><text x="20" y="311">Pattern</text><rect class="nd" x="150" y="262" width="230" height="80" rx="10" fill="#e9f2f8"/><svg class="pg" x="162" y="278" width="48" height="48" viewBox="0 0 64 64"><rect x="6" y="10" width="20" height="14" rx="2"/><rect x="38" y="10" width="20" height="14" rx="2"/><rect x="22" y="42" width="20" height="14" rx="2"/><path d="M26 17h12M34 14l4 3-4 3M48 24v8H40M32 32v10M29 38l3 4 3-4M16 24v8h10"/></svg><text x="220" y="311">Pattern</text><path class="aw" d="M380 302H402" marker-end="url(#ah50)"/><rect class="nd" x="410" y="262" width="140" height="80" rx="10" fill="#fff"/><svg class="pg" x="422" y="278" width="48" height="48" viewBox="0 0 64 64"><rect x="16" y="16" width="32" height="32" rx="4"/><rect x="25" y="25" width="14" height="14"/><path d="M24 16V8M32 16V8M40 16V8M24 56v-8M32 56v-8M40 56v-8M16 24H8M16 32H8M16 40H8M56 24h-8M56 32h-8M56 40h-8"/></svg><text x="480" y="311">LLM</text><path class="aw" d="M550 302H582" marker-end="url(#ah50)"/><rect x="590" y="240" width="162" height="124" rx="8" fill="#fff" stroke="#c3d7e4" stroke-width="2"/><rect x="590" y="240" width="162" height="32" rx="8" fill="#cfe6f2" stroke="#c3d7e4" stroke-width="2"/><text class="lb" x="671" y="264">API</text><text x="600" y="298" style="font-family:ui-monospace,Menlo,monospace;font-size:12.5px;font-weight:600;fill:#00678f">@router.get(&quot;/u&quot;)</text><text x="600" y="322" style="font-family:ui-monospace,Menlo,monospace;font-size:12.5px;font-weight:600;fill:#0b3447">def user(id):</text><text x="615" y="346" style="font-family:ui-monospace,Menlo,monospace;font-size:12.5px;font-weight:600;fill:#0b3447">return svc(id)</text><rect x="759" y="240" width="162" height="124" rx="8" fill="#fff" stroke="#c3d7e4" stroke-width="2"/><rect x="759" y="240" width="162" height="32" rx="8" fill="#cfe6f2" stroke="#c3d7e4" stroke-width="2"/><text class="lb" x="840" y="264">CLI</text><text x="769" y="298" style="font-family:ui-monospace,Menlo,monospace;font-size:12.5px;font-weight:600;fill:#00678f">@app.command()</text><text x="769" y="322" style="font-family:ui-monospace,Menlo,monospace;font-size:12.5px;font-weight:600;fill:#0b3447">def user(id):</text><text x="784" y="346" style="font-family:ui-monospace,Menlo,monospace;font-size:12.5px;font-weight:600;fill:#0b3447">return svc(id)</text><rect x="928" y="240" width="162" height="124" rx="8" fill="#fff" stroke="#c3d7e4" stroke-width="2"/><rect x="928" y="240" width="162" height="32" rx="8" fill="#cfe6f2" stroke="#c3d7e4" stroke-width="2"/><text class="lb" x="1009" y="264">Job</text><text x="938" y="298" style="font-family:ui-monospace,Menlo,monospace;font-size:12.5px;font-weight:600;fill:#00678f">@job.every(&quot;1h&quot;)</text><text x="938" y="322" style="font-family:ui-monospace,Menlo,monospace;font-size:12.5px;font-weight:600;fill:#0b3447">def user(id):</text><text x="953" y="346" style="font-family:ui-monospace,Menlo,monospace;font-size:12.5px;font-weight:600;fill:#0b3447">return svc(id)</text></g></svg></div>

<!--
[src: general, .claude/patterns/MANIFEST.md]
A pattern is a blueprint. The model reads the rules and writes code that fits each case: a route, a command, a scheduled job. The entry point differs and the structure stays the same.
-->

---

# Workflow

<div class="dg"><svg viewBox="0 0 1100 420"><defs><marker id="ah51" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0L10 5L0 10z" fill="#009edb"/></marker></defs><text x="20" y="165" style="fill:#445b6b">Step by step</text><image href="assets/characters/zelda.png" x="300" y="22" width="52" height="52"/><rect class="nd" x="356" y="28" width="112" height="42" rx="12" fill="#fff"/><text class="mono" x="412" y="57" text-anchor="middle" style="font-size:17px">Now plan</text><path class="aw" d="M385 80V112" marker-end="url(#ah51)"/><rect class="nd" x="300" y="120" width="170" height="70" rx="10" fill="#e9f2f8"/><svg class="pg" x="312" y="134" width="42" height="42" viewBox="0 0 64 64"><rect x="12" y="10" width="40" height="48" rx="4"/><rect x="24" y="5" width="16" height="10" rx="2"/><path d="M20 26l3 3 5-6M34 27h12M20 40l3 3 5-6M34 41h12"/></svg><text x="364" y="164">Plan</text><image href="assets/characters/zelda.png" x="500" y="22" width="52" height="52"/><rect class="nd" x="556" y="28" width="112" height="42" rx="12" fill="#fff"/><text class="mono" x="612" y="57" text-anchor="middle" style="font-size:17px">Now code</text><path class="aw" d="M585 80V112" marker-end="url(#ah51)"/><rect class="nd" x="500" y="120" width="170" height="70" rx="10" fill="#e9f2f8"/><svg class="pg" x="512" y="134" width="42" height="42" viewBox="0 0 64 64"><path d="M22 20L10 32l12 12M42 20l12 12-12 12M36 14L28 50"/></svg><text x="564" y="164">Code</text><image href="assets/characters/zelda.png" x="700" y="22" width="52" height="52"/><rect class="nd" x="756" y="28" width="112" height="42" rx="12" fill="#fff"/><text class="mono" x="812" y="57" text-anchor="middle" style="font-size:17px">Now test</text><path class="aw" d="M785 80V112" marker-end="url(#ah51)"/><rect class="nd" x="700" y="120" width="170" height="70" rx="10" fill="#e9f2f8"/><svg class="pg" x="712" y="134" width="42" height="42" viewBox="0 0 64 64"><path d="M24 8h16M27 8v18L12 52a4 4 0 0 0 4 6h32a4 4 0 0 0 4-6L37 26V8"/><path d="M20 42h24"/></svg><text x="764" y="164">Test</text><image href="assets/characters/zelda.png" x="900" y="22" width="52" height="52"/><rect class="nd" x="956" y="28" width="112" height="42" rx="12" fill="#fff"/><text class="mono" x="1012" y="57" text-anchor="middle" style="font-size:17px">Now ship</text><path class="aw" d="M985 80V112" marker-end="url(#ah51)"/><rect class="nd" x="900" y="120" width="170" height="70" rx="10" fill="#e9f2f8"/><svg class="pg" x="912" y="134" width="42" height="42" viewBox="0 0 64 64"><path d="M6 40h52l-8 14H14zM32 40V30"/><path d="M12 40V30h12v10M24 30V20h12v10M36 30h14v10"/></svg><text x="964" y="164">Ship</text><text class="lb" x="690" y="222">4 prompts</text><g class="hid"><text x="20" y="335">Workflow</text><image href="assets/characters/zelda.png" x="172" y="296" width="60" height="60"/><rect class="nd" x="146" y="246" width="124" height="42" rx="12" fill="#fff"/><text class="mono" x="208" y="275" text-anchor="middle" style="font-size:17px">Add login</text><path class="aw" d="M234 326H276" marker-end="url(#ah51)"/><rect x="282" y="270" width="806" height="112" rx="16" fill="none" stroke="#8fb3c7" stroke-width="3" stroke-dasharray="10 8"/><rect class="nd" x="300" y="291" width="170" height="70" rx="10" fill="#e9f2f8"/><svg class="pg" x="312" y="305" width="42" height="42" viewBox="0 0 64 64"><rect x="12" y="10" width="40" height="48" rx="4"/><rect x="24" y="5" width="16" height="10" rx="2"/><path d="M20 26l3 3 5-6M34 27h12M20 40l3 3 5-6M34 41h12"/></svg><text x="364" y="335">Plan</text><path class="aw" d="M470 326H492" marker-end="url(#ah51)"/><rect class="nd" x="500" y="291" width="170" height="70" rx="10" fill="#e9f2f8"/><svg class="pg" x="512" y="305" width="42" height="42" viewBox="0 0 64 64"><path d="M22 20L10 32l12 12M42 20l12 12-12 12M36 14L28 50"/></svg><text x="564" y="335">Code</text><path class="aw" d="M670 326H692" marker-end="url(#ah51)"/><rect class="nd" x="700" y="291" width="170" height="70" rx="10" fill="#e9f2f8"/><svg class="pg" x="712" y="305" width="42" height="42" viewBox="0 0 64 64"><path d="M24 8h16M27 8v18L12 52a4 4 0 0 0 4 6h32a4 4 0 0 0 4-6L37 26V8"/><path d="M20 42h24"/></svg><text x="764" y="335">Test</text><path class="aw" d="M870 326H892" marker-end="url(#ah51)"/><rect class="nd" x="900" y="291" width="170" height="70" rx="10" fill="#e9f2f8"/><svg class="pg" x="912" y="305" width="42" height="42" viewBox="0 0 64 64"><path d="M6 40h52l-8 14H14zM32 40V30"/><path d="M12 40V30h12v10M24 30V20h12v10M36 30h14v10"/></svg><text x="964" y="335">Ship</text><text class="lb" x="690" y="412">1 prompt</text></g></svg></div>

<!--
[src: general, .claude/skills/daily-workflow/SKILL.md]
The human guides the agent through every step: now plan, now code, now test, now ship. Four prompts for one feature. This is the close guidance from the story.
-->

---

# Workflow

<div class="dg"><svg viewBox="0 0 1100 420"><defs><marker id="ah52" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0L10 5L0 10z" fill="#009edb"/></marker></defs><text x="20" y="165" style="fill:#445b6b">Step by step</text><image href="assets/characters/zelda.png" x="300" y="22" width="52" height="52"/><rect class="nd" x="356" y="28" width="112" height="42" rx="12" fill="#fff"/><text class="mono" x="412" y="57" text-anchor="middle" style="font-size:17px">Now plan</text><path class="aw" d="M385 80V112" marker-end="url(#ah52)"/><rect class="nd" x="300" y="120" width="170" height="70" rx="10" fill="#e9f2f8"/><svg class="pg" x="312" y="134" width="42" height="42" viewBox="0 0 64 64"><rect x="12" y="10" width="40" height="48" rx="4"/><rect x="24" y="5" width="16" height="10" rx="2"/><path d="M20 26l3 3 5-6M34 27h12M20 40l3 3 5-6M34 41h12"/></svg><text x="364" y="164">Plan</text><image href="assets/characters/zelda.png" x="500" y="22" width="52" height="52"/><rect class="nd" x="556" y="28" width="112" height="42" rx="12" fill="#fff"/><text class="mono" x="612" y="57" text-anchor="middle" style="font-size:17px">Now code</text><path class="aw" d="M585 80V112" marker-end="url(#ah52)"/><rect class="nd" x="500" y="120" width="170" height="70" rx="10" fill="#e9f2f8"/><svg class="pg" x="512" y="134" width="42" height="42" viewBox="0 0 64 64"><path d="M22 20L10 32l12 12M42 20l12 12-12 12M36 14L28 50"/></svg><text x="564" y="164">Code</text><image href="assets/characters/zelda.png" x="700" y="22" width="52" height="52"/><rect class="nd" x="756" y="28" width="112" height="42" rx="12" fill="#fff"/><text class="mono" x="812" y="57" text-anchor="middle" style="font-size:17px">Now test</text><path class="aw" d="M785 80V112" marker-end="url(#ah52)"/><rect class="nd" x="700" y="120" width="170" height="70" rx="10" fill="#e9f2f8"/><svg class="pg" x="712" y="134" width="42" height="42" viewBox="0 0 64 64"><path d="M24 8h16M27 8v18L12 52a4 4 0 0 0 4 6h32a4 4 0 0 0 4-6L37 26V8"/><path d="M20 42h24"/></svg><text x="764" y="164">Test</text><image href="assets/characters/zelda.png" x="900" y="22" width="52" height="52"/><rect class="nd" x="956" y="28" width="112" height="42" rx="12" fill="#fff"/><text class="mono" x="1012" y="57" text-anchor="middle" style="font-size:17px">Now ship</text><path class="aw" d="M985 80V112" marker-end="url(#ah52)"/><rect class="nd" x="900" y="120" width="170" height="70" rx="10" fill="#e9f2f8"/><svg class="pg" x="912" y="134" width="42" height="42" viewBox="0 0 64 64"><path d="M6 40h52l-8 14H14zM32 40V30"/><path d="M12 40V30h12v10M24 30V20h12v10M36 30h14v10"/></svg><text x="964" y="164">Ship</text><text class="lb" x="690" y="222">4 prompts</text><g><text x="20" y="335">Workflow</text><image href="assets/characters/zelda.png" x="172" y="296" width="60" height="60"/><rect class="nd" x="146" y="246" width="124" height="42" rx="12" fill="#fff"/><text class="mono" x="208" y="275" text-anchor="middle" style="font-size:17px">Add login</text><path class="aw" d="M234 326H276" marker-end="url(#ah52)"/><rect x="282" y="270" width="806" height="112" rx="16" fill="none" stroke="#8fb3c7" stroke-width="3" stroke-dasharray="10 8"/><rect class="nd" x="300" y="291" width="170" height="70" rx="10" fill="#e9f2f8"/><svg class="pg" x="312" y="305" width="42" height="42" viewBox="0 0 64 64"><rect x="12" y="10" width="40" height="48" rx="4"/><rect x="24" y="5" width="16" height="10" rx="2"/><path d="M20 26l3 3 5-6M34 27h12M20 40l3 3 5-6M34 41h12"/></svg><text x="364" y="335">Plan</text><path class="aw" d="M470 326H492" marker-end="url(#ah52)"/><rect class="nd" x="500" y="291" width="170" height="70" rx="10" fill="#e9f2f8"/><svg class="pg" x="512" y="305" width="42" height="42" viewBox="0 0 64 64"><path d="M22 20L10 32l12 12M42 20l12 12-12 12M36 14L28 50"/></svg><text x="564" y="335">Code</text><path class="aw" d="M670 326H692" marker-end="url(#ah52)"/><rect class="nd" x="700" y="291" width="170" height="70" rx="10" fill="#e9f2f8"/><svg class="pg" x="712" y="305" width="42" height="42" viewBox="0 0 64 64"><path d="M24 8h16M27 8v18L12 52a4 4 0 0 0 4 6h32a4 4 0 0 0 4-6L37 26V8"/><path d="M20 42h24"/></svg><text x="764" y="335">Test</text><path class="aw" d="M870 326H892" marker-end="url(#ah52)"/><rect class="nd" x="900" y="291" width="170" height="70" rx="10" fill="#e9f2f8"/><svg class="pg" x="912" y="305" width="42" height="42" viewBox="0 0 64 64"><path d="M6 40h52l-8 14H14zM32 40V30"/><path d="M12 40V30h12v10M24 30V20h12v10M36 30h14v10"/></svg><text x="964" y="335">Ship</text><text class="lb" x="690" y="412">1 prompt</text></g></svg></div>

<!--
[src: general, .claude/skills/daily-workflow/SKILL.md]
A workflow chains the steps. The human gives one prompt, add login, and the agent moves from plan to code to test to ship on its own.
-->

---

# Agent

<div class="dg"><svg viewBox="0 0 1100 370"><defs><marker id="ah53" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0L10 5L0 10z" fill="#009edb"/></marker></defs><text x="20" y="98" style="fill:#445b6b">One window</text><rect class="nd" x="230" y="62" width="840" height="58" rx="8" fill="#fff"/><rect x="230" y="62" width="120" height="58" rx="8" fill="#cfe6f2" stroke="#c3d7e4" stroke-width="2"/><text class="lb" x="290" y="100">Prompt</text><rect x="350" y="62" width="130" height="58" rx="8" fill="#e9f2f8" stroke="#c3d7e4" stroke-width="2"/><text class="lb" x="415" y="100">Code</text><rect x="480" y="62" width="560" height="58" rx="8" fill="#00678f" stroke="#c3d7e4" stroke-width="2"/><text class="lb" x="760" y="100" style="fill:#fff">pytest output</text><text class="lb" x="650" y="150">Test output fills the window</text><g class="hid"><path class="aw" d="M560 168V204" marker-end="url(#ah53)"/><text x="20" y="298">Agent</text><rect class="nd" x="230" y="262" width="480" height="58" rx="8" fill="#fff"/><rect x="230" y="262" width="120" height="58" rx="8" fill="#cfe6f2" stroke="#c3d7e4" stroke-width="2"/><text class="lb" x="290" y="300">Prompt</text><rect x="350" y="262" width="130" height="58" rx="8" fill="#e9f2f8" stroke="#c3d7e4" stroke-width="2"/><text class="lb" x="415" y="300">Code</text><rect x="480" y="262" width="110" height="58" rx="8" fill="#00678f" stroke="#c3d7e4" stroke-width="2"/><text class="lb" x="535" y="300" style="fill:#fff">Result</text><rect class="nd" x="830" y="214" width="240" height="70" rx="10" fill="#fff"/><image href="assets/characters/robot.png" x="840" y="217" width="64" height="64"/><text x="914" y="258">Agent</text><rect class="nd" x="830" y="292" width="240" height="58" rx="8" fill="#fff"/><rect x="830" y="292" width="200" height="58" rx="8" fill="#00678f" stroke="#c3d7e4" stroke-width="2"/><text class="lb" x="930" y="330" style="fill:#fff">pytest output</text><path class="aw" d="M822 250H600V258" marker-end="url(#ah53)"/><text class="lb" x="712" y="236">short paragraph</text></g></svg></div>

<!--
[src: general, .claude/skills/daily-workflow/SKILL.md]
The context grows all the time. When unit tests run, the whole pytest output sits in the window and stays there.
-->

---

# Agent

<div class="dg"><svg viewBox="0 0 1100 370"><defs><marker id="ah54" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0L10 5L0 10z" fill="#009edb"/></marker></defs><text x="20" y="98" style="fill:#445b6b">One window</text><rect class="nd" x="230" y="62" width="840" height="58" rx="8" fill="#fff"/><rect x="230" y="62" width="120" height="58" rx="8" fill="#cfe6f2" stroke="#c3d7e4" stroke-width="2"/><text class="lb" x="290" y="100">Prompt</text><rect x="350" y="62" width="130" height="58" rx="8" fill="#e9f2f8" stroke="#c3d7e4" stroke-width="2"/><text class="lb" x="415" y="100">Code</text><rect x="480" y="62" width="560" height="58" rx="8" fill="#00678f" stroke="#c3d7e4" stroke-width="2"/><text class="lb" x="760" y="100" style="fill:#fff">pytest output</text><text class="lb" x="650" y="150">Test output fills the window</text><g><path class="aw" d="M560 168V204" marker-end="url(#ah54)"/><text x="20" y="298">Agent</text><rect class="nd" x="230" y="262" width="480" height="58" rx="8" fill="#fff"/><rect x="230" y="262" width="120" height="58" rx="8" fill="#cfe6f2" stroke="#c3d7e4" stroke-width="2"/><text class="lb" x="290" y="300">Prompt</text><rect x="350" y="262" width="130" height="58" rx="8" fill="#e9f2f8" stroke="#c3d7e4" stroke-width="2"/><text class="lb" x="415" y="300">Code</text><rect x="480" y="262" width="110" height="58" rx="8" fill="#00678f" stroke="#c3d7e4" stroke-width="2"/><text class="lb" x="535" y="300" style="fill:#fff">Result</text><rect class="nd" x="830" y="214" width="240" height="70" rx="10" fill="#fff"/><image href="assets/characters/robot.png" x="840" y="217" width="64" height="64"/><text x="914" y="258">Agent</text><rect class="nd" x="830" y="292" width="240" height="58" rx="8" fill="#fff"/><rect x="830" y="292" width="200" height="58" rx="8" fill="#00678f" stroke="#c3d7e4" stroke-width="2"/><text class="lb" x="930" y="330" style="fill:#fff">pytest output</text><path class="aw" d="M822 250H600V258" marker-end="url(#ah54)"/><text class="lb" x="712" y="236">short paragraph</text></g></svg></div>

<!--
[src: general, .claude/skills/daily-workflow/SKILL.md]
An agent has its own context window. It runs the tests there and returns a short paragraph. The main window stays small.
-->

---

# Subagents

<div class="dg"><svg viewBox="0 -22 1100 422"><defs><marker id="ah55" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0L10 5L0 10z" fill="#009edb"/></marker></defs><rect class="nd" x="20" y="160" width="230" height="84" rx="10" fill="#fff"/><image href="assets/characters/robot.png" x="28" y="172" width="60" height="60"/><text x="98" y="211">Main agent</text><path d="M600 22V372" stroke="#8fb3c7" stroke-width="3" stroke-dasharray="8 8" fill="none"/><text class="lb" x="600" y="14">Start together</text><path class="aw" d="M250 202L312 82" marker-end="url(#ah55)"/><rect class="nd" x="320" y="40" width="230" height="84" rx="10" fill="#e9f2f8"/><image href="assets/characters/robot.png" x="328" y="52" width="60" height="60"/><text x="398" y="91">Tests</text><rect x="600" y="60" width="300" height="44" rx="8" fill="#00678f"/><text class="lb" x="750" y="90" style="fill:#fff">own window</text><rect x="908" y="60" width="74" height="44" rx="8" fill="#fff" stroke="#c3d7e4" stroke-width="2"/><text class="lb" x="945" y="90">result</text><path class="aw" d="M250 202L312 202" marker-end="url(#ah55)"/><rect class="nd" x="320" y="160" width="230" height="84" rx="10" fill="#e9f2f8"/><image href="assets/characters/robot.png" x="328" y="172" width="60" height="60"/><text x="398" y="211">Docs</text><rect x="600" y="180" width="400" height="44" rx="8" fill="#00678f"/><text class="lb" x="800" y="210" style="fill:#fff">own window</text><rect x="1008" y="180" width="74" height="44" rx="8" fill="#fff" stroke="#c3d7e4" stroke-width="2"/><text class="lb" x="1045" y="210">result</text><path class="aw" d="M250 202L312 322" marker-end="url(#ah55)"/><rect class="nd" x="320" y="280" width="230" height="84" rx="10" fill="#e9f2f8"/><image href="assets/characters/robot.png" x="328" y="292" width="60" height="60"/><text x="398" y="331">Review</text><rect x="600" y="300" width="230" height="44" rx="8" fill="#00678f"/><text class="lb" x="715" y="330" style="fill:#fff">own window</text><rect x="838" y="300" width="74" height="44" rx="8" fill="#fff" stroke="#c3d7e4" stroke-width="2"/><text class="lb" x="875" y="330">result</text><path class="aw" d="M600 392H1080" marker-end="url(#ah55)"/><text class="lb" x="1040" y="382">time</text></svg></div>

<!--
[src: general, .claude/skills/daily-workflow/SKILL.md]
The main agent hands out side tasks, and the subagents run in parallel. Each starts with a fresh context window, does one task and returns a short result. The main context stays small. In the daily workflow, many-file work runs as one subagent per file batch.
-->

---

# Inside an Agent

<div class="an"><img src="assets/characters/robot.png" alt="robot"><div class="bd"><div class="nm">pytest-agent</div><div class="rw"><b>Tools</b><span class="">Bash</span><span class="">Read</span><span class="">Grep</span><span class="off">Edit</span><span class="off">Write</span></div><div class="rw"><b>Model</b><span class="">haiku</span></div><div class="rw"><b>Returns</b><span class="">Pass or fail</span><span class="">Failing tests</span></div></div></div>

<!--
[src: general]
An example agent that runs the tests. It can run pytest and read files. It cannot edit or write, so it cannot change code to make a test pass. It runs on a small, cheap model and returns pass or fail with the failing tests. The long pytest output stays in its own window.
-->

---

# Where Knowledge Lives

<div class="pr"><div class="ph">What we know</div><div></div><div class="ph">Where it lives</div><div class="cd"><svg viewBox="0 0 64 64"><path d="M22 20L10 32l12 12M42 20l12 12-12 12M36 14L28 50"/></svg><span>Our stack, logs, traces</span></div><div class="ar"></div><div class="cd"><svg viewBox="0 0 64 64"><rect x="6" y="10" width="20" height="14" rx="2"/><rect x="38" y="10" width="20" height="14" rx="2"/><rect x="22" y="42" width="20" height="14" rx="2"/><path d="M26 17h12M34 14l4 3-4 3M48 24v8H40M32 32v10M29 38l3 4 3-4M16 24v8h10"/></svg><span>Pattern</span></div><div class="cd"><svg viewBox="0 0 64 64"><path d="M18 44a11 11 0 0 1 2-22 14 14 0 0 1 27 4 9 9 0 0 1 0 18z"/><path d="M32 56V34M24 41l8-8 8 8"/></svg><span>Our deploy</span></div><div class="ar"></div><div class="cd"><svg viewBox="0 0 64 64"><path d="M10 10h38a6 6 0 0 1 6 6v38H16a6 6 0 0 1-6-6zM10 48a6 6 0 0 1 6-6h38"/></svg><span>Skill</span></div><div class="cd"><svg viewBox="0 0 64 64"><path d="M24 8h16M27 8v18L12 52a4 4 0 0 0 4 6h32a4 4 0 0 0 4-6L37 26V8"/><path d="M20 42h24"/></svg><span>pytest, Sentry</span></div><div class="ar"></div><div class="cd"><svg viewBox="0 0 64 64"><path d="M40 8a14 14 0 0 0-13 19L8 46l10 10 19-19a14 14 0 0 0 19-13l-9 9-8-2-2-8 9-9a14 14 0 0 0-6-1z"/></svg><span>Tool</span></div></div>

<!--
[src: general, .claude/skills/architect/SKILL.md, .claude/patterns/MANIFEST.md]
This answers day one, no onboarding. Standards live in patterns: the stack, and how to write logs and traces. Procedures live in skills. Systems the agent can call are tools, such as pytest and Sentry. The agent reads them at the start of every session.
-->

---


<!-- header: '<div class="pb"><a href="#nav-s1"></a><a href="#nav-s2"></a><a href="#nav-s3"></a><a href="#nav-s4"></a><a href="#nav-s5"></a><a href="#nav-s6" class="on"></a><a href="#nav-s7"></a><a href="#nav-s8"></a><a href="#nav-s9"></a><a href="#nav-s10"></a><a href="#nav-s11"></a><a href="#nav-s12"></a></div><div class="hb">6. SPARC</div>' -->

<a id="nav-s6"></a>

<!-- _class: lead -->

# 6. SPARC

<!--
[src: .claude/skills/architect/SKILL.md]
SPARC is the design method in this workflow. It gives the agent the context it lacked in the story: four design phases, then a plan.
-->

---

<!-- _class: lead -->

<div class="adp"><div class="k">The material in this section is adapted from</div><div class="w">SPARC</div><div class="a">Ruv Cohen</div><div class="l"><a href="https://github.com/ruvnet/sparc" target="_blank" rel="noopener">github.com/ruvnet/sparc</a></div></div>

<!--
[src: general]
SPARC is the work of Ruv Cohen. This section follows his method.
-->

---

# Design Before Code

<div class="tl w5"><div class="bx"><div class="hd"><b>S</b>Specification</div><div class="pc"><svg viewBox="0 0 64 64"><path d="M16 6h22l10 10v42H16z"/><path d="M38 6v10h10M23 28h18M23 36h18M23 44h18M23 20h8"/></svg></div><div class="who"><i class="y"><img src="assets/characters/zelda.png" alt="zelda"></i><i class="y"><img src="assets/characters/robot.png" alt="robot"></i></div></div><div class="bx"><div class="hd"><b>A</b>Architecture</div><div class="pc"><svg viewBox="0 0 64 64"><rect x="6" y="10" width="20" height="14" rx="2"/><rect x="38" y="10" width="20" height="14" rx="2"/><rect x="22" y="42" width="20" height="14" rx="2"/><path d="M26 17h12M34 14l4 3-4 3M48 24v8H40M32 32v10M29 38l3 4 3-4M16 24v8h10"/></svg></div><div class="who"><i class="y"><img src="assets/characters/zelda.png" alt="zelda"></i><i class="y"><img src="assets/characters/robot.png" alt="robot"></i></div></div><div class="bx"><div class="hd"><b>P</b>Pseudocode</div><div class="pc"><svg viewBox="0 0 64 64"><path d="M10 14h6M24 14h30M10 28h6M24 28h22M10 42h6M24 42h30M10 56h6M24 56h14"/></svg></div><div class="who"><i class="y"><img src="assets/characters/zelda.png" alt="zelda"></i><i class="y"><img src="assets/characters/robot.png" alt="robot"></i></div></div><div class="bx"><div class="hd"><b>R</b>Refinement</div><div class="pc"><svg viewBox="0 0 64 64"><circle cx="27" cy="27" r="17"/><path d="M40 40l16 16M20 27l5 5 9-10"/></svg></div><div class="who"><i class="y"><img src="assets/characters/zelda.png" alt="zelda"></i><i class="y"><img src="assets/characters/robot.png" alt="robot"></i></div></div><div class="bx"><div class="hd"><b>C</b>Code</div><div class="pc"><svg viewBox="0 0 64 64"><path d="M22 20L10 32l12 12M42 20l12 12-12 12M36 14L28 50"/></svg></div><div class="who"><i></i><i class="y"><img src="assets/characters/robot.png" alt="robot"></i></div></div></div>

<p class="credit"><a href="https://github.com/ruvnet/sparc" target="_blank" rel="noopener">Adapted from Ruv Cohen</a></p>

<!--
[arc 2 · evaluation] [src: credit, .claude/skills/architect/SKILL.md]
The story cost rework because the agent guessed. SPARC puts four design phases before the code. The agent drafts each phase and the human approves it, then the agent codes. Credit Ruv Cohen for SPARC.
-->

---

<div class="stage">

<div class="pic"><svg viewBox="0 0 64 64"><path d="M16 6h22l10 10v42H16z"/><path d="M38 6v10h10M23 28h18M23 36h18M23 44h18M23 20h8"/></svg></div>

<div class="txt">

<div class="num">S</div>

# Specification

Requirements

Constraints

Acceptance criteria

</div>

</div>

<!--
[arc 2 · resolution] [src: .claude/skills/architect/SKILL.md, .claude/patterns/workflow/WORKFLOW-STATE-ARCHITECT-001.md]
Specification says what to build. This is where Auth0 and the user base get written down.
-->

---

<div class="stage r">

<div class="pic"><svg viewBox="0 0 64 64"><rect x="6" y="10" width="20" height="14" rx="2"/><rect x="38" y="10" width="20" height="14" rx="2"/><rect x="22" y="42" width="20" height="14" rx="2"/><path d="M26 17h12M34 14l4 3-4 3M48 24v8H40M32 32v10M29 38l3 4 3-4M16 24v8h10"/></svg></div>

<div class="txt">

<div class="num">A</div>

# Architecture

Components

Interfaces

Data flow

</div>

</div>

<!--
[arc 2 · resolution] [src: .claude/skills/architect/SKILL.md, .claude/patterns/workflow/WORKFLOW-STATE-ARCHITECT-001.md]
Architecture says how the parts fit. This is where FastAPI and React are named.
-->

---

<div class="stage">

<div class="pic"><svg viewBox="0 0 64 64"><path d="M10 14h6M24 14h30M10 28h6M24 28h22M10 42h6M24 42h30M10 56h6M24 56h14"/></svg></div>

<div class="txt">

<div class="num">P</div>

# Pseudocode

Logic in plain steps

No code yet

</div>

</div>

<!--
[arc 2 · resolution] [src: .claude/skills/architect/SKILL.md, .claude/patterns/workflow/WORKFLOW-STATE-ARCHITECT-001.md]
Pseudocode fixes the logic before any code exists.
-->

---

<div class="stage r">

<div class="pic"><svg viewBox="0 0 64 64"><circle cx="27" cy="27" r="17"/><path d="M40 40l16 16M20 27l5 5 9-10"/></svg></div>

<div class="txt">

<div class="num">R</div>

# Refinement

Edge cases

Risks

Quality

</div>

</div>

<!--
[arc 2 · resolution] [src: .claude/skills/architect/SKILL.md, .claude/patterns/workflow/WORKFLOW-STATE-ARCHITECT-001.md]
Refinement lists edge cases and risks. The output of the four phases is one design document.
-->

---

# The Plan

<div class="dg"><svg viewBox="0 0 1100 320"><defs><marker id="ah65" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0L10 5L0 10z" fill="#009edb"/></marker></defs><rect class="nd" x="30" y="50" width="230" height="110" rx="10" fill="#e9f2f8"/><svg class="pg" x="48" y="75" width="60" height="60" viewBox="0 0 64 64"><path d="M16 6h22l10 10v42H16z"/><path d="M38 6v10h10M23 28h18M23 36h18M23 44h18M23 20h8"/></svg><text x="130" y="114">Design</text><rect class="nd" x="420" y="50" width="230" height="110" rx="10" fill="#e9f2f8"/><svg class="pg" x="438" y="75" width="60" height="60" viewBox="0 0 64 64"><rect x="14" y="10" width="36" height="48" rx="3"/><path d="M24 10V6h16v4M20 26h6v6h-6zM30 29h14M20 40h6v6h-6zM30 43h14"/><path d="M21 29l2 2 3-4"/></svg><text x="520" y="114">Plan</text><path class="aw" d="M260 105H412" marker-end="url(#ah65)"/><rect class="nd" x="820" y="20" width="250" height="50" rx="8" fill="#fff"/><text x="945" y="53" text-anchor="middle">Phase 1</text><rect class="nd" x="820" y="82" width="250" height="50" rx="8" fill="#fff"/><text x="945" y="115" text-anchor="middle">Phase 2</text><rect class="nd" x="820" y="144" width="250" height="50" rx="8" fill="#fff"/><text x="945" y="177" text-anchor="middle">Phase 3</text><path class="aw" d="M650 105H812" marker-end="url(#ah65)"/><path class="aw" d="M535 160V232" marker-end="url(#ah65)"/><rect class="nd" x="215" y="240" width="200" height="64" rx="32" fill="#fff"/><svg class="pg" x="229" y="252" width="40" height="40" viewBox="0 0 64 64"><circle cx="32" cy="32" r="24"/><path d="M20 33l9 9 16-18"/></svg><text x="278" y="281">Format</text><rect class="nd" x="430" y="240" width="200" height="64" rx="32" fill="#fff"/><svg class="pg" x="444" y="252" width="40" height="40" viewBox="0 0 64 64"><circle cx="32" cy="32" r="24"/><path d="M20 33l9 9 16-18"/></svg><text x="493" y="281">Structure</text><rect class="nd" x="645" y="240" width="200" height="64" rx="32" fill="#fff"/><svg class="pg" x="659" y="252" width="40" height="40" viewBox="0 0 64 64"><circle cx="32" cy="32" r="24"/><path d="M20 33l9 9 16-18"/></svg><text x="708" y="281">Meaning</text></svg></div>

<!--
[arc 2 · resolution] [src: .claude/skills/impl-plan/SKILL.md]
The design hands off to an implementation plan, split into phases. Three validators check format, structure and meaning. Agents then build from the plan, not from guesses.
-->

---

# The Same Request, With SPARC

<div class="pr"><div class="ph">Before</div><div></div><div class="ph">With SPARC</div><div class="cd"><svg viewBox="0 0 64 64"><rect x="6" y="10" width="52" height="44" rx="3"/><path d="M6 20h52M16 32h32M16 42h20"/></svg><span>Own login</span></div><div class="ar"></div><div class="cd"><svg viewBox="0 0 64 64"><rect x="14" y="28" width="36" height="28" rx="3"/><path d="M22 28v-8a10 10 0 0 1 20 0v8M32 38v8"/></svg><span>Auth0, in the spec</span></div><div class="cd"><svg viewBox="0 0 64 64"><path d="M22 20L10 32l12 12M42 20l12 12-12 12M36 14L28 50"/></svg><span>Django</span></div><div class="ar"></div><div class="cd"><svg viewBox="0 0 64 64"><rect x="6" y="10" width="20" height="14" rx="2"/><rect x="38" y="10" width="20" height="14" rx="2"/><rect x="22" y="42" width="20" height="14" rx="2"/><path d="M26 17h12M34 14l4 3-4 3M48 24v8H40M32 32v10M29 38l3 4 3-4M16 24v8h10"/></svg><span>FastAPI + React, in the architecture</span></div><div class="cd"><svg viewBox="0 0 64 64"><path d="M8 46a24 24 0 1 1 48 0"/><path d="M32 46l12-16"/></svg><span>"Make it faster"</span></div><div class="ar"></div><div class="cd"><svg viewBox="0 0 64 64"><path d="M16 58V8M16 10h34l-8 10 8 10H16"/></svg><span>Acceptance criteria</span></div></div>

<!--
[arc 2 · resolution + coda] [src: .claude/skills/architect/SKILL.md]
Replay the story with a design first. Each guess from the comic now has an answer written down before the agent starts. This closes the story from section 3.
-->

---

<!-- header: '<div class="pb"><a href="#nav-s1"></a><a href="#nav-s2"></a><a href="#nav-s3"></a><a href="#nav-s4"></a><a href="#nav-s5"></a><a href="#nav-s6"></a><a href="#nav-s7" class="on"></a><a href="#nav-s8"></a><a href="#nav-s9"></a><a href="#nav-s10"></a><a href="#nav-s11"></a><a href="#nav-s12"></a></div><div class="hb">7. Feedback Loops</div>' -->

<a id="nav-s7"></a>

<!-- _class: lead -->

# 7. Feedback Loops

<!--
[arc 3 · abstract + orientation] [src: .claude/patterns/workflow/WORKFLOW-STATE-QUALITY-001.md]
This section shows two loops. The check loop catches faults in one session. The reflection loop keeps lessons for later sessions.
-->

---

<!-- _class: lead -->

<div class="adp"><div class="k">The material in this section is adapted from</div><div class="a">Dragan Spiridonov</div><div class="l"><a href="https://github.com/proffesor-for-testing" target="_blank" rel="noopener">github.com/proffesor-for-testing</a><br><a href="https://www.linkedin.com/in/dragan-spiridonov" target="_blank" rel="noopener">linkedin.com/in/dragan-spiridonov</a></div></div>

<!--
[src: general]
The ideas in this section build on the work of Dragan Spiridonov.
-->

---

# Agent Babysitting

<div class="tl fb"><div class="bx"><div class="hd"><b>1</b>Code A</div><div class="pc"><svg viewBox="0 0 64 64"><path d="M22 20L10 32l12 12M42 20l12 12-12 12M36 14L28 50"/></svg></div><div class="sr"><span class="unk">A</span></div><div class="who"><i></i><i class="y"><img src="assets/characters/robot.png" alt="robot"></i></div></div><div class="bx"><div class="hd"><b>2</b>Wrong</div><div class="pc"><svg viewBox="0 0 64 64"><circle cx="32" cy="32" r="24"/><path d="M22 22l20 20M42 22L22 42"/></svg></div><div class="sr"><span class="bad">A</span></div><div class="who"><i class="y"><img src="assets/characters/zelda.png" alt="zelda"></i><i></i></div></div><div class="bx"><div class="hd"><b>3</b>Fix A</div><div class="pc"><svg viewBox="0 0 64 64"><path d="M40 8a14 14 0 0 0-13 19L8 46l10 10 19-19a14 14 0 0 0 19-13l-9 9-8-2-2-8 9-9a14 14 0 0 0-6-1z"/></svg></div><div class="sr"><span class="unk">A</span></div><div class="who"><i></i><i class="y"><img src="assets/characters/robot.png" alt="robot"></i></div></div><div class="bx"><div class="hd"><b>4</b>Right</div><div class="pc"><svg viewBox="0 0 64 64"><circle cx="32" cy="32" r="24"/><path d="M20 33l9 9 16-18"/></svg></div><div class="sr"><span class="ok">A</span></div><div class="who"><i class="y"><img src="assets/characters/zelda.png" alt="zelda"></i><i></i></div></div><div class="bx"><div class="hd"><b>5</b>Code B</div><div class="pc"><svg viewBox="0 0 64 64"><path d="M22 20L10 32l12 12M42 20l12 12-12 12M36 14L28 50"/></svg></div><div class="sr"><span class="bad">A</span><span class="unk">B</span></div><div class="who"><i></i><i class="y"><img src="assets/characters/robot.png" alt="robot"></i></div></div><div class="bx"><div class="hd"><b>6</b>OK</div><div class="pc"><svg viewBox="0 0 64 64"><circle cx="32" cy="32" r="24"/><path d="M20 33l9 9 16-18"/></svg></div><div class="sr"><span class="bad">A</span><span class="ok">B</span></div><div class="who"><i class="y"><img src="assets/characters/zelda.png" alt="zelda"></i><i></i></div></div><div class="bx"><div class="hd"><b>7</b>Ship</div><div class="pc"><svg viewBox="0 0 64 64"><path d="M6 40h52l-8 14H14zM32 40V30"/><path d="M12 40V30h12v10M24 30V20h12v10M36 30h14v10"/><path d="M4 58c6 3 10 3 14 0s10-3 14 0 10 3 14 0 10-3 14 0"/></svg></div><div class="sr"><span class="bad">A</span><span class="ok">B</span></div><div class="who"><i></i><i class="y"><img src="assets/characters/robot.png" alt="robot"></i></div></div></div>

<!--
[arc 3 · complication + evaluation] [src: .claude/patterns/workflow/WORKFLOW-STATE-QUALITY-001.md]
Walk the seven steps. The agent codes A. The human says it is wrong. The agent fixes A and the human confirms. Then the agent builds B and breaks A without noticing. The human checks B, says OK, and the app ships with A broken. The human was in the loop three times and the fault still shipped.
-->

---

# Agent Feedback Loop

<div class="dg"><svg viewBox="0 0 1100 392"><defs><marker id="ah70" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0L10 5L0 10z" fill="#009edb"/></marker></defs><rect class="nd" x="30" y="30" width="220" height="110" rx="10" fill="#e9f2f8"/><svg class="pg" x="48" y="55" width="60" height="60" viewBox="0 0 64 64"><path d="M18 58V16M30 58V16M18 58h12M18 26l12-10M18 40l12-10M18 50l12-10M12 16h46M14 16l-4 8h8M50 16v18M46 34h8v6h-8z"/></svg><text x="130" y="94">Build</text><rect class="nd" x="400" y="30" width="220" height="110" rx="10" fill="#e9f2f8"/><svg class="pg" x="418" y="55" width="60" height="60" viewBox="0 0 64 64"><circle cx="32" cy="32" r="24"/><path d="M20 33l9 9 16-18"/></svg><text x="500" y="94">Check</text><rect class="nd" x="850" y="30" width="220" height="110" rx="10" fill="#e9f2f8"/><svg class="pg" x="868" y="55" width="60" height="60" viewBox="0 0 64 64"><path d="M6 40h52l-8 14H14zM32 40V30"/><path d="M12 40V30h12v10M24 30V20h12v10M36 30h14v10"/><path d="M4 58c6 3 10 3 14 0s10-3 14 0 10 3 14 0 10-3 14 0"/></svg><text x="950" y="94">Commit</text><rect class="nd" x="400" y="250" width="220" height="110" rx="10" fill="#e9f2f8"/><svg class="pg" x="418" y="275" width="60" height="60" viewBox="0 0 64 64"><path d="M40 8a14 14 0 0 0-13 19L8 46l10 10 19-19a14 14 0 0 0 19-13l-9 9-8-2-2-8 9-9a14 14 0 0 0-6-1z"/></svg><text x="500" y="314">Fix</text><rect class="nd" x="850" y="250" width="220" height="110" rx="10" fill="#fff"/><image href="assets/characters/zelda.png" x="864" y="267" width="76" height="76"/><text x="950" y="314">Human</text><path class="aw" d="M250 85H392" marker-end="url(#ah70)"/><path class="aw" d="M620 85H842" marker-end="url(#ah70)"/><text class="lb" x="731" y="70">pass</text><path class="aw" d="M460 140V242" marker-end="url(#ah70)"/><text class="lb" x="416" y="205">fail</text><path class="aw" d="M560 250V148" marker-end="url(#ah70)"/><text class="lb" x="612" y="205">retry</text><path class="aw" d="M620 305H842" marker-end="url(#ah70)"/><text class="lb" x="731" y="290">after 3 tries</text></svg></div>

<!--
[arc 3 · resolution] [src: .claude/patterns/workflow/WORKFLOW-STATE-QUALITY-001.md, .claude/patterns/workflow/WORKFLOW-STATE-RETRY-001.md, .claude/agents/daily-workflow/quality-agent.md]
A quality agent runs the checks and reports exact failures. Each failure goes to a fix, then the checks run again. After three failed tries the human decides. Only a full pass reaches commit.
-->

---

# With a Feedback Loop

<div class="tl fb"><div class="bx"><div class="hd"><b>1</b>Code A</div><div class="pc"><svg viewBox="0 0 64 64"><path d="M22 20L10 32l12 12M42 20l12 12-12 12M36 14L28 50"/></svg></div><div class="sr"><span class="unk">A</span></div><div class="who"><i></i><i class="y"><img src="assets/characters/robot.png" alt="robot"></i></div></div><div class="bx"><div class="hd"><b>2</b>Wrong</div><div class="pc"><svg viewBox="0 0 64 64"><circle cx="32" cy="32" r="24"/><path d="M22 22l20 20M42 22L22 42"/></svg></div><div class="sr"><span class="bad">A</span></div><div class="who"><i class="y"><img src="assets/characters/zelda.png" alt="zelda"></i><i></i></div></div><div class="bx"><div class="hd"><b>3</b>Test, fix A</div><div class="pc"><svg viewBox="0 0 64 64"><path d="M40 8a14 14 0 0 0-13 19L8 46l10 10 19-19a14 14 0 0 0 19-13l-9 9-8-2-2-8 9-9a14 14 0 0 0-6-1z"/></svg></div><div class="sr"><span class="ok">Test</span><span class="ok">A</span></div><div class="who"><i></i><i class="y"><img src="assets/characters/robot.png" alt="robot"></i></div></div><div class="bx"><div class="hd"><b>4</b>Code B</div><div class="pc"><svg viewBox="0 0 64 64"><path d="M22 20L10 32l12 12M42 20l12 12-12 12M36 14L28 50"/></svg></div><div class="sr"><span class="bad">A</span><span class="unk">B</span></div><div class="who"><i></i><i class="y"><img src="assets/characters/robot.png" alt="robot"></i></div></div><div class="bx"><div class="hd"><b>5</b>Test fails</div><div class="pc"><svg viewBox="0 0 64 64"><path d="M24 8h16M27 8v18L12 52a4 4 0 0 0 4 6h32a4 4 0 0 0 4-6L37 26V8"/><path d="M20 42h24"/></svg></div><div class="sr"><span class="bad">A</span><span class="ok">B</span></div><div class="who"><i></i><i class="y"><img src="assets/characters/robot.png" alt="robot"></i></div></div><div class="bx"><div class="hd"><b>6</b>Fix A</div><div class="pc"><svg viewBox="0 0 64 64"><path d="M40 8a14 14 0 0 0-13 19L8 46l10 10 19-19a14 14 0 0 0 19-13l-9 9-8-2-2-8 9-9a14 14 0 0 0-6-1z"/></svg></div><div class="sr"><span class="ok">A</span><span class="ok">B</span></div><div class="who"><i></i><i class="y"><img src="assets/characters/robot.png" alt="robot"></i></div></div><div class="bx"><div class="hd"><b>7</b>OK, ship</div><div class="pc"><svg viewBox="0 0 64 64"><path d="M6 40h52l-8 14H14zM32 40V30"/><path d="M12 40V30h12v10M24 30V20h12v10M36 30h14v10"/><path d="M4 58c6 3 10 3 14 0s10-3 14 0 10 3 14 0 10-3 14 0"/></svg></div><div class="sr"><span class="ok">A</span><span class="ok">B</span></div><div class="who"><i class="y"><img src="assets/characters/zelda.png" alt="zelda"></i><i class="y"><img src="assets/characters/robot.png" alt="robot"></i></div></div></div>
<div class="brk"><div class="rm"><svg viewBox="0 0 700 118"><rect x="1" y="1" width="698" height="116" rx="12"/><path d="M12 100H688"/><rect x="40" y="18" width="92" height="54" rx="3"/><path d="M86 18V72M40 45H132"/><circle cx="196" cy="34" r="15"/><path d="M196 24V34L203 38"/><path d="M158 100l-5-22h26l-5 22M166 78c-8-14-16-18-22-18M166 78c0-18 4-26 10-32M166 78c8-12 16-14 22-14"/><rect x="262" y="50" width="176" height="34" rx="10"/><rect x="252" y="78" width="196" height="16" rx="7"/><path d="M266 94V100M434 94V100"/><image href="assets/characters/zelda-tea.png" x="304" y="4" width="92" height="92"/><path d="M474 74H556M482 74V100M548 74V100"/><path d="M496 74V62a12 10 0 0 1 28 0V74M524 60l12-6M496 62a7 7 0 0 1-8-2M506 50h8"/><path d="M534 74v-8h12v8M538 60c-2-3 2-4 0-7M543 60c-2-3 2-4 0-7"/><rect x="604" y="26" width="62" height="74" rx="3"/><path d="M604 50H666M604 76H666M612 50V34M619 50V32M627 50V36M646 76V58M653 76V60M612 100V84M620 100V86"/><path d="M580 1V20M568 34l6-14h12l6 14z"/></svg></div></div>

<!--
[arc 3 · resolution] [src: .claude/patterns/workflow/WORKFLOW-STATE-QUALITY-001.md]
When the human says A is wrong, the agent writes a unit test first and then fixes A. Building B breaks A again, but now the test fails and the agent fixes A without the human, who is in the break room with tea. The human steps in twice. The app ships with A and B working.
-->

---

<!-- header: '<div class="pb"><a href="#nav-s1"></a><a href="#nav-s2"></a><a href="#nav-s3"></a><a href="#nav-s4"></a><a href="#nav-s5"></a><a href="#nav-s6"></a><a href="#nav-s7"></a><a href="#nav-s8" class="on"></a><a href="#nav-s9"></a><a href="#nav-s10"></a><a href="#nav-s11"></a><a href="#nav-s12"></a></div><div class="hb">8. Agentic Factory</div>' -->

<a id="nav-s8"></a>

<!-- _class: lead -->

# 8. Agentic Factory

<!--
[src: general]
This section puts the parts together. One prompt runs through the whole factory, and then the factory learns from each session.
-->

---

# Agentic Factory

<div class="dg" style="margin:-22px -58px 0"><svg viewBox="0 0 1240 524"><defs><marker id="ar75" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0L10 5L0 10z" fill="#c0392b"/></marker><marker id="ag75" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0L10 5L0 10z" fill="#6f93a8"/></marker></defs><rect class="nd" x="4" y="90" width="150" height="56" rx="12" fill="#fff"/><text class="mono" x="79" y="114" text-anchor="middle" style="font-size:15px">continue with</text><text class="mono" x="79" y="135" text-anchor="middle" style="font-size:15px">phase 3</text><image href="assets/characters/zelda.png" x="22" y="158" width="110" height="110"/><rect x="170" y="6" width="1064" height="510" rx="16" fill="none" stroke="#8fb3c7" stroke-width="3" stroke-dasharray="10 8"/><svg class="pg" x="186" y="14" width="30" height="30" viewBox="0 0 64 64"><circle cx="12" cy="32" r="7"/><circle cx="32" cy="32" r="7"/><circle cx="52" cy="32" r="7"/><path d="M19 32h6M39 32h6"/></svg><text x="224" y="35" text-anchor="start" style="font-size:15px;font-weight:800;fill:#445b6b">WORKFLOW</text><path class="aw" d="M132 213H154V125H196"/><rect class="nd" x="196" y="96" width="170" height="58" rx="10" fill="#e9f2f8"/><svg class="pg" x="206" y="107" width="36" height="36" viewBox="0 0 64 64"><circle cx="32" cy="32" r="22"/><circle cx="32" cy="32" r="8"/></svg><text x="254" y="118" text-anchor="start" style="font-size:13px;font-weight:800;fill:#445b6b">STATE</text><text x="254" y="141" text-anchor="start" style="font-size:19px;font-weight:700;fill:#0b3447">implement</text><path class="aw" d="M366 125H430"/><rect class="nd" x="430" y="96" width="180" height="58" rx="10" fill="#cfe6f2"/><svg class="pg" x="440" y="107" width="36" height="36" viewBox="0 0 64 64"><path d="M10 10h38a6 6 0 0 1 6 6v38H16a6 6 0 0 1-6-6zM10 48a6 6 0 0 1 6-6h38"/></svg><text x="488" y="118" text-anchor="start" style="font-size:13px;font-weight:800;fill:#00678f">SKILL</text><text x="488" y="141" text-anchor="start" style="font-size:19px;font-weight:700;fill:#0b3447">next-task</text><path class="aw" d="M610 125H690"/><rect x="430" y="34" width="180" height="36" rx="18" fill="#fbfdff" stroke="#6f93a8" stroke-width="2" stroke-dasharray="5 4"/><svg class="pg" x="440" y="41" width="22" height="22" viewBox="0 0 64 64"><rect x="12" y="10" width="40" height="48" rx="4"/><rect x="24" y="5" width="16" height="10" rx="2"/><path d="M20 26l3 3 5-6M34 27h12M20 40l3 3 5-6M34 41h12"/></svg><text x="470" y="58" text-anchor="start" style="font-size:16px;font-weight:700;fill:#445b6b">Plan: phase 3</text><path d="M520 70V90" fill="none" stroke="#6f93a8" stroke-width="2.5" marker-end="url(#ag75)"/><rect x="690" y="96" width="270" height="58" rx="10" fill="#00678f"/><text x="825" y="118" text-anchor="middle" style="font-size:13px;font-weight:800;fill:#cfe6f2">STEP</text><text x="825" y="141" text-anchor="middle" style="font-size:19px;font-weight:700;fill:#fff">Add dark theme button</text><path class="aw" d="M960 125H1124V156"/><rect class="nd" x="1034" y="156" width="180" height="58" rx="10" fill="#cfe6f2"/><svg class="pg" x="1044" y="167" width="36" height="36" viewBox="0 0 64 64"><path d="M10 10h38a6 6 0 0 1 6 6v38H16a6 6 0 0 1-6-6zM10 48a6 6 0 0 1 6-6h38"/></svg><text x="1092" y="178" text-anchor="start" style="font-size:13px;font-weight:800;fill:#00678f">SKILL</text><text x="1092" y="201" text-anchor="start" style="font-size:19px;font-weight:700;fill:#0b3447">add-feature</text><path class="aw" d="M1124 214V316"/><rect class="nd" x="958" y="316" width="180" height="58" rx="10" fill="#fff"/><image href="assets/characters/robot.png" x="964" y="323" width="44" height="44"/><text x="1016" y="338" text-anchor="start" style="font-size:13px;font-weight:800;fill:#009edb">AGENT</text><text x="1016" y="361" text-anchor="start" style="font-size:19px;font-weight:700;fill:#0b3447">code-agent</text><path class="aw" d="M958 345H893"/><rect class="nd" x="708" y="316" width="185" height="58" rx="10" fill="#fff"/><image href="assets/characters/robot.png" x="714" y="323" width="44" height="44"/><text x="766" y="338" text-anchor="start" style="font-size:13px;font-weight:800;fill:#009edb">AGENT</text><text x="766" y="361" text-anchor="start" style="font-size:19px;font-weight:700;fill:#0b3447">verify-agent</text><rect x="980" y="250" width="128" height="36" rx="18" fill="#fbfdff" stroke="#6f93a8" stroke-width="2" stroke-dasharray="5 4"/><svg class="pg" x="990" y="257" width="22" height="22" viewBox="0 0 64 64"><path d="M16 6h22l10 10v42H16z"/><path d="M38 6v10h10M23 28h18M23 36h18M23 44h18"/></svg><text x="1020" y="274" text-anchor="start" style="font-size:16px;font-weight:700;fill:#445b6b">Template</text><path d="M1044 286V310" fill="none" stroke="#6f93a8" stroke-width="2.5" marker-end="url(#ag75)"/><rect x="848" y="250" width="120" height="36" rx="18" fill="#fbfdff" stroke="#6f93a8" stroke-width="2" stroke-dasharray="5 4"/><svg class="pg" x="858" y="257" width="22" height="22" viewBox="0 0 64 64"><rect x="6" y="10" width="20" height="14" rx="2"/><rect x="38" y="10" width="20" height="14" rx="2"/><rect x="22" y="42" width="20" height="14" rx="2"/><path d="M26 17h12M48 24v8H40M32 32v10M16 24v8h10"/></svg><text x="888" y="274" text-anchor="start" style="font-size:16px;font-weight:700;fill:#445b6b">Pattern</text><path d="M961 286V310" fill="none" stroke="#6f93a8" stroke-width="2.5" marker-end="url(#ag75)"/><path d="M860 286V310" fill="none" stroke="#6f93a8" stroke-width="2.5" marker-end="url(#ag75)"/><path d="M800 374V398H1018V382" fill="none" stroke="#c0392b" stroke-width="3" stroke-dasharray="7 6" marker-end="url(#ar75)"/><text x="909" y="416" text-anchor="middle" style="font-size:15px;font-weight:700;fill:#c0392b">fix</text><path class="aw" d="M708 345H673"/><path class="aw" d="M673 345L629 311"/><path class="aw" d="M673 345L629 379"/><rect class="nd" x="429" y="282" width="200" height="58" rx="10" fill="#fff"/><image href="assets/characters/robot.png" x="435" y="289" width="44" height="44"/><text x="487" y="304" text-anchor="start" style="font-size:13px;font-weight:800;fill:#009edb">AGENT</text><text x="487" y="327" text-anchor="start" style="font-size:19px;font-weight:700;fill:#0b3447">test-front</text><rect class="nd" x="429" y="350" width="200" height="58" rx="10" fill="#fff"/><image href="assets/characters/robot.png" x="435" y="357" width="44" height="44"/><text x="487" y="372" text-anchor="start" style="font-size:13px;font-weight:800;fill:#009edb">AGENT</text><text x="487" y="395" text-anchor="start" style="font-size:19px;font-weight:700;fill:#0b3447">test-back</text><path class="aw" d="M429 311L385 345"/><path class="aw" d="M429 379L385 345"/><path d="M393 354V428H1068V382" fill="none" stroke="#c0392b" stroke-width="3" stroke-dasharray="7 6" marker-end="url(#ar75)"/><text x="760" y="446" text-anchor="middle" style="font-size:15px;font-weight:700;fill:#c0392b">tests fail</text><circle cx="673" cy="345" r="9" fill="#009edb"/><circle cx="385" cy="345" r="9" fill="#009edb"/><path class="aw" d="M385 345H350"/><rect class="nd" x="190" y="316" width="160" height="58" rx="10" fill="#cfe6f2"/><svg class="pg" x="200" y="327" width="36" height="36" viewBox="0 0 64 64"><path d="M10 10h38a6 6 0 0 1 6 6v38H16a6 6 0 0 1-6-6zM10 48a6 6 0 0 1 6-6h38"/></svg><text x="248" y="338" text-anchor="start" style="font-size:13px;font-weight:800;fill:#00678f">SKILL</text><text x="248" y="361" text-anchor="start" style="font-size:19px;font-weight:700;fill:#0b3447">commit</text><path class="aw" d="M270 374V440"/><rect class="nd" x="190" y="440" width="185" height="58" rx="10" fill="#fff"/><image href="assets/characters/robot.png" x="196" y="447" width="44" height="44"/><text x="248" y="462" text-anchor="start" style="font-size:13px;font-weight:800;fill:#009edb">AGENT</text><text x="248" y="485" text-anchor="start" style="font-size:19px;font-weight:700;fill:#0b3447">git-agent</text><rect x="430" y="451" width="128" height="36" rx="18" fill="#fbfdff" stroke="#6f93a8" stroke-width="2" stroke-dasharray="5 4"/><svg class="pg" x="440" y="458" width="22" height="22" viewBox="0 0 64 64"><path d="M40 8a14 14 0 0 0-13 19L8 46l10 10 19-19a14 14 0 0 0 19-13l-9 9-8-2-2-8 9-9a14 14 0 0 0-6-1z"/></svg><text x="470" y="475" text-anchor="start" style="font-size:16px;font-weight:700;fill:#445b6b">Tool: git</text><path d="M430 469H381" fill="none" stroke="#6f93a8" stroke-width="2.5" marker-end="url(#ag75)"/><path class="aw" d="M190 345H77V270"/><text x="128" y="366" text-anchor="middle" style="font-size:15px;font-weight:700;fill:#445b6b">done</text><circle class="bub bubB" r="11" style="offset-path:path(&quot;M673 345 L629 311 L529 311 L429 311 L385 345&quot;)"/><circle class="bub bubA" r="11" style="offset-path:path(&quot;M132 213 L154 213 L154 125 L1124 125 L1124 345 L1048 345 L800 345 L800 398 L1018 398 L1018 345 L800 345 L800 398 L1018 398 L1018 345 L800 345 L673 345 L629 379 L529 379 L429 379 L385 345 L393 360 L393 428 L1068 428 L1068 345 L800 345 L673 345 L629 379 L529 379 L429 379 L385 345 L270 345 L270 469 L494 469 L270 469 L270 345 L77 345 L77 276&quot;)"/></svg></div>

<!--
[src: general, .claude/skills/daily-workflow/SKILL.md, .claude/patterns/MANIFEST.md]
One prompt: continue with phase 3. The workflow state calls a skill, which reads the plan and picks the step. A skill launches the code agent, which uses a template and a pattern. The verify and test agents send work back until it passes. The tests join. The commit skill calls the git agent, and control returns.
-->
---

# The Reflection Loop

<div class="dg"><svg viewBox="0 0 1100 360"><defs><marker id="ah71" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0L10 5L0 10z" fill="#009edb"/></marker></defs><rect class="nd" x="0" y="110" width="200" height="80" rx="10" fill="#e9f2f8"/><svg class="pg" x="14" y="126" width="48" height="48" viewBox="0 0 64 64"><path d="M8 10h48v32H30L18 54V42H8z"/><path d="M18 22h28M18 31h18"/></svg><text x="76" y="159">Session</text><path class="aw" d="M200 150H232" marker-end="url(#ah71)"/><rect class="nd" x="240" y="110" width="180" height="80" rx="10" fill="#e9f2f8"/><svg class="pg" x="254" y="126" width="48" height="48" viewBox="0 0 64 64"><path d="M32 8a16 16 0 0 0-9 29c2 2 3 4 3 7h12c0-3 1-5 3-7A16 16 0 0 0 32 8z"/><path d="M26 50h12M28 56h8"/></svg><text x="316" y="159">Lesson</text><path class="aw" d="M420 150H452" marker-end="url(#ah71)"/><rect class="nd" x="460" y="110" width="170" height="80" rx="10" fill="#fff"/><image href="assets/characters/robot.png" x="468" y="120" width="60" height="60"/><text x="536" y="159">Agent</text><path class="aw" d="M630 150H672"/><path class="aw" d="M672 150L712 68"/><path class="aw" d="M672 150H712"/><path class="aw" d="M672 150L712 232"/><rect class="nd" x="712" y="36" width="216" height="64" rx="10" fill="#e9f2f8"/><svg class="pg" x="726" y="44" width="48" height="48" viewBox="0 0 64 64"><rect x="6" y="10" width="20" height="14" rx="2"/><rect x="38" y="10" width="20" height="14" rx="2"/><rect x="22" y="42" width="20" height="14" rx="2"/><path d="M26 17h12M48 24v8H40M32 32v10M16 24v8h10"/></svg><text x="788" y="77">Patterns</text><rect class="nd" x="712" y="118" width="216" height="64" rx="10" fill="#e9f2f8"/><svg class="pg" x="726" y="126" width="48" height="48" viewBox="0 0 64 64"><path d="M16 6h22l10 10v42H16z"/><path d="M38 6v10h10M23 28h18M23 36h18M23 44h18"/></svg><text x="788" y="159">Templates</text><rect class="nd" x="712" y="200" width="216" height="64" rx="10" fill="#e9f2f8"/><svg class="pg" x="726" y="208" width="48" height="48" viewBox="0 0 64 64"><path d="M10 10h38a6 6 0 0 1 6 6v38H16a6 6 0 0 1-6-6zM10 48a6 6 0 0 1 6-6h38"/></svg><text x="788" y="241">Skills</text><path class="aw" d="M928 68L968 150"/><path class="aw" d="M928 150H968"/><path class="aw" d="M928 232L968 150"/><path class="aw" d="M968 150H1040V340H100V198" marker-end="url(#ah71)"/><circle cx="672" cy="150" r="9" fill="#009edb"/><circle cx="968" cy="150" r="9" fill="#009edb"/><text class="lb" x="575" y="326">Next session</text></svg></div>

<!--
[arc 3 · resolution + coda] [src: .claude/patterns/workflow/WORKFLOW-STATE-REFLECT-001.md, .claude/agents/daily-workflow/reflect-agent.md, .claude/patterns/MANIFEST.md]
Reflection is a dialogue with the human. Once the lesson is agreed, reflect-agent writes it into the pattern, template or skill that owns the topic. The next session starts with all three updated. This closes the arc.
-->

---

<!-- header: '<div class="pb"><a href="#nav-s1"></a><a href="#nav-s2"></a><a href="#nav-s3"></a><a href="#nav-s4"></a><a href="#nav-s5"></a><a href="#nav-s6"></a><a href="#nav-s7"></a><a href="#nav-s8"></a><a href="#nav-s9" class="on"></a><a href="#nav-s10"></a><a href="#nav-s11"></a><a href="#nav-s12"></a></div><div class="hb">9. Tower</div>' -->

<a id="nav-s9"></a>

<!-- _class: lead -->

# 9. Tower

<!--
[arc 4 · abstract + orientation] [src: user, .claude/skills/tower-protocol/SKILL.md]
Stage 7 in the ladder is ten or more agents, hand-managed. The tower is a way to coordinate many agents without managing each by hand.
-->

---

# One Agent, Full Context

<div class="dg"><svg viewBox="0 0 1100 416"><defs><marker id="ah73" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0L10 5L0 10z" fill="#009edb"/></marker></defs><rect class="nd" x="30" y="110" width="280" height="110" rx="10" fill="#fff"/><image href="assets/characters/robot.png" x="44" y="127" width="76" height="76"/><text x="130" y="174">One agent</text><rect class="nd" x="30" y="236" width="280" height="26" rx="6" fill="#fff"/><rect x="30" y="236" width="270" height="26" rx="6" fill="#00678f"/><text class="lb" x="170" y="296">Window full</text><path class="aw" d="M350 165H470" marker-end="url(#ah73)"/><rect class="nd" x="790" y="10" width="280" height="84" rx="10" fill="#e9f2f8"/><image href="assets/characters/robot.png" x="804" y="16" width="72" height="72"/><text x="890" y="61">Worker</text><rect class="nd" x="790" y="100" width="280" height="22" rx="6" fill="#fff"/><rect x="790" y="100" width="60" height="22" rx="6" fill="#8fc7e0"/><rect class="nd" x="790" y="135" width="280" height="84" rx="10" fill="#e9f2f8"/><image href="assets/characters/robot.png" x="804" y="141" width="72" height="72"/><text x="890" y="186">Worker</text><rect class="nd" x="790" y="225" width="280" height="22" rx="6" fill="#fff"/><rect x="790" y="225" width="60" height="22" rx="6" fill="#8fc7e0"/><rect class="nd" x="790" y="260" width="280" height="84" rx="10" fill="#e9f2f8"/><image href="assets/characters/robot.png" x="804" y="266" width="72" height="72"/><text x="890" y="311">Worker</text><rect class="nd" x="790" y="350" width="280" height="22" rx="6" fill="#fff"/><rect x="790" y="350" width="60" height="22" rx="6" fill="#8fc7e0"/><rect class="nd" x="500" y="110" width="250" height="110" rx="10" fill="#fff"/><svg class="pg" x="518" y="135" width="60" height="60" viewBox="0 0 64 64"><path d="M24 58l4-30h8l4 30M18 58h28M20 28h24l4-12H16zM32 16V6M26 6h12M27 40h10M26 49h12"/></svg><text x="600" y="174">Tower</text><path class="aw" d="M750 150L782 70" marker-end="url(#ah73)"/><path class="aw" d="M750 165H782" marker-end="url(#ah73)"/><path class="aw" d="M750 180L782 300" marker-end="url(#ah73)"/><text class="lb" x="930" y="404">Fresh window each</text></svg></div>

<!--
[arc 4 · complication + evaluation] [src: .claude/skills/tower-protocol/SKILL.md, .claude/patterns/workflow/WORKFLOW-TYPE-COORD-001.md]
A single agent doing everything runs out of room: the window fills and compaction drops detail. The coordinator pattern gives each unit of work to a worker with a fresh context.
-->

---

# Three Roles

<div class="tl w3"><div class="bx"><div class="hd">tavuk</div><div class="pc"><svg viewBox="0 0 64 64"><path d="M24 58l4-30h8l4 30M18 58h28M20 28h24l4-12H16zM32 16V6M26 6h12M27 40h10M26 49h12"/></svg></div><div class="ds">Coordinator</div></div><div class="bx"><div class="hd">gatto</div><div class="pc"><svg viewBox="0 0 64 64"><rect x="12" y="12" width="40" height="28" rx="3"/><path d="M4 50h56l-6-10H10z"/></svg></div><div class="ds">Local worker</div></div><div class="bx"><div class="hd">toro</div><div class="pc"><svg viewBox="0 0 64 64"><rect x="10" y="8" width="44" height="14" rx="2"/><rect x="10" y="26" width="44" height="14" rx="2"/><rect x="10" y="44" width="44" height="14" rx="2"/><path d="M18 15h2M18 33h2M18 51h2"/></svg></div><div class="ds">Remote worker</div></div></div>

<!--
[arc 4 · resolution] [src: .claude/skills/tower-protocol/SKILL.md, .claude/patterns/workflow/WORKFLOW-TYPE-COORD-001.md, .claude/patterns/workflow/WORKFLOW-TYPE-WORKER-001.md]
Tavuk, gatto and toro are Turkish and Italian words for chicken, cat and bull. The tavuk coordinates on the main tree: it prepares prompts, lands work and retires workers, and does no implementation itself. A gatto works in its own worktree on the same host. A toro works on another machine.
-->

---

# Tower Verbs

<div class="vb"><div class="v on"><b>ASSIGN</b><span>Work</span></div><div class="v "><b>REPORT</b><span>Findings</span></div><div class="v "><b>ROGER</b><span>Approval</span></div><div class="v "><b>WILCO</b><span>Will do</span></div><div class="v "><b>STANDBY</b><span>Hold</span></div><div class="v "><b>UNABLE</b><span>Refusal</span></div><div class="v "><b>SAY-AGAIN</b><span>Repeat</span></div><div class="v off"><b>MAYDAY</b><span>Never used</span></div></div>

<!--
[arc 4 · resolution] [src: .claude/skills/tower-protocol/SKILL.md, .claude/skills/tower-send/SKILL.md, .claude/skills/tower-check/SKILL.md, .claude/skills/tower-watch/SKILL.md]
The tower has eight verbs and the set is closed. Only ASSIGN gives work. Every other verb informs. MAYDAY is never used.
-->

---

# Assign, Report, Acknowledge

<div class="dg"><svg viewBox="0 0 1100 380"><defs><marker id="ah76" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0L10 5L0 10z" fill="#009edb"/></marker></defs><rect class="nd" x="30" y="10" width="280" height="100" rx="10" fill="#e9f2f8"/><svg class="pg" x="48" y="30" width="60" height="60" viewBox="0 0 64 64"><path d="M24 58l4-30h8l4 30M18 58h28M20 28h24l4-12H16zM32 16V6M26 6h12M27 40h10M26 49h12"/></svg><text x="130" y="69">tavuk</text><rect class="nd" x="790" y="10" width="280" height="100" rx="10" fill="#fff"/><image href="assets/characters/robot.png" x="804" y="22" width="76" height="76"/><text x="890" y="69">gatto</text><path d="M170 110V370M930 110V370" stroke="#c3d7e4" stroke-width="3" stroke-dasharray="8 8" fill="none"/><path class="aw" d="M170 170H922" marker-end="url(#ah76)"/><text class="lb" x="550" y="156">ASSIGN</text><path class="aw" d="M930 250H178" marker-end="url(#ah76)"/><text class="lb" x="550" y="236">REPORT</text><path class="aw" d="M170 330H922" marker-end="url(#ah76)"/><text class="lb" x="550" y="316">ROGER</text></svg></div>

<!--
[arc 4 · resolution + coda] [src: user, .claude/skills/tower-protocol/SKILL.md, .claude/patterns/workflow/WORKFLOW-COORD-OPS-001.md]
The tavuk assigns a unit. The worker reports. The tavuk acknowledges the report, and the receiver acknowledges every message. Stage 8 is building your own orchestrator, and this flow is one.
-->

---

<!-- header: '<div class="pb"><a href="#nav-s1"></a><a href="#nav-s2"></a><a href="#nav-s3"></a><a href="#nav-s4"></a><a href="#nav-s5"></a><a href="#nav-s6"></a><a href="#nav-s7"></a><a href="#nav-s8"></a><a href="#nav-s9"></a><a href="#nav-s10" class="on"></a><a href="#nav-s11"></a><a href="#nav-s12"></a></div><div class="hb">10. More Widgets</div>' -->

<a id="nav-s10"></a>

<!-- _class: lead optional -->

# 10. More Widgets

Optional section.

<!--
[src: general]
This section is optional. It covers three more parts you will meet: MCP, hooks and mods. Skip it when time is short.
-->

---

# MCP

<div class="dg"><svg viewBox="0 0 1100 330"><defs><marker id="ahw1" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0L10 5L0 10z" fill="#009edb"/></marker></defs><rect class="nd" x="40" y="120" width="220" height="90" rx="10" fill="#fff"/><image href="assets/characters/robot.png" x="48" y="133" width="64" height="64"/><text x="122" y="174">Agent</text><path class="aw" d="M260 165H392" marker-end="url(#ahw1)"/><rect class="nd" x="400" y="120" width="240" height="90" rx="10" fill="#e9f2f8"/><svg class="pg" x="414" y="140" width="50" height="50" viewBox="0 0 64 64"><path d="M22 6v14M42 6v14M14 20h36v10a18 18 0 0 1-36 0zM32 48v12"/></svg><text x="482" y="174">MCP</text><path class="aw" d="M640 165L772 62" marker-end="url(#ahw1)"/><path class="aw" d="M640 165H772" marker-end="url(#ahw1)"/><path class="aw" d="M640 165L772 268" marker-end="url(#ahw1)"/><rect class="nd" x="780" y="20" width="260" height="84" rx="10" fill="#e9f2f8"/><svg class="pg" x="794" y="37" width="50" height="50" viewBox="0 0 64 64"><path d="M40 8a14 14 0 0 0-13 19L8 46l10 10 19-19a14 14 0 0 0 19-13l-9 9-8-2-2-8 9-9a14 14 0 0 0-6-1z"/></svg><text x="862" y="71">Tools</text><rect class="nd" x="780" y="123" width="260" height="84" rx="10" fill="#e9f2f8"/><svg class="pg" x="794" y="140" width="50" height="50" viewBox="0 0 64 64"><ellipse cx="32" cy="14" rx="20" ry="7"/><path d="M12 14v36c0 4 9 7 20 7s20-3 20-7V14M12 32c0 4 9 7 20 7s20-3 20-7"/></svg><text x="862" y="174">Data</text><rect class="nd" x="780" y="226" width="260" height="84" rx="10" fill="#e9f2f8"/><svg class="pg" x="794" y="243" width="50" height="50" viewBox="0 0 64 64"><path d="M18 46a11 11 0 0 1 2-22 14 14 0 0 1 27 4 9 9 0 0 1 0 18z"/></svg><text x="862" y="277">Services</text></svg></div>

<!--
[src: general]
MCP is the Model Context Protocol. It is one standard plug between an agent and the outside world. An MCP server offers tools, data or a service, and any agent that speaks the protocol can call them.
-->

---

# Hooks

<div class="dg"><svg viewBox="0 0 1100 340"><defs><marker id="ahw2" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0L10 5L0 10z" fill="#009edb"/></marker></defs><rect class="nd" x="40" y="20" width="270" height="62" rx="31" fill="#fff"/><text x="175" y="60" text-anchor="middle">Prompt sent</text><rect class="nd" x="40" y="98" width="270" height="62" rx="31" fill="#fff"/><text x="175" y="138" text-anchor="middle">Before a tool</text><rect class="nd" x="40" y="176" width="270" height="62" rx="31" fill="#fff"/><text x="175" y="216" text-anchor="middle">After a tool</text><rect class="nd" x="40" y="254" width="270" height="62" rx="31" fill="#fff"/><text x="175" y="294" text-anchor="middle">Agent stops</text><path class="aw" d="M310 51H360V285H310M310 129H360M310 207H360" fill="none"/><path class="aw" d="M360 168H432" marker-end="url(#ahw2)"/><rect class="nd" x="440" y="123" width="250" height="90" rx="10" fill="#e9f2f8"/><svg class="pg" x="454" y="143" width="50" height="50" viewBox="0 0 64 64"><path d="M32 6v30a10 10 0 1 1-20 0v-4"/><circle cx="32" cy="8" r="4"/><path d="M12 32l-5 6M12 32l6 5"/></svg><text x="522" y="177">Your script</text><path class="aw" d="M690 168L792 105" marker-end="url(#ahw2)"/><path class="aw" d="M690 168L792 232" marker-end="url(#ahw2)"/><rect class="nd" x="800" y="62" width="220" height="84" rx="10" fill="#e3f6e8"/><svg class="pg" x="814" y="79" width="50" height="50" viewBox="0 0 64 64"><circle cx="32" cy="32" r="24"/><path d="M20 33l9 9 16-18"/></svg><text x="882" y="113">Allow</text><rect class="nd" x="800" y="190" width="220" height="84" rx="10" fill="#fdecea"/><svg class="pg" x="814" y="207" width="50" height="50" viewBox="0 0 64 64"><circle cx="32" cy="32" r="24"/><path d="M22 22l20 20M42 22L22 42"/></svg><text x="882" y="241">Block</text></svg></div>

<!--
[src: general]
A hook is your own script that the harness runs at fixed moments: when a prompt is sent, before or after a tool call, when the agent stops. The harness runs it, not the model, so it always fires. A hook can allow or block the step.
-->

---

# Mods

<div class="dg"><svg viewBox="0 0 1100 350"><defs><marker id="ahw3" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0L10 5L0 10z" fill="#009edb"/></marker></defs><rect x="6" y="6" width="1088" height="338" rx="16" fill="none" stroke="#8fb3c7" stroke-width="2" stroke-dasharray="8 6"/><text class="lb" x="30" y="38" style="text-anchor:start">CLAUDE CODE</text><rect class="nd" x="36" y="66" width="260" height="60" rx="30" fill="#fff"/><text x="166" y="105" text-anchor="middle">Tool call</text><rect class="nd" x="36" y="148" width="260" height="60" rx="30" fill="#fff"/><text x="166" y="187" text-anchor="middle">Prompt</text><rect class="nd" x="36" y="230" width="260" height="60" rx="30" fill="#fff"/><text x="166" y="269" text-anchor="middle">Interface drawn</text><path class="aw" d="M296 96H340V260H296M296 178H340" fill="none"/><path class="aw" d="M340 178H412" marker-end="url(#ahw3)"/><rect class="nd" x="420" y="133" width="210" height="90" rx="10" fill="#fff"/><svg class="pg" x="434" y="155" width="46" height="46" viewBox="0 0 64 64"><path d="M10 22h14a6 6 0 1 1 12 0h14v12a6 6 0 1 0 0 12v10H36a6 6 0 1 0-12 0H10z"/></svg><text x="496" y="187">Mod</text><path class="aw" d="M630 178L762 80" marker-end="url(#ahw3)"/><rect class="nd" x="770" y="52" width="290" height="56" rx="10" fill="#e9f2f8"/><svg class="pg" x="784" y="57" width="46" height="46" viewBox="0 0 64 64"><rect x="6" y="10" width="52" height="44" rx="5"/><path d="M40 10v44M46 22h6M46 30h6M46 38h6"/></svg><text x="846" y="89">Pane</text><path class="aw" d="M630 178L762 148" marker-end="url(#ahw3)"/><rect class="nd" x="770" y="120" width="290" height="56" rx="10" fill="#e9f2f8"/><svg class="pg" x="784" y="125" width="46" height="46" viewBox="0 0 64 64"><circle cx="32" cy="32" r="24"/><path d="M32 8a24 24 0 0 0 0 48z" fill="#8fb3c7"/></svg><text x="846" y="157">New look</text><path class="aw" d="M630 178L762 216" marker-end="url(#ahw3)"/><rect class="nd" x="770" y="188" width="290" height="56" rx="10" fill="#e9f2f8"/><svg class="pg" x="784" y="193" width="46" height="46" viewBox="0 0 64 64"><path d="M32 6l22 8v16c0 14-9 22-22 28C19 52 10 44 10 30V14z"/><path d="M22 31l8 8 13-15"/></svg><text x="846" y="225">Tool-call guard</text><path class="aw" d="M630 178L762 284" marker-end="url(#ahw3)"/><rect class="nd" x="770" y="256" width="290" height="56" rx="10" fill="#e9f2f8"/><svg class="pg" x="784" y="261" width="46" height="46" viewBox="0 0 64 64"><rect x="6" y="14" width="52" height="36" rx="8"/><path d="M26 40l8-18M40 40h8"/></svg><text x="846" y="293">Command</text></svg></div>

<p class="credit"><a href="https://code.claude.com/docs/en/plugins/mods/overview" target="_blank" rel="noopener">Claude Code docs: Mods overview</a></p>

<!--
[src: general]
A mod is a plugin that runs inside Claude Code. Claude Code calls its handlers on events: a tool call, a submitted prompt, a part of the interface being drawn. A mod can draw a pane, restyle the interface, guard or change a tool call, or add a command.
-->

---

<!-- header: '<div class="pb"><a href="#nav-s1"></a><a href="#nav-s2"></a><a href="#nav-s3"></a><a href="#nav-s4"></a><a href="#nav-s5"></a><a href="#nav-s6"></a><a href="#nav-s7"></a><a href="#nav-s8"></a><a href="#nav-s9"></a><a href="#nav-s10"></a><a href="#nav-s11" class="on"></a><a href="#nav-s12"></a></div><div class="hb">11. Work Environment</div>' -->

<a id="nav-s11"></a>

<!-- _class: lead optional -->

# 11. Work Environment

Optional section.

<!--
[src: general]
This section is optional. It covers where the agents run: the terminal and the multiplexer.
-->

---

# Terminals

- Home of every command line agent
- Splits and tabs for several agents
- Fast output, full keyboard control

- **iTerm**: [iterm2.com](https://iterm2.com)
- **Kitty**: [sw.kovidgoyal.net/kitty](https://sw.kovidgoyal.net/kitty)

<!--
[src: general]
Agents on the command line live in a terminal, so pick a good one. iTerm runs on macOS. Kitty runs on macOS and Linux and draws with the graphics card. Either works. What matters is fast drawing, splits and good keyboard control.
-->

---

# Multiplexers

- Many agents in one window
- Sessions alive after disconnect
- Saved layouts, one per project

- **Zellij**: [zellij.dev](https://zellij.dev)
- **tmux**: [github.com/tmux/tmux](https://github.com/tmux/tmux)

<!--
[src: general]
A multiplexer splits one terminal into panes and tabs and keeps sessions alive after you disconnect. That is how you run and watch several agents at once. tmux is the long-standing choice. Zellij is newer, with saved layouts and key hints on screen.
-->

---

<!-- header: '<div class="pb"><a href="#nav-s1"></a><a href="#nav-s2"></a><a href="#nav-s3"></a><a href="#nav-s4"></a><a href="#nav-s5"></a><a href="#nav-s6"></a><a href="#nav-s7"></a><a href="#nav-s8"></a><a href="#nav-s9"></a><a href="#nav-s10"></a><a href="#nav-s11"></a><a href="#nav-s12" class="on"></a></div><div class="hb">12. Popular Skills and Agents</div>' -->

<a id="nav-s12"></a>

<!-- _class: lead optional -->

# 12. Popular Skills and Agents

Optional section.

<!--
[src: general]
This section is optional. It lists a starting set of skills and agents, not a full list.
-->

---

# agent-browser

- A real browser for the agent
- Clicks, forms, screenshots
- Page data and web app tests

- **Repo**: [github.com/vercel-labs/agent-browser](https://github.com/vercel-labs/agent-browser)

<!--
[src: .claude/skills/agent-browser/SKILL.md]
The skill covers navigation, forms, screenshots and data extraction. Sub-skills add login, extraction and testing.
-->

---

# image-creator

- Pictures from a prompt
- Style presets and platform sizes
- Reference images for a set look

- **Repo**: [github.com/vladistan/image-creator-tool](https://github.com/vladistan/image-creator-tool)
- **Adapted from**: Glebis, [github.com/glebis](https://github.com/glebis)

<!--
[src: .claude/skills/image-to-comic/SKILL.md]
The tool takes a prompt, a model, a style preset, a platform size and reference images. The comic panels in section 3 came from it.
-->

---

# gws

- Gmail: read, label, send
- Calendar: agenda and free slots
- Drive and Sheets

- **Repo**: [github.com/googleworkspace/cli](https://github.com/googleworkspace/cli)

<!--
[src: .claude/skills/gws-shared/SKILL.md]
The gws skills cover Gmail, Calendar, Drive, Sheets and contacts. One shared skill holds the common rules and each product has its own.
-->

---

# agent-slack

- Messages, threads, channels
- Search and unread items
- Send and edit

- **Repo**: [github.com/stablyai/agent-slack](https://github.com/stablyai/agent-slack)

<!--
[src: .claude/skills/agent-slack/SKILL.md]
The entry skill routes to three sub-skills: read, write and index.
-->

---

<!-- header: '<div class="pb"><a href="#nav-s1"></a><a href="#nav-s2"></a><a href="#nav-s3"></a><a href="#nav-s4"></a><a href="#nav-s5"></a><a href="#nav-s6"></a><a href="#nav-s7"></a><a href="#nav-s8"></a><a href="#nav-s9"></a><a href="#nav-s10"></a><a href="#nav-s11"></a><a href="#nav-s12"></a></div><div class="hb">Agentic Engineering</div>' -->

<!-- _class: lead -->

<!--
[src: general]
A pause before the closing slides.
-->

---

# References

- **Steve Yegge**, Welcome to Gas Town: [steve-yegge.medium.com/welcome-to-gas-town](https://steve-yegge.medium.com/welcome-to-gas-town-4f25ee16dd04)
- **Ruv Cohen**, SPARC: [github.com/ruvnet/sparc](https://github.com/ruvnet/sparc)
- **Dragan Spiridonov**: [github.com/proffesor-for-testing](https://github.com/proffesor-for-testing)
- **Glebis**: [github.com/glebis](https://github.com/glebis)
- **Claude Code docs**, Mods: [code.claude.com/docs/en/plugins/mods/overview](https://code.claude.com/docs/en/plugins/mods/overview)

<!--
[src: general]
The sources this deck draws on. Each link is live in the shared copy.
-->

---

# Q&A

<div class="qa">???</div>

<!--
[src: general]
Questions from the room.
-->

---

<div class="thx"><img src="assets/characters/zelda.png" alt="zelda"><div class="m"><div class="t">Thank You</div><div class="n">Vlad Korolev</div><div class="l"><a href="https://www.linkedin.com/in/vladkorolev/" target="_blank" rel="noopener">linkedin.com/in/vladkorolev</a><br><a href="https://github.com/vladistan" target="_blank" rel="noopener">github.com/vladistan</a></div></div><img src="assets/characters/robot.png" alt="robot"></div>

<!--
[src: general]
Thank the room. The links are on screen for anyone who wants to follow up.
-->
