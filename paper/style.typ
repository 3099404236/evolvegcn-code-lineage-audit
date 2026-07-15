#let ink = rgb("#17213A")
#let blue = rgb("#2855A6")
#let cyan = rgb("#2A8099")
#let pale = rgb("#EDF3FB")
#let warm = rgb("#FFF6E8")
#let muted = rgb("#596579")
#let rule = rgb("#CBD5E1")
#let zh-font = sys.inputs.at("zh-font", default: "Microsoft YaHei")
#let mono-font = sys.inputs.at("mono-font", default: "Consolas")

#let label(value) = box(
  fill: blue,
  radius: 3pt,
  inset: (x: 8pt, y: 4pt),
  text(fill: white, size: 9pt, weight: "bold", value),
)

#let callout(title, body, kind: "blue") = {
  let fill-color = if kind == "warm" { warm } else { pale }
  let edge-color = if kind == "warm" { rgb("#D58B26") } else { blue }
  block(
    width: 100%,
    fill: fill-color,
    stroke: (left: 3pt + edge-color),
    radius: (right: 4pt),
    inset: (x: 12pt, y: 10pt),
    [#text(weight: "bold", fill: edge-color)[#title] #h(6pt) #body],
  )
}

#let metric(value, caption) = block(
  width: 100%,
  fill: pale,
  radius: 5pt,
  inset: 10pt,
  align(center)[
    #text(size: 19pt, weight: "bold", fill: blue)[#value]
    #linebreak()
    #text(size: 8.5pt, fill: muted)[#caption]
  ],
)

#let report(title: "", subtitle: "", version: "", stage: "", body) = {
  set document(title: title, author: "Junxiang Zeng")
  set text(font: zh-font, size: 10pt, fill: ink, lang: "zh")
  set par(justify: true, leading: 0.72em)
  set page(
    paper: "a4",
    margin: (top: 22mm, bottom: 20mm, left: 23mm, right: 23mm),
    header: none,
    footer: none,
  )

  v(17mm)
  label(version)
  v(12mm)
  text(size: 27pt, weight: "bold", fill: ink, title)
  v(6mm)
  text(size: 14pt, fill: blue, weight: "medium", subtitle)
  v(16mm)
  line(length: 42mm, stroke: 2pt + cyan)
  v(10mm)
  text(size: 11pt, fill: muted)[研究对象：GCN → GCRN → EvolveGCN，并以 DynamicGEM 系列作横向比较]
  v(4mm)
  text(size: 11pt, fill: muted)[作者：Junxiang Zeng　　日期：2026-07-15]
  v(1fr)
  block(
    width: 100%,
    fill: pale,
    radius: 6pt,
    inset: 14pt,
    [
      #text(size: 9pt, fill: muted)[报告定位]
      #linebreak()
      #text(size: 11pt, weight: "bold")[#stage]
    ],
  )

  pagebreak()
  set page(
    paper: "a4",
    margin: (top: 20mm, bottom: 19mm, left: 23mm, right: 23mm),
    header: align(right, text(size: 8pt, fill: muted)[EvolveGCN 论文—代码谱系审计 · #version]),
    footer: context align(center, text(size: 8pt, fill: muted)[#counter(page).display("1")]),
  )
  show heading.where(level: 1): it => block(
    above: 15pt,
    below: 9pt,
    breakable: false,
    [#text(size: 18pt, weight: "bold", fill: ink)[#it.body] #v(3pt) #line(length: 100%, stroke: 1pt + rule)],
  )
  show heading.where(level: 2): it => block(
    above: 12pt,
    below: 5pt,
    breakable: false,
    text(size: 13pt, weight: "bold", fill: blue, it.body),
  )
  show heading.where(level: 3): it => block(
    above: 9pt,
    below: 3pt,
    breakable: false,
    text(size: 11pt, weight: "bold", fill: cyan, it.body),
  )
  show raw: it => box(
    fill: rgb("#F3F5F8"),
    radius: 3pt,
    inset: (x: 4pt, y: 1pt),
    text(font: mono-font, size: 8.5pt, fill: rgb("#273449"), it),
  )
  set list(indent: 1.2em, body-indent: 0.55em, spacing: 4pt)
  set enum(indent: 1.2em, body-indent: 0.55em, spacing: 4pt)
  body
}
