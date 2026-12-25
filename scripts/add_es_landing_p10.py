# -*- coding: utf-8 -*-
"""
P10: Spanish commercial landing page /es/fabricante-de-jeans-marca-privada/
(third-party copy, 2026-12-25). One page merging private label + MOQ 150.

- New page: <html lang="es">, self canonical, hreflang es=self / en=/private-label/ / x-default=/private-label/
  (reciprocal alternates added to /private-label/), Spanish quote form (same /api/inquiry + quote_submit),
  Service + BreadcrumbList + FAQPage JSON-LD, evt.js.
- Internal-link sentence added to both ES guides (weight + size).
- Sitemap: +1 URL -> 49.
- CTR tweaks: ES weight + ES size titles now carry numbers/short suffix.
"""
import datetime
import io
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = os.getcwd()
LOG = []
URL = "https://zuoyugarment.com/es/fabricante-de-jeans-marca-privada/"
NEW_REL = "es/fabricante-de-jeans-marca-privada/index.html"


def rd(rel):
    return io.open(os.path.join(ROOT, rel), encoding="utf-8", errors="ignore").read()


def wr(rel, t):
    os.makedirs(os.path.dirname(os.path.join(ROOT, rel)) or ".", exist_ok=True)
    io.open(os.path.join(ROOT, rel), "w", encoding="utf-8", newline="\n").write(t)


def rep(rel, old, new, label=""):
    t = rd(rel)
    if old not in t:
        LOG.append("MISSING %-44s %s" % (rel, (label or old)[:56]))
        return 0
    wr(rel, t.replace(old, new))
    LOG.append("ok      %-44s %s" % (rel, (label or old)[:50]))
    return 1


# ------------------------------------------------------------------ copy
TITLE = "Fabricante de jeans de marca privada — MOQ 150 piezas | Zuoyu"
META = ("Jeans de marca privada desde 150 piezas por modelo y color: precios FOB Shenzhen con lavado estándar "
        "incluido, muestras descontadas y auditoría SMETA en Zhongshan.")
OG_TITLE = "Fabricante de jeans de marca privada — MOQ 150 piezas"
OG_DESC = ("Fabricación de vaqueros de marca privada desde 150 piezas por modelo y color. Precios FOB Shenzhen "
           "publicados, lavado estándar incluido, muestras descontadas y auditoría SMETA.")

FAQ = [
    ("¿Cuál es el pedido mínimo?",
     "150 piezas por modelo y color. Un modelo en un color son 150 piezas; dos colores del mismo modelo son 300, porque cada color es su propio lote de tejido y de lavado. Las tallas se mezclan libremente dentro de las 150."),
    ("¿Se pueden hacer 50 o 100 piezas?",
     "No para una tirada de producción. Por debajo de 150, el lote de tejido, el marcador de corte y el lote de lavado dejan de funcionar, y el coste por pieza deja de parecerse al precio publicado. Por debajo de 150 solo podemos cotizar una muestra; si necesitas menos, la vía realista es stock con tu etiqueta — nosotros no lo vendemos."),
    ("¿Cuánto cuesta un pedido de 150 piezas?",
     "Con el precio de vaquero de mujer de USD 13,97–19,12 por pieza, aprox. USD 2.100–2.900 FOB Shenzhen con lavado estándar incluido, más la muestra (USD 45 sencilla o USD 100 con lavado nuevo, descontada del pedido) y las fornituras personalizadas. Hombre USD 18–26, chaquetas USD 16,57–22,70, camisas USD 14,80–18,80, vestidos y faldas USD 14–19, shorts USD 12,50–14,50. La cotización cerrada tarda 2 días laborables."),
    ("¿El precio incluye el lavado?",
     "Sí: los precios publicados incluyen el lavado estándar (stone, enzyme, bigotes láser, ozono), mostrado como línea propia en la cotización escrita. El lavado pesado y el trabajo manual se cotizan aparte."),
    ("¿Cuánto tarda el primer pedido?",
     "Unas 7–9 semanas: 2 días laborables de cotización, 7–10 días laborables de muestra sencilla (15–20 con lavado nuevo) y 30–35 días naturales de producción tras aprobar la muestra y el depósito del 30%."),
    ("¿Cómo empiezo?",
     "Envía tu referencia o tech pack por el formulario o por correo, con tallas y cantidad orientativa. Respondemos en 1 día laborable y la cotización cerrada llega en 2."),
]

