---
title: "Anhang E: Vollständiges Framework (Digitale Gesamtansicht)"
---

Diese Anhangsseite stellt das **vollständige Knoten-und-Kanten-Modell des Sieben-Domänen-Frameworks** mit allen Domänen, Unterkategorien, Kernfokus-Markierungen (Sterne) und Wirkbeziehungen (rot: *hat / Strukturbeziehung*, grün: *beeinflusst / Wirkbeziehung*) **als verlustfrei skalierbare Vektorgrafik auf einer einzigen Seite** bereit.

::: {.callout-note title="Hinweis zur digitalen Nutzung (Zoom-Ansicht)"}
Die Gesamtgrafik ist gezielt für die **digitale Nutzung am Bildschirm** (Online-Buch und digitales PDF) optimiert. Im klassischen A4-Ausdruck sind die feinen Detailknoten bewusst sehr kompakt; am Bildschirm, Tablet oder Beamer können Sie hingegen stufenlos und gestochen scharf in jede einzelne Domäne hineinzoomen, um Wirkzusammenhänge nachzuvollziehen. Für den schnellen Überblick im Druck siehe die komprimierte Übersichtsgrafik in Kapitel 2.
:::

::: {.content-visible when-format="html"}
```{=html}
<div id="fw-viewer-wrap" style="border: 1px solid #D9E2EC; border-radius: 8px; background: #F8FAFC; overflow: hidden; margin: 1rem 0 1.5rem 0;">
  <div style="display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 0.5rem; padding: 0.6rem 0.9rem; background: #102A43; color: #FFFFFF; font-size: 0.88rem;">
    <span style="font-weight: 600;">Interaktive Vektor-Ansicht · Sieben-Domänen-Framework (vollständig)</span>
    <div style="display: flex; flex-wrap: wrap; align-items: center; gap: 0.4rem;">
      <button type="button" onclick="fwZoom(0.8)" style="padding: 0.25rem 0.6rem; border: 1px solid #486581; border-radius: 4px; background: #243B53; color: #fff; cursor: pointer;">−</button>
      <button type="button" onclick="fwReset()" style="padding: 0.25rem 0.65rem; border: 1px solid #486581; border-radius: 4px; background: #243B53; color: #fff; cursor: pointer;">Einpassen</button>
      <button type="button" onclick="fwZoom(1.25)" style="padding: 0.25rem 0.6rem; border: 1px solid #486581; border-radius: 4px; background: #243B53; color: #fff; cursor: pointer;">+</button>
      <span id="fw-zoom-label" style="min-width: 3.4rem; text-align: center; font-variant-numeric: tabular-nums; color: #5EEAD4; font-weight: 600;">100 %</span>
      <a href="../assets/framework/framework_vollstaendig_vektor.svg" target="_blank" rel="noopener" style="padding: 0.25rem 0.7rem; border-radius: 4px; background: #0F766E; color: #fff; text-decoration: none; font-weight: 600;">Vollbild (SVG) ↗</a>
    </div>
  </div>
  <div id="fw-viewport" style="width: 100%; height: 76vh; min-height: 520px; overflow: auto; background: #FFFFFF; cursor: grab; position: relative;">
    <img id="fw-svg-img" src="../assets/framework/framework_vollstaendig_vektor.svg" alt="Vollständige Vektorgrafik des Sieben-Domänen-Frameworks für VR im Mittelstand" style="width: 100%; height: auto; display: block; transform-origin: top left; user-select: none; -webkit-user-drag: none;" />
  </div>
  <div style="padding: 0.45rem 0.9rem; font-size: 0.8rem; color: #486581; background: #F4F7FA; border-top: 1px solid #D9E2EC;">
    Tipp: Mit <strong>+ / −</strong> hineinzoomen und den Ausschnitt per Maus ziehen oder scrollen — oder über <strong>Vollbild (SVG)</strong> direkt im Browser-Tab öffnen.
  </div>
</div>
<script>
(function() {
  var scale = 1.0;
  var vp = document.getElementById('fw-viewport');
  var img = document.getElementById('fw-svg-img');
  var lbl = document.getElementById('fw-zoom-label');
  function apply() {
    img.style.width = (scale * 100).toFixed(0) + '%';
    lbl.textContent = Math.round(scale * 100) + ' %';
  }
  window.fwZoom = function(factor) {
    scale = Math.max(0.6, Math.min(6.0, scale * factor));
    apply();
  };
  window.fwReset = function() {
    scale = 1.0;
    apply();
    vp.scrollTo(0, 0);
  };
  var dragging = false, sx = 0, sy = 0, sl = 0, st = 0;
  vp.addEventListener('mousedown', function(e) {
    dragging = true; sx = e.clientX; sy = e.clientY; sl = vp.scrollLeft; st = vp.scrollTop;
    vp.style.cursor = 'grabbing';
  });
  window.addEventListener('mouseup', function() { dragging = false; if (vp) vp.style.cursor = 'grab'; });
  window.addEventListener('mousemove', function(e) {
    if (!dragging) return;
    vp.scrollLeft = sl - (e.clientX - sx);
    vp.scrollTop = st - (e.clientY - sy);
  });
})();
</script>
```
:::

::: {.content-visible when-format="docx"}
![Vollständige Gesamtübersicht des Sieben-Domänen-Frameworks (für optimale Lesbarkeit im Detail siehe die verlustfrei zoombare Vektorgrafik in der digitalen PDF- und Online-Ausgabe unter www.TillAlbert.de/vr-handbuch/)](assets/framework/framework_vollstaendig_vektor.png){#fig-framework-gesamt-docx fig-alt="Vollständige Gesamtansicht des Sieben-Domänen-Frameworks mit allen Domänen, Knoten und Wirkbeziehungen"}
:::
