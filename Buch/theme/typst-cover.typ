// Seite 1: Vollflächiges Buch-Cover (ohne Kopf-/Fußzeile)
#page(margin: 0cm, header: none, footer: none, numbering: none)[
  #align(center + horizon)[
    #image("assets/cover/cover.jpg", width: 100%, height: 100%, fit: "cover")
  ]
]
#counter(page).update(1)

// Seite 2: Strukturiertes Inhaltsverzeichnis
#v(0.3em)
#block(
  width: 100%,
  below: 1.0em,
  stroke: (bottom: 2pt + rgb("#0F766E")),
  inset: (bottom: 6pt),
)[
  #text(size: 18pt, weight: "bold", fill: rgb("#102A43"))[Inhaltsverzeichnis]
]
#outline(title: none, depth: 2, indent: 1.2em)
#pagebreak()