LD = {
    "@context": "https://schema.org",
    "@graph": [
        {"@type": "Service", "name": "Fabricante de jeans de marca privada (MOQ 150 piezas)",
         "serviceType": "Fabricación de vaqueros y denim de marca privada desde 150 piezas por modelo y color",
         "provider": {"@id": "https://zuoyugarment.com/#organization"},
         "areaServed": ["United States", "United Kingdom", "European Union", "Canada", "Australia", "United States (Puerto Rico)", "Spain", "Mexico", "Latin America"],
         "url": URL,
         "description": "Fabricación de jeans de marca privada desde 150 piezas por modelo y color: muestras desde USD 45, producción en 30–35 días naturales, FOB Shenzhen, lavado estándar incluido.",
         "inLanguage": "es"},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Inicio", "item": "https://zuoyugarment.com/"},
            {"@type": "ListItem", "position": 2, "name": "Private label", "item": "https://zuoyugarment.com/private-label/"},
            {"@type": "ListItem", "position": 3, "name": "Fabricante de jeans de marca privada", "item": URL}]},
        {"@type": "FAQPage", "inLanguage": "es", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]},
    ],
}

FORM_STYLE = """<style>
.adq-grid{display:grid;grid-template-columns:1fr 1.15fr;gap:2rem;align-items:start}
@media(max-width:820px){.adq-grid{grid-template-columns:1fr}}
.adq-list{margin:.4rem 0 0;padding-left:1.1rem}
.adq-list li{margin:.35rem 0}
.answer::before{content:"Respuesta corta"}
.fact-table.es-compare th{width:auto}
.fact-table.es-compare thead th{font-size:.8rem;color:var(--ink-3);letter-spacing:.02em}
@media(max-width:700px){.es-table-wrap table{min-width:560px}}
</style>"""

