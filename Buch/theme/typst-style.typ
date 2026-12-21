// Nordic Editorial Typst Styling für „VR im Mittelstand“

#let navy = rgb("#102A43")
#let navy-mid = rgb("#243B53")
#let teal = rgb("#0F766E")
#let slate = rgb("#486581")
#let light-bg = rgb("#F4F7FA")
#let border = rgb("#D9E2EC")

#set text(
  fill: rgb("#1F2933"),
  lang: "de",
  hyphenate: true,
)

#set par(
  justify: true,
  leading: 0.68em,
)

// Lebende Kopf- und Fußzeilen ab Seite 2
#set page(
  header: context {
    if counter(page).get().first() > 2 [
      #set text(size: 8pt, fill: slate)
      #grid(
        columns: (1fr, auto),
        [*VR im Mittelstand: Investieren oder abwarten?*],
        [Albert · Grebe · Jatzke · Hochschule Flensburg],
      )
      #v(-6pt)
      #line(length: 100%, stroke: 0.5pt + border)
    ]
  },
  footer: context {
    if counter(page).get().first() > 1 [
      #line(length: 100%, stroke: 0.5pt + border)
      #v(-4pt)
      #set text(size: 8pt, fill: slate)
      #grid(
        columns: (1fr, auto),
        gutter: 12pt,
        [#set par(justify: false); Gefördert durch das Land Schleswig-Holstein (FKZ III 504-15449/2023) · www.TillAlbert.de],
        [Seite #counter(page).display()],
      )
    ]
  },
)

// Überschriften-Hierarchie
#show heading.where(level: 1): it => {
  v(0.4em)
  block(
    width: 100%,
    below: 1.0em,
    stroke: (bottom: 2pt + teal),
    inset: (bottom: 6pt),
  )[
    #set text(size: 18pt, weight: "bold", fill: navy)
    #it
  ]
}

#show heading.where(level: 2): it => {
  v(1.1em)
  block(breakable: false, below: 0.55em)[
    #set text(size: 13pt, weight: "bold", fill: navy)
    #it
  ]
}

#show heading.where(level: 3): it => {
  v(0.8em)
  block(breakable: false, below: 0.4em)[
    #set text(size: 11pt, weight: "bold", fill: navy-mid)
    #it
  ]
}

// Tabellen im Editorial-Stil
#set table(
  stroke: (x: none, y: 0.5pt + border),
  inset: (x: 7pt, y: 5.5pt),
  fill: (_, y) => if y == 0 { navy } else if calc.odd(y) { white } else { rgb("#F8FAFC") },
)

#show table.cell: set par(justify: false)
#show table.cell.where(y: 0): set text(fill: white, weight: "bold", size: 8.8pt)
#show table.cell: it => {
  if it.y > 0 {
    set text(size: 8.8pt)
    it
  } else {
    it
  }
}

// Abbildungsunterschriften & Rahmen
#show figure: it => {
  v(0.6em)
  block(
    width: 100%,
    breakable: false,
    inset: 8pt,
    radius: 4pt,
    stroke: 0.6pt + border,
    fill: white,
  )[
    #align(center)[#it.body]
    #if it.caption != none [
      #v(4pt)
      #set text(size: 8.5pt, fill: slate)
      #align(left)[#it.caption]
    ]
  ]
  v(0.6em)
}

// Links dezent einfärben
#show link: set text(fill: teal)