FORM_SECTION = """<style>
.adq-grid{display:grid;grid-template-columns:1fr 1.15fr;gap:2rem;align-items:start}
@media(max-width:820px){.adq-grid{grid-template-columns:1fr}}
.adq-list{margin:.4rem 0 0;padding-left:1.1rem}
.adq-list li{margin:.35rem 0}
</style>
<section id="quote"><div class="wrap">
      <div class="section-head">
        <span class="kicker">Cotización</span>
        <h2>Envía tu brief de primer pedido</h2>
        <p>Cuéntanos el modelo, la cantidad y la fecha de lanzamiento que tienes en mente. Respondemos en 1 día laborable; la cotización cerrada —prenda, lavado, fornituras y moldes en líneas separadas— llega en 2 días laborables.</p>
      </div>
      <div class="adq-grid">
        <div>
          <ul class="adq-list">
            <li><strong>MOQ 150 piezas</strong> por modelo y color — 2 colores = 300, 3 = 450</li>
            <li><strong>Muestra USD 45</strong> sencilla (7–10 días laborables) o <strong>USD 100</strong> con lavado nuevo (15–20); la primera por modelo se descuenta del pedido</li>
            <li><strong>Producción 30–35 días naturales</strong> tras aprobar la muestra y el depósito del 30%; 30/70, FOB Shenzhen</li>
            <li><strong>Precios:</strong> vaqueros de mujer desde USD 13,97 · hombre USD 18–26 · camisas USD 14,80–18,80 · chaquetas USD 16,57–22,70 · shorts USD 12,50–14,50</li>
            <li><strong>Fornituras:</strong> botones, etiquetas tejidas y hangtags desde 2.000 uds; parches de cuero 150 por diseño, combinables entre colores y modelos; moldes 5–7 días laborables</li>
          </ul>
          <p class="note"><strong>¿Tienes tech pack?</strong> Envíalo directamente a <a href="mailto:sales2zuoyu@aliyun.com">sales2zuoyu@aliyun.com</a> o WhatsApp <a href="https://wa.me/8613827005889">+86 138 2700 5889</a>. Una prenda de referencia o unas fotos también sirven para empezar; no hace falta equipo de diseño.</p>
        </div>
        <form class="form" id="adq-form" action="/api/inquiry" method="post" novalidate>
          <div class="field">
            <label for="adq-name">Nombre <span class="req">*</span></label>
            <input id="adq-name" name="name" type="text" autocomplete="name" required>
          </div>
          <div class="field-row">
            <div class="field">
              <label for="adq-email">Email <span class="req">*</span></label>
              <input id="adq-email" name="email" type="email" autocomplete="email" required inputmode="email">
            </div>
            <div class="field">
              <label for="adq-company">Empresa</label>
              <input id="adq-company" name="company" type="text" autocomplete="organization">
            </div>
          </div>
          <div class="field">
            <label for="adq-qty">Cantidad</label>
            <input id="adq-qty" name="quantity" type="text" placeholder="p. ej. 150 piezas, 1 modelo, 2 colores">
          </div>
          <div class="field">
            <label for="adq-brief">Brief <span class="req">*</span></label>
            <textarea id="adq-brief" name="brief" rows="4" placeholder="Modelo (o una referencia), curva de tallas, tejido/lavado, precio objetivo y fecha de entrega. Con dos líneas es suficiente."></textarea>
          </div>
          <input type="text" name="_hp" id="adq-hp" autocomplete="off" tabindex="-1" style="position:absolute;left:-9999px" aria-hidden="true">
          <button class="btn" type="submit" id="adq-btn">Enviar el brief</button>
          <p id="adq-msg" class="note" role="status" hidden></p>
          <p id="adq-done" class="note" hidden><strong>Gracias — hemos recibido tu brief.</strong> Respondemos en 1 día laborable (hora de China, de lunes a sábado).</p>
        </form>
      </div>
    </div></section>
<script>
(function(){
  var f=document.getElementById('adq-form'); if(!f) return;
  var msg=document.getElementById('adq-msg'), done=document.getElementById('adq-done'), btn=document.getElementById('adq-btn');
  function v(id){var e=document.getElementById(id);return e?e.value.trim():'';}
  f.addEventListener('submit',function(e){
    e.preventDefault();
    var name=v('adq-name'), email=v('adq-email'), brief=v('adq-brief');
    function err(t){ msg.textContent=t; msg.hidden=false; }
    if(!name||!email||!brief){ err('Completa tu nombre, tu email y el brief, por favor.'); return; }
    if(!/^[^\\s@]+@[^\\s@]+\\.[^\\s@]+$/.test(email)){ err('Ese email no parece correcto — revísalo, por favor.'); return; }
    if(brief.length<6){ err('Añade un brief corto (al menos 6 caracteres); con dos líneas basta.'); return; }
    var payload={name:name,company:v('adq-company'),email:email,country:'',whatsapp:'',category:'',quantity:v('adq-qty'),brief:brief,_hp:v('adq-hp'),page:location.href};
    msg.textContent='Enviando…'; msg.hidden=false; btn.disabled=true; btn.textContent='Enviando…';
    fetch('/api/inquiry',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(payload)})
      .then(function(r){ if(!r.ok) throw new Error('HTTP '+r.status); return r.json(); })
      .then(function(j){ if(!j||!j.ok) throw new Error('rejected');
        f.hidden=true; if(done) done.hidden=false;
        if(window.zyEvt) window.zyEvt('quote_submit');
      })
      .catch(function(){
        err('No se pudo enviar desde aquí. Escribe a sales2zuoyu@aliyun.com o WhatsApp +86 138 2700 5889 — el brief nos llega igual.');
        btn.disabled=false; btn.textContent='Enviar el brief';
      });
  });
})();
</script>"""

MAIN = FORM_STYLE + """
<main>
  <div class="wrap"><nav class="crumbs" aria-label="Migas de pan"><a href="/">Inicio</a><span>/</span><a href="/private-label/">Private label</a><span>/</span>Fabricante de jeans de marca privada</nav></div>
  <div class="page-head"><div class="wrap">
    <p class="eyebrow">Marca privada · MOQ 150 piezas</p>
    <h1>Fabricante de jeans de marca privada, desde 150 piezas</h1>
    <p class="lede" style="max-width:70ch">150 piezas por modelo y color es el pedido más pequeño que producimos: un modelo, un color, un lavado, con la curva de tallas completa. Es suficiente para probar un fit antes de comprometer inventario, y suficiente para que el lote de tejido, el marcador de corte y el lote de lavado funcionen como deben. En esta página: qué incluye el mínimo, cuánto cuesta y cómo se desarrolla tu primer modelo.</p>
  </div></div>

  <section><div class="wrap">
    <div class="answer">
      <p><strong>Respuesta corta:</strong> nuestro mínimo es de <strong>150 piezas por modelo y color</strong> (dos colores = 300 piezas). Un modelo sencillo se muestrea en 7–10 días laborables por USD 45, descontado del pedido en firme; un lavado nuevo tarda 15–20 días laborables y cuesta USD 100. La producción tarda 30–35 días naturales tras aprobar la muestra y el depósito del 30%, FOB Shenzhen, con el lavado estándar incluido en los precios publicados.</p>
    </div>

    <h2>Qué significa «marca privada» aquí</h2>
    <p>Tu modelo se desarrolla desde tu referencia, tu tech pack o nuestro bloque base — no es stock con tu etiqueta cosida encima. El fit, la tabla de medidas y el estándar de lavado se sellan en la muestra, y la producción reproduce eso.</p>
    <div class="table-scroll es-table-wrap">
    <table class="fact-table es-compare">
      <thead><tr><th></th><th>Stock reetiquetado</th><th>Producción Zuoyu desde 150 piezas</th></tr></thead>
      <tbody>
        <tr><th>La prenda</th><td>Modelo de stock existente, se añade tu etiqueta</td><td>Tu modelo, desarrollado a tu especificación</td></tr>
        <tr><th>Fit y lavado</th><td>El que ya está en el almacén</td><td>Tu tabla de medidas y tu lavado, sellados en muestra</td></tr>
        <tr><th>Precio</th><td>Por pieza, lavado ya decidido</td><td>Precios publicados FOB Shenzhen, lavado estándar incluido</td></tr>
        <tr><th>Auditoría</th><td>Rara vez se declara</td><td>SMETA 4 pilares, referencia publicada abajo</td></tr>
      </tbody>
    </table>
    </div>
    <p>150 no es el número más bajo de internet. Es el número más bajo al que tu propio modelo de denim, con tu lavado, sale de una línea de producción real a un precio publicado.</p>

    <h2>Por qué el mínimo es 150, por modelo y color</h2>
    <p>Tres restricciones fijas fijan el mínimo, y ninguna es la velocidad de confección:</p>
    <ul>
      <li><strong>Lotes de tejido.</strong> Los molinos venden por rollo y lote de tintura. Por debajo de un lote pequeño no abren el telar, y comprar de stock limita tus opciones de lavado.</li>
      <li><strong>Marcadores de corte.</strong> Un marcador coloca varias tallas sobre el tejido a la vez. Con 150 piezas son una o dos tendidas eficientes; con 40, el desperdicio por prenda sube mucho.</li>
      <li><strong>Lotes de lavado.</strong> Stone, enzyme, láser y ozono funcionan por lotes en nuestra propia lavandería. Un color más pequeño que un lote consume un lote igualmente — por eso el mínimo es por modelo <strong>y color</strong>, y dos colores del mismo modelo son 300 piezas, no 150 repartidas.</li>
    </ul>

    <h2>Cuánto cuesta un pedido de 150 piezas</h2>
    <p>Orientativo: el peso del tejido, los pasos de lavado y las fornituras mueven el precio. La cotización cerrada contra tu referencia tarda 2 días laborables.</p>
    <div class="table-scroll">
    <table class="fact-table">
      <thead><tr><th>Concepto</th><th>Coste orientativo</th></tr></thead>
      <tbody>
        <tr><th>Vaqueros de mujer, 150 piezas</th><td>USD 13,97–19,12 por pieza → aprox. <strong>USD 2.100–2.900</strong> FOB Shenzhen, lavado estándar incluido</td></tr>
        <tr><th>Vaqueros de hombre</th><td>USD 18–26 por pieza</td></tr>
        <tr><th>Chaquetas vaqueras</th><td>USD 16,57–22,70 por pieza</td></tr>
        <tr><th>Camisas vaqueras</th><td>USD 14,80–18,80 por pieza</td></tr>
        <tr><th>Vestidos y faldas</th><td>USD 14–19 por pieza</td></tr>
        <tr><th>Shorts</th><td>USD 12,50–14,50 por pieza</td></tr>
        <tr><th>Muestra, un modelo</th><td>USD 45 sencillo (7–10 días laborables) o USD 100 con lavado nuevo (15–20 días laborables); la primera muestra por modelo se descuenta del pedido</td></tr>
        <tr><th>Etiquetas tejidas personalizadas</th><td>Mínimo 2.000 piezas; USD 50 por cada 2.000, el sobrante se guarda para reposiciones</td></tr>
        <tr><th>Parche de cuero / jacron</th><td>150 piezas por diseño, combinables entre colores y modelos; molde USD 30 por diseño</td></tr>
        <tr><th>Botones personalizados</th><td>2.000 piezas por diseño; molde USD 80 por diseño</td></tr>
        <tr><th>Etiquetas colgantes (hangtags)</th><td>Mínimo 2.000 piezas; cotizadas por diseño, sin molde</td></tr>
      </tbody>
    </table>
    </div>
    <p>Flete, aranceles y etiquetado local van aparte. Todos los precios de prenda son FOB Shenzhen e incluyen el lavado estándar (stone, enzyme, bigotes láser, ozono); el lavado pesado y el trabajo manual se cotizan como línea separada en la cotización escrita. Los moldes de fornituras tardan 5–7 días laborables, son un pago único y no se descuentan del pedido. Las fornituras de marca se cotizan aparte del precio de la prenda.</p>

    <h2>Cómo mantener pequeño el primer pedido</h2>
    <ol>
      <li><strong>Un modelo, un color, un lavado.</strong> Lo que multiplica el mínimo es el color, no las tallas: cualquier curva que sume 150 piezas vale. Añade el segundo color en la reposición, con el fit ya probado.</li>
      <li><strong>Empieza con fornituras de stock.</strong> Botones, remaches y etiquetas de stock no tienen mínimo. Añade tu etiqueta tejida y tu parche cuando el modelo repita; el parche solo pide 150 por diseño y se combina entre colores y modelos.</li>
      <li><strong>Elige primero un lavado estándar.</strong> Stone, enzyme, láser y ozono están dentro del precio publicado. Guarda el desarrollo vintage pesado para el modelo que ya vendió.</li>
      <li><strong>Muestrea una vez, bien.</strong> Envía una prenda de referencia o un tech pack real y acuerda el estándar de lavado en la muestra. Cada ronda extra de muestra cuesta más calendario que dinero.</li>
    </ol>

    <h2>Cómo avanza un pedido</h2>
    <div class="table-scroll es-table-wrap">
    <table class="fact-table es-compare">
      <thead><tr><th>Paso</th><th>Qué pasa</th><th>Tiempo</th></tr></thead>
      <tbody>
        <tr><th>1. Brief y cotización</th><td>Tu referencia, tallas y cantidad; respondemos en 1 día laborable, cotización cerrada en 2</td><td>2 días laborables</td></tr>
        <tr><th>2. Muestra</th><td>Una muestra por modelo con informe de medidas y fotos con luz natural</td><td>7–10 días laborables sencillo; 15–20 con lavado nuevo</td></tr>
        <tr><th>3. Aprobación</th><td>Apruebas fit y lavado; el estándar de lavado queda sellado</td><td>Según tu respuesta</td></tr>
        <tr><th>4. Producción</th><td>Empieza tras la aprobación y el depósito del 30%; 70% contra copia del conocimiento de embarque</td><td>30–35 días naturales</td></tr>
        <tr><th>5. Envío</th><td>Embalaje, marcas de caja y documentos de exportación; FOB Shenzhen</td><td>—</td></tr>
      </tbody>
    </table>
    </div>

    <h2>Lo que no hacemos</h2>
    <ul>
      <li><strong>Nada por debajo de 150 piezas por modelo y color.</strong> Es el suelo, no una posición de negociación: el lote de tejido y el lote de lavado no se encogen con el pedido.</li>
      <li><strong>Nada de stock reetiquetado.</strong> Cada pedido se corta y se lava a tu especificación; si necesitas 30 piezas la semana que viene, un proveedor de stock es la respuesta honesta.</li>
      <li><strong>Sin afirmaciones GRS, OEKO-TEX, BSCI ni ISO 9001.</strong> Tenemos SMETA 4 pilares (auditoría ZAA600231250), CPSIA GCC de EE. UU. y RoHS, y decimos exactamente eso.</li>
    </ul>
    <p><strong>Referencias SMETA:</strong> auditoría ZAA600231250 · centro ZS1000118641 · empresa ZC5000099737 (informe CAPR disponible bajo petición).</p>

    <h2>Capacidad, para que el pedido pequeño tenga sitio</h2>
    <p>Cuatro líneas de confección y 2.300 m² en Dayong, Zhongshan: unas 90.000 piezas al mes de producción entregable, según el lavado. Los pedidos pequeños se programan junto a los grandes, y eso es lo que hace viable un suelo de 150 piezas en vez de un favor.</p>

    <div class="divider-label">Preguntas frecuentes</div>
    <div class="faq">
      {{FAQ}}
    </div>

    <h2>Guías y páginas relacionadas</h2>
    <ul>
      <li><a href="/es/cuanto-pesa-un-pantalon-vaquero/">Cuánto pesa un pantalón vaquero</a> — guía en español: gramos y libras por talla y su efecto en el flete</li>
      <li><a href="/es/tabla-de-tallas-vaquero/">Tabla de tallas de vaqueros: EU, US, UK y Japón</a> — guía en español: medidas del cuerpo y conversión de tallas</li>
      <li><a href="/private-label/">Private label</a> (en inglés) — etiquetas, parches, hangtags y embalaje</li>
      <li><a href="/low-moq-denim-manufacturer/">Low MOQ denim manufacturing</a> (en inglés) — el mínimo de 150 piezas explicado para compradores</li>
      <li><a href="/moq-sampling-tooling/">MOQ, sampling and tooling</a> (en inglés) — tabla completa de mínimos de fornituras y moldes</li>
    </ul>
  </div></section>

{{FORM}}

  <section class="cta-strip"><div class="wrap">
    <div><h2>Empieza con un modelo de 150 piezas</h2><p>Envía una prenda de referencia o tu tech pack, la curva de tallas y la fecha de lanzamiento. Respondemos en 1 día laborable; la cotización cerrada llega en 2.</p></div>
    <a class="btn btn-ghost" href="#quote">Enviar el brief</a>
  </div></section>
</main>"""
MAIN = MAIN.replace("{{FAQ}}", "".join("<details><summary>%s</summary><p>%s</p></details>" % (q, a) for q, a in FAQ)).replace("{{FORM}}", FORM_SECTION)


def build_page():
    es = rd("es/cuanto-pesa-un-pantalon-vaquero/index.html")
    header = re.search(r'<header class="site-head">.*?</header>', es, re.S).group(0)
    footer = re.search(r'<footer class="site-foot">.*?</footer>', es, re.S).group(0)
    tail = es[es.find("</footer>") + len("</footer>"):]
    ga = re.search(r"<script>\s*\(function\(\)\{\s*window\.dataLayer=.*?</script>", es, re.S).group(0)
    if "evt.js" not in tail:
        tail = tail.replace("</body>", '<script src="/assets/evt.js?v=2" defer></script>\n</body>', 1)
    ld = json.dumps(LD, ensure_ascii=False, separators=(",", ":"))
    head = """<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%s</title>
<meta name="description" content="%s">
<meta name="theme-color" content="#12283f">
<link rel="icon" href="/assets/img/favicon.svg" type="image/svg+xml">
<link rel="canonical" href="%s">
<link rel="alternate" hreflang="es" href="%s">
<link rel="alternate" hreflang="en" href="https://zuoyugarment.com/private-label/">
<link rel="alternate" hreflang="x-default" href="https://zuoyugarment.com/private-label/">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Zuoyu Garment">
<meta property="og:title" content="%s">
<meta property="og:description" content="%s">
<meta property="og:url" content="%s">
<meta property="og:locale" content="es_ES">
<link rel="stylesheet" href="/assets/style.css?v=5">
%s
<script type="application/ld+json">%s</script>
</head>
<body>
""" % (TITLE, META, URL, URL, OG_TITLE, OG_DESC, URL, ga, ld)
    page = head + header + "\n" + MAIN + "\n" + footer + tail
    wr(NEW_REL, page)
    LOG.append("ok      wrote %s (%d bytes)" % (NEW_REL, len(page)))


def main():
    build_page()

    # ---- ES weight guide: internal-link sentence + title CTR
    SENT = ('<p style="margin-top:1.6rem">¿Estás desarrollando tu propia marca de vaqueros? Somos un '
            '<a href="/es/fabricante-de-jeans-marca-privada/">fabricante de jeans de marca privada</a> en Zhongshan, China: '
            'MOQ de 150 piezas por modelo y color, precios FOB Shenzhen publicados con lavado estándar incluido y muestras descontadas del pedido.</p>')
    w = "es/cuanto-pesa-un-pantalon-vaquero/index.html"
    rep(w, "</details>\n  </div></section>\n\n  <section class=\"cta-strip\">",
        "</details>\n    " + SENT + "\n  </div></section>\n\n  <section class=\"cta-strip\">", "ES weight: inline link sentence")
    rep(w, "<title>¿Cuánto pesa un pantalón vaquero? Guía de una fábrica | Zuoyu Garment</title>",
        "<title>¿Cuánto pesa un pantalón vaquero? 580–830 g (12–13 oz) | Zuoyu</title>", "ES weight: title")
    rep(w, '<meta property="og:title" content="¿Cuánto pesa un pantalón vaquero? Guía de una fábrica">',
        '<meta property="og:title" content="¿Cuánto pesa un pantalón vaquero? 580–830 g (12–13 oz)">', "ES weight: og:title")

    # ---- ES size guide: internal-link sentence + title CTR
    s = "es/tabla-de-tallas-vaquero/index.html"
    rep(s, 'para una cotización con tabla de tallas de tu marca, <a href="/contact/">escríbenos</a>.</p>\n  </div></section>',
        'para una cotización con tabla de tallas de tu marca, <a href="/contact/">escríbenos</a>.</p>\n    ' + SENT + '\n  </div></section>',
        "ES size: inline link sentence")
    rep(s, "<title>Tabla de tallas de vaqueros: EU, US, UK y Japón | Zuoyu Garment</title>",
        "<title>Tabla de tallas de vaqueros: EU, US, UK y Japón (cm) | Zuoyu</title>", "ES size: title")
    rep(s, '<meta property="og:title" content="Tabla de tallas de vaqueros: EU, US, UK y Japón">',
        '<meta property="og:title" content="Tabla de tallas de vaqueros: EU, US, UK y Japón (cm)">', "ES size: og:title")

    # ---- reciprocal hreflang on /private-label/
    rep("private-label/index.html",
        '<link rel="canonical" href="https://zuoyugarment.com/private-label/">\n',
        '<link rel="canonical" href="https://zuoyugarment.com/private-label/">\n'
        '<link rel="alternate" hreflang="en" href="https://zuoyugarment.com/private-label/">\n'
        '<link rel="alternate" hreflang="es" href="https://zuoyugarment.com/es/fabricante-de-jeans-marca-privada/">\n'
        '<link rel="alternate" hreflang="x-default" href="https://zuoyugarment.com/private-label/">\n',
        "private-label: reciprocal hreflang")

    # ---- sitemap: +1 URL, bump lastmod
    now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S+00:00")
    sm = rd("sitemap.xml")
    if URL not in sm:
        sm = sm.replace("</urlset>",
                        "  <url><loc>%s</loc><lastmod>%s</lastmod><changefreq>monthly</changefreq><priority>0.8</priority></url>\n</urlset>" % (URL, now))
    sm, k = re.subn(r"(<lastmod>)[^<]*(</lastmod>)", lambda m: m.group(1) + now + m.group(2), sm)
    wr("sitemap.xml", sm)
    LOG.append("ok      sitemap: %d urls, lastmod %s (%d)" % (sm.count("<loc>"), now, k))

    print("\n".join(LOG))
    print("\nMISSING:", len([l for l in LOG if l.startswith("MISSING")]))

    # ================= verification =================
    print("\n-- checks --")
    pg = rd(NEW_REL)
    print("page bytes:", len(pg), "| title:", re.search(r"<title>(.*?)</title>", pg).group(1))
    print("meta len:", len(re.search(r'<meta name="description" content="([^"]*)"', pg).group(1)))
    print("canonical:", re.findall(r'<link rel="canonical"[^>]*>', pg))
    print("hreflang:", re.findall(r'<link rel="alternate" hreflang="[^"]*"[^>]*>', pg))
    print("html lang:", re.findall(r'<html[^>]*>', pg)[:1], "| evt.js:", "evt.js" in pg, "| form:", 'id="adq-form"' in pg, "| quote_submit:", "quote_submit" in pg)
    try:
        ld = json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', pg, re.S).group(1))
        print("JSON-LD OK:", [g.get("@type") for g in ld["@graph"]], "| FAQ:", len([g for g in ld["@graph"] if g.get("@type") == "FAQPage"][0]["mainEntity"]))
    except Exception as e:
        print("JSON-LD ERROR:", e)
    print("links in main: new->", sorted(set(re.findall(r'href="(/[^"#]*)"', pg[pg.find("<main"):pg.find("</main>")])))[:12])
    wg = rd("es/cuanto-pesa-un-pantalon-vaquero/index.html")
    sg = rd("es/tabla-de-tallas-vaquero/index.html")
    print("ES weight: sentence:", "fabricante de jeans de marca privada" in wg and "/es/fabricante-de-jeans-marca-privada/" in wg, "| title:", re.search(r"<title>(.*?)</title>", wg).group(1))
    print("ES size:   sentence:", "fabricante de jeans de marca privada" in sg and "/es/fabricante-de-jeans-marca-privada/" in sg, "| title:", re.search(r"<title>(.*?)</title>", sg).group(1))
    pl = rd("private-label/index.html")
    print("PL alternates:", re.findall(r'<link rel="alternate" hreflang="[^"]*"[^>]*>', pl))
    print("sitemap urls:", rd("sitemap.xml").count("<loc>"), "| es new in sitemap:", URL in rd("sitemap.xml"))
    for bad in ("vuestro", "Podéis", "13.97", "19.12", "16.57", "22.70", "14.80", "18.80", "12.50", "14.50", "2,100", "2,900", "90,000", "2,000"):
        if bad in pg:
            print("  ! copy-format leftover:", bad)
    return 0


if __name__ == "__main__":
    sys.exit(main())
