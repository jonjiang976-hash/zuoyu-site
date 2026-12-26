# -*- coding: utf-8 -*-
"""
P11: French landing page /fr/fabricant-de-jeans-marque-privee/ (copy: 法语落地页文案.md, 2026-12-26).
One page merging marque privée + MOQ 150, mirroring the Spanish page.

- New page: <html lang="fr">, self canonical, hreflang fr=self / en=/private-label/ / x-default=/private-label/;
  /private-label/ gets a reciprocal fr alternate (cluster now en/es/fr/x-default).
- Footer: "Français — marque privée" link; nav language switch FR goes to the new page (title "Page en français").
- Price table includes "Denim ajouré (eyelet) — USD 17,65–23,53"; FAQ price list too (visible + schema).
- French weight guide /fr/combien-pese-un-jean/: inline link sentence before CTA; title gets numbers (CTR).
- Sitemap: +1 URL -> 50.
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
URL = "https://zuoyugarment.com/fr/fabricant-de-jeans-marque-privee/"
NEW_REL = "fr/fabricant-de-jeans-marque-privee/index.html"
FRW = "fr/combien-pese-un-jean/index.html"


def rd(rel):
    return io.open(os.path.join(ROOT, rel), encoding="utf-8", errors="ignore").read()


def wr(rel, t):
    os.makedirs(os.path.dirname(os.path.join(ROOT, rel)) or ".", exist_ok=True)
    io.open(os.path.join(ROOT, rel), "w", encoding="utf-8", newline="\n").write(t)


def rep(rel, old, new, label=""):
    t = rd(rel)
    if old not in t:
        LOG.append("MISSING %-46s %s" % (rel, (label or old)[:52]))
        return 0
    wr(rel, t.replace(old, new))
    LOG.append("ok      %-46s %s" % (rel, (label or old)[:48]))
    return 1


import glob

TITLE = "Fabricant de jeans en marque privée — MOQ 150 pièces | Zuoyu"
META = ("Jeans en marque privée dès 150 pièces par modèle et coloris : prix FOB Shenzhen avec délavage standard inclus, "
        "échantillons déduits et usine auditée SMETA.")
OG_TITLE = "Fabricant de jeans en marque privée — MOQ 150 pièces"
OG_DESC = ("Fabrication de jeans en marque privée dès 150 pièces par modèle et par coloris. Prix FOB Shenzhen publiés, "
           "délavage standard inclus, échantillons déduits de la commande.")

FAQ = [
    ("Quel est votre minimum de commande ?",
     "150 pièces par modèle et par coloris. Un modèle en un coloris fait 150 pièces ; deux coloris du même modèle font 300, car chaque coloris est son propre lot de tissu et de délavage. Les tailles se mélangent librement dans les 150."),
    ("Pouvez-vous faire 50 ou 100 pièces ?",
     "Non pour une série de production. En dessous de 150, le lot de tissu, le placement de coupe et le lot de délavage cessent de fonctionner, et le coût par pièce ne ressemble plus au prix publié. En dessous de 150, nous pouvons seulement coter un échantillon ; si vous avez besoin de moins, la voie réaliste est le stock avec votre étiquette — nous ne le vendons pas."),
    ("Combien coûte une commande de 150 pièces ?",
     "Au prix jeans femme de USD 13,97–19,12 par pièce, env. USD 2 100–2 900 FOB Shenzhen délavage standard inclus, plus l'échantillon (USD 45 simple ou USD 100 avec nouveau délavage, déduit de la commande) et les fournitures personnalisées. Homme USD 18–26, vestes USD 16,57–22,70, chemises USD 14,80–18,80, robes et jupes USD 14–19, denim ajouré USD 17,65–23,53, shorts USD 12,50–14,50. Le devis ferme prend 2 jours ouvrés."),
    ("Le prix inclut-il le délavage ?",
     "Oui : les prix publiés incluent le délavage standard (stone, enzyme, moustaches laser, ozone), présenté en ligne propre dans le devis écrit. Le délavage lourd et le travail manuel sont cotés séparément."),
    ("Combien de temps prend la première commande ?",
     "Environ 7–9 semaines : 2 jours ouvrés de devis, 7–10 jours ouvrés d'échantillon simple (15–20 avec nouveau délavage) et 30–35 jours calendaires de production après approbation de l'échantillon et acompte de 30 %."),
    ("Comment commencer ?",
     "Envoyez votre référence ou dossier technique via le formulaire ou par e-mail, avec tailles et quantité indicative. Nous répondons sous 1 jour ouvré et le devis ferme arrive sous 2."),
]

LD = {
    "@context": "https://schema.org",
    "@graph": [
        {"@type": "Service", "name": "Fabricant de jeans en marque privée (MOQ 150 pièces)",
         "serviceType": "Fabrication de jeans et de denim en marque privée dès 150 pièces par modèle et par coloris",
         "provider": {"@id": "https://zuoyugarment.com/#organization"},
         "areaServed": ["France", "Belgium", "Switzerland", "Canada", "United States", "United Kingdom", "European Union"],
         "url": URL,
         "description": "Fabrication de jeans en marque privée dès 150 pièces par modèle et coloris : échantillons dès USD 45, production en 30–35 jours calendaires, FOB Shenzhen, délavage standard inclus.",
         "inLanguage": "fr"},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Accueil", "item": "https://zuoyugarment.com/"},
            {"@type": "ListItem", "position": 2, "name": "Private label", "item": "https://zuoyugarment.com/private-label/"},
            {"@type": "ListItem", "position": 3, "name": "Fabricant de jeans en marque privée", "item": URL}]},
        {"@type": "FAQPage", "inLanguage": "fr", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]},
    ],
}

FORM_STYLE = """<style>
.adq-grid{display:grid;grid-template-columns:1fr 1.15fr;gap:2rem;align-items:start}
@media(max-width:820px){.adq-grid{grid-template-columns:1fr}}
.adq-list{margin:.4rem 0 0;padding-left:1.1rem}
.adq-list li{margin:.35rem 0}
.answer::before{content:"Réponse courte"}
.fact-table.fr-compare th{width:auto}
.fact-table.fr-compare thead th{font-size:.8rem;color:var(--ink-3);letter-spacing:.02em}
@media(max-width:700px){.fr-table-wrap table{min-width:560px}}
</style>"""

FORM_SECTION = """<style>
.adq-grid{display:grid;grid-template-columns:1fr 1.15fr;gap:2rem;align-items:start}
@media(max-width:820px){.adq-grid{grid-template-columns:1fr}}
.adq-list{margin:.4rem 0 0;padding-left:1.1rem}
.adq-list li{margin:.35rem 0}
</style>
<section id="quote"><div class="wrap">
      <div class="section-head">
        <span class="kicker">Devis</span>
        <h2>Envoyez votre brief de première commande</h2>
        <p>Indiquez-nous le modèle, la quantité et la date de lancement visée. Nous répondons sous 1 jour ouvré ; le devis ferme — produit, délavage, fournitures et moules en lignes séparées — arrive sous 2 jours ouvrés.</p>
      </div>
      <div class="adq-grid">
        <div>
          <ul class="adq-list">
            <li><strong>MOQ 150 pièces</strong> par modèle et par coloris — 2 coloris = 300, 3 = 450</li>
            <li><strong>Échantillon USD 45</strong> simple (7–10 jours ouvrés) ou <strong>USD 100</strong> avec nouveau délavage (15–20) ; le premier par modèle est déduit de la commande</li>
            <li><strong>Production 30–35 jours calendaires</strong> après approbation et acompte de 30 % ; 30/70, FOB Shenzhen</li>
            <li><strong>Prix :</strong> jeans femme dès USD 13,97 · homme USD 18–26 · chemises USD 14,80–18,80 · vestes USD 16,57–22,70 · denim ajouré USD 17,65–23,53 · shorts USD 12,50–14,50</li>
            <li><strong>Fournitures :</strong> boutons, étiquettes tissées et hangtags dès 2 000 pièces ; patchs cuir 150 par design, combinables entre coloris et modèles ; moules 5–7 jours ouvrés</li>
          </ul>
          <p class="note"><strong>Vous avez un dossier technique ?</strong> Envoyez-le directement à <a href="mailto:sales2zuoyu@aliyun.com">sales2zuoyu@aliyun.com</a> ou WhatsApp <a href="https://wa.me/8613827005889">+86 138 2700 5889</a>. Une pièce de référence ou quelques photos suffisent pour commencer ; pas besoin d'équipe de design.</p>
        </div>
        <form class="form" id="adq-form" action="/api/inquiry" method="post" novalidate>
          <div class="field">
            <label for="adq-name">Nom <span class="req">*</span></label>
            <input id="adq-name" name="name" type="text" autocomplete="name" required>
          </div>
          <div class="field-row">
            <div class="field">
              <label for="adq-email">E-mail <span class="req">*</span></label>
              <input id="adq-email" name="email" type="email" autocomplete="email" required inputmode="email">
            </div>
            <div class="field">
              <label for="adq-company">Entreprise</label>
              <input id="adq-company" name="company" type="text" autocomplete="organization">
            </div>
          </div>
          <div class="field">
            <label for="adq-qty">Quantité</label>
            <input id="adq-qty" name="quantity" type="text" placeholder="p. ex. 150 pièces, 1 modèle, 2 coloris">
          </div>
          <div class="field">
            <label for="adq-brief">Brief <span class="req">*</span></label>
            <textarea id="adq-brief" name="brief" rows="4" placeholder="Modèle (ou une référence), courbe de tailles, tissu/délavage, prix cible et date de lancement. Deux lignes suffisent."></textarea>
          </div>
          <input type="text" name="_hp" id="adq-hp" autocomplete="off" tabindex="-1" style="position:absolute;left:-9999px" aria-hidden="true">
          <button class="btn" type="submit" id="adq-btn">Envoyer le brief</button>
          <p id="adq-msg" class="note" role="status" hidden></p>
          <p id="adq-done" class="note" hidden><strong>Merci — nous avons bien reçu votre brief.</strong> Nous répondons sous 1 jour ouvré (heure de Chine, du lundi au samedi).</p>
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
    if(!name||!email||!brief){ err("Complétez votre nom, votre e-mail et le brief, s'il vous plaît."); return; }
    if(!/^[^\\s@]+@[^\\s@]+\\.[^\\s@]+$/.test(email)){ err("Cet e-mail ne semble pas correct — vérifiez-le, s'il vous plaît."); return; }
    if(brief.length<6){ err("Ajoutez un brief court (au moins 6 caractères) ; deux lignes suffisent."); return; }
    var payload={name:name,company:v('adq-company'),email:email,country:'',whatsapp:'',category:'',quantity:v('adq-qty'),brief:brief,_hp:v('adq-hp'),page:location.href};
    msg.textContent="Envoi…"; msg.hidden=false; btn.disabled=true; btn.textContent="Envoi…";
    fetch('/api/inquiry',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(payload)})
      .then(function(r){ if(!r.ok) throw new Error('HTTP '+r.status); return r.json(); })
      .then(function(j){ if(!j||!j.ok) throw new Error('rejected');
        f.hidden=true; if(done) done.hidden=false;
        if(window.zyEvt) window.zyEvt('quote_submit');
      })
      .catch(function(){
        err("Impossible d'envoyer depuis ici. Écrivez à sales2zuoyu@aliyun.com ou WhatsApp +86 138 2700 5889 — le brief nous parvient quand même.");
        btn.disabled=false; btn.textContent="Envoyer le brief";
      });
  });
})();
</script>"""

MAIN = FORM_STYLE + """
<main>
  <div class="wrap"><nav class="crumbs" aria-label="Fil d'Ariane"><a href="/">Accueil</a><span>/</span><a href="/private-label/">Private label</a><span>/</span>Fabricant de jeans en marque privée</nav></div>
  <div class="page-head"><div class="wrap">
    <p class="eyebrow">Marque privée · MOQ 150 pièces</p>
    <h1>Fabricant de jeans en marque privée, dès 150 pièces</h1>
    <p class="lede" style="max-width:70ch">150 pièces par modèle et par coloris, c'est la plus petite commande que nous produisons : un modèle, un coloris, un délavage, avec la courbe de tailles complète. Assez pour tester une coupe avant d'engager du stock, et assez pour que le lot de tissu, le placement de coupe et le lot de délavage fonctionnent comme ils doivent. Sur cette page : ce que le minimum comprend, ce qu'il coûte et comment se déroule votre premier modèle.</p>
  </div></div>

  <section><div class="wrap">
    <div class="answer">
      <p><strong>Réponse courte :</strong> notre minimum est de <strong>150 pièces par modèle et par coloris</strong> (deux coloris = 300 pièces). Un modèle simple s'échantillonne en 7–10 jours ouvrés pour USD 45, déduit de la commande ferme ; un nouveau délavage prend 15–20 jours ouvrés et coûte USD 100. La production prend 30–35 jours calendaires après approbation de l'échantillon et acompte de 30 %, FOB Shenzhen, délavage standard inclus dans les prix publiés.</p>
    </div>

    <h2>Ce que « marque privée » veut dire ici</h2>
    <p>Votre modèle est développé à partir de votre référence, de votre dossier technique ou de notre base — ce n'est pas du stock avec votre étiquette cousue dessus. La coupe, le tableau de mesures et le standard de délavage sont scellés sur l'échantillon, et la production reproduit exactement cela.</p>
    <div class="table-scroll fr-table-wrap">
    <table class="fact-table fr-compare">
      <thead><tr><th></th><th>Stock réétiqueté</th><th>Production Zuoyu dès 150 pièces</th></tr></thead>
      <tbody>
        <tr><th>Le produit</th><td>Modèle de stock existant, votre étiquette ajoutée</td><td>Votre modèle, développé selon vos spécifications</td></tr>
        <tr><th>Coupe et délavage</th><td>Ceux déjà en entrepôt</td><td>Votre tableau de mesures et votre délavage, scellés sur échantillon</td></tr>
        <tr><th>Prix</th><td>À la pièce, délavage déjà décidé</td><td>Prix publiés FOB Shenzhen, délavage standard inclus</td></tr>
        <tr><th>Audit</th><td>Rarement déclaré</td><td>SMETA 4 piliers, référence publiée ci-dessous</td></tr>
      </tbody>
    </table>
    </div>
    <p>150 n'est pas le chiffre le plus bas d'Internet. C'est le chiffre le plus bas auquel votre propre modèle de denim, avec votre délavage, sort d'une vraie ligne de production à un prix publié.</p>

    <h2>Pourquoi le minimum est de 150, par modèle et par coloris</h2>
    <p>Trois contraintes fixes fixent le minimum, et aucune n'est la vitesse de confection :</p>
    <ul>
      <li><strong>Lots de tissu.</strong> Les tisseurs vendent par rouleau et par bain de teinture. En dessous d'un petit lot, ils ne lancent pas le métier, et acheter en stock limite vos options de délavage.</li>
      <li><strong>Placements de coupe.</strong> Un placement dispose plusieurs tailles sur le tissu à la fois. À 150 pièces, cela fait un ou deux matelas efficaces ; à 40, la perte par pièce grimpe fortement.</li>
      <li><strong>Lots de délavage.</strong> Stone, enzyme, laser et ozone fonctionnent par lots dans notre propre laverie. Un coloris plus petit qu'un lot consomme quand même un lot — c'est pourquoi le minimum est par modèle <strong>et par coloris</strong>, et deux coloris du même modèle font 300 pièces, pas 150 réparties.</li>
    </ul>

    <h2>Ce que coûte une commande de 150 pièces</h2>
    <p>Indicatif : le poids du tissu, les étapes de délavage et les fournitures font bouger le prix. Le devis ferme sur votre référence prend 2 jours ouvrés.</p>
    <div class="table-scroll">
    <table class="fact-table">
      <thead><tr><th>Poste</th><th>Coût indicatif</th></tr></thead>
      <tbody>
        <tr><th>Jeans femme, 150 pièces</th><td>USD 13,97–19,12 par pièce → env. <strong>USD 2 100–2 900</strong> FOB Shenzhen, délavage standard inclus</td></tr>
        <tr><th>Jeans homme</th><td>USD 18–26 par pièce</td></tr>
        <tr><th>Vestes en jean</th><td>USD 16,57–22,70 par pièce</td></tr>
        <tr><th>Chemises en jean</th><td>USD 14,80–18,80 par pièce</td></tr>
        <tr><th>Robes et jupes</th><td>USD 14–19 par pièce</td></tr>
        <tr><th>Denim ajouré (eyelet)</th><td>USD 17,65–23,53 par pièce</td></tr>
        <tr><th>Shorts</th><td>USD 12,50–14,50 par pièce</td></tr>
        <tr><th>Échantillon, un modèle</th><td>USD 45 simple (7–10 jours ouvrés) ou USD 100 avec nouveau délavage (15–20 jours ouvrés) ; le premier échantillon par modèle est déduit de la commande</td></tr>
        <tr><th>Étiquettes tissées personnalisées</th><td>Minimum 2 000 pièces ; USD 50 par tranche de 2 000, le surplus est conservé pour les réassorts</td></tr>
        <tr><th>Patch cuir / jacron</th><td>150 pièces par design, combinables entre coloris et modèles ; moule USD 30 par design</td></tr>
        <tr><th>Boutons personnalisés</th><td>2 000 pièces par design ; moule USD 80 par design</td></tr>
        <tr><th>Étiquettes cartonnées (hangtags)</th><td>Minimum 2 000 pièces ; cotées par design, sans moule</td></tr>
      </tbody>
    </table>
    </div>
    <p>Fret, droits de douane et étiquetage local sont en sus. Tous les prix de produits sont FOB Shenzhen et incluent le délavage standard (stone, enzyme, moustaches laser, ozone) ; le délavage lourd et le travail manuel sont cotés en ligne séparée dans le devis écrit. Les moules de fournitures prennent 5–7 jours ouvrés, sont un paiement unique et ne sont pas déduits de la commande. Les fournitures de marque sont cotées séparément du prix du produit.</p>

    <h2>Garder la première commande petite</h2>
    <ol>
      <li><strong>Un modèle, un coloris, un délavage.</strong> Ce qui multiplie le minimum, c'est le coloris, pas les tailles : toute courbe totalisant 150 pièces convient. Ajoutez le deuxième coloris au réassort, la coupe déjà prouvée.</li>
      <li><strong>Commencez avec des fournitures de stock.</strong> Boutons, rivets et étiquettes de stock n'ont pas de minimum. Ajoutez votre étiquette tissée et votre patch quand le modèle se répète ; le patch ne demande que 150 par design et se combine entre coloris et modèles.</li>
      <li><strong>Choisissez d'abord un délavage standard.</strong> Stone, enzyme, laser et ozone sont dans le prix publié. Gardez le développement vintage lourd pour le modèle qui s'est déjà vendu.</li>
      <li><strong>Échantillonnez une fois, bien.</strong> Envoyez une pièce de référence ou un vrai dossier technique et validez le standard de délavage sur l'échantillon. Chaque tour d'échantillon supplémentaire coûte plus de calendrier que d'argent.</li>
    </ol>

    <h2>Comment se déroule une commande</h2>
    <div class="table-scroll fr-table-wrap">
    <table class="fact-table fr-compare">
      <thead><tr><th>Étape</th><th>Ce qui se passe</th><th>Délai</th></tr></thead>
      <tbody>
        <tr><th>1. Brief et devis</th><td>Votre référence, tailles et quantité ; réponse sous 1 jour ouvré, devis ferme sous 2</td><td>2 jours ouvrés</td></tr>
        <tr><th>2. Échantillon</th><td>Un échantillon par modèle avec rapport de mesures et photos en lumière naturelle</td><td>7–10 jours ouvrés simple ; 15–20 avec nouveau délavage</td></tr>
        <tr><th>3. Approbation</th><td>Vous validez coupe et délavage ; le standard de délavage est scellé</td><td>Selon votre retour</td></tr>
        <tr><th>4. Production</th><td>Démarre après approbation et acompte de 30 % ; 70 % contre copie du connaissement</td><td>30–35 jours calendaires</td></tr>
        <tr><th>5. Expédition</th><td>Emballage, marques de carton et documents d'exportation ; FOB Shenzhen</td><td>—</td></tr>
      </tbody>
    </table>
    </div>

    <h2>Ce que nous ne faisons pas</h2>
    <ul>
      <li><strong>Rien en dessous de 150 pièces par modèle et par coloris.</strong> C'est le plancher, pas une position de négociation : le lot de tissu et le lot de délavage ne rétrécissent pas avec la commande.</li>
      <li><strong>Pas de stock réétiqueté.</strong> Chaque commande est coupée et délavée selon vos spécifications ; si vous avez besoin de 30 pièces la semaine prochaine, un fournisseur de stock est la réponse honnête.</li>
      <li><strong>Aucune allégation GRS, OEKO-TEX, BSCI ni ISO 9001.</strong> Nous avons SMETA 4 piliers (audit ZAA600231250), CPSIA GCC américain et RoHS, et nous disons exactement cela.</li>
    </ul>
    <p><strong>Références SMETA :</strong> audit ZAA600231250 · site ZS1000118641 · société ZC5000099737 (rapport CAPR disponible sur demande).</p>

    <h2>Capacité, pour que la petite commande ait sa place</h2>
    <p>Quatre lignes de confection et 2 300 m² à Dayong, Zhongshan : environ 90 000 pièces par mois de production livrable, selon le délavage. Les petites commandes sont programmées aux côtés des grandes, et c'est ce qui rend un plancher de 150 pièces viable plutôt qu'une faveur.</p>

    <div class="divider-label">Questions fréquentes</div>
    <div class="faq">
      {{FAQ}}
    </div>

    <h2>Guides et pages liées</h2>
    <ul>
      <li><a href="/fr/combien-pese-un-jean/">Combien pèse un jean ?</a> — guide en français : grammes et livres par taille, et leur effet sur le fret</li>
      <li><a href="/es/fabricante-de-jeans-marca-privada/">Fabricante de jeans de marca privada</a> — page équivalente en espagnol</li>
      <li><a href="/private-label/">Private label</a> (en anglais) — étiquettes, patchs, hangtags et emballage</li>
      <li><a href="/low-moq-denim-manufacturer/">Low MOQ denim manufacturing</a> (en anglais) — le minimum de 150 pièces expliqué</li>
      <li><a href="/moq-sampling-tooling/">MOQ, sampling and tooling</a> (en anglais) — tableau complet des minimums de fournitures et des moules</li>
    </ul>
  </div></section>

{{FORM}}

  <section class="cta-strip"><div class="wrap">
    <div><h2>Commencez avec un modèle de 150 pièces</h2><p>Envoyez une pièce de référence ou votre dossier technique, la courbe de tailles et la date de lancement. Nous répondons sous 1 jour ouvré ; le devis ferme arrive sous 2.</p></div>
    <a class="btn btn-ghost" href="#quote">Envoyer le brief</a>
  </div></section>
</main>"""
MAIN = MAIN.replace("{{FAQ}}", "".join("<details><summary>%s</summary><p>%s</p></details>" % (q, a) for q, a in FAQ)).replace("{{FORM}}", FORM_SECTION)


def global_changes():
    # footer: add "Français — marque privée" after "Français — poids du jean"
    OLD_F = ('<a href="/fr/combien-pese-un-jean/">Fran&ccedil;ais &mdash; poids du jean</a> &middot; '
             '<a href="/nl/hoe-zwaar-is-een-spijkerbroek/">')
    NEW_F = ('<a href="/fr/combien-pese-un-jean/">Fran&ccedil;ais &mdash; poids du jean</a> &middot; '
             '<a href="/fr/fabricant-de-jeans-marque-privee/">Fran&ccedil;ais &mdash; marque priv&eacute;e</a> &middot; '
             '<a href="/nl/hoe-zwaar-is-een-spijkerbroek/">')
    OLD_NAV = '<a href="/fr/combien-pese-un-jean/" hreflang="fr" lang="fr" title="Guide en français">FR</a>'
    NEW_NAV = '<a href="/fr/fabricant-de-jeans-marque-privee/" hreflang="fr" lang="fr" title="Page en français">FR</a>'
    nf = nn = np = 0
    for f in glob.glob(os.path.join(ROOT, "**", "*.html"), recursive=True):
        t = io.open(f, encoding="utf-8", errors="ignore").read()
        o = t
        if OLD_F in t:
            t = t.replace(OLD_F, NEW_F); nf += 1
        if OLD_NAV in t:
            t = t.replace(OLD_NAV, NEW_NAV); nn += 1
        if t != o:
            io.open(f, "w", encoding="utf-8", newline="\n").write(t); np += 1
    LOG.append("ok      footer 'Français — marque privée' on %d pages | nav FR -> new page on %d pages (%d changed)" % (nf, nn, np))

    # FR weight guide: inline sentence + title numbers
    SENT = ('<p style="margin-top:1.6rem">Vous développez votre propre marque de jeans ? Nous sommes un '
            '<a href="/fr/fabricant-de-jeans-marque-privee/">fabricant de jeans en marque privée</a> à Zhongshan, en Chine : '
            'MOQ de 150 pièces par modèle et par coloris, prix FOB Shenzhen publiés délavage standard inclus et échantillons déduits de la commande.</p>')
    rep(FRW, '</details>\n  </div></section>\n\n  <section class="cta-strip">',
        '</details>\n    ' + SENT + '\n  </div></section>\n\n  <section class="cta-strip">', "FR weight: inline link sentence")
    rep(FRW, "<title>Combien pèse un jean ? Guide d'une usine | Zuoyu Garment</title>",
        "<title>Combien pèse un jean ? 580–830 g (12–13 oz) | Zuoyu</title>", "FR weight: title")
    rep(FRW, '<meta property="og:title" content="Combien pèse un jean ? Guide d\'une usine">',
        '<meta property="og:title" content="Combien pèse un jean ? 580–830 g (12–13 oz)">', "FR weight: og:title")


def build_page():
    frw = rd(FRW)
    header = re.search(r'<header class="site-head">.*?</header>', frw, re.S).group(0)
    footer = re.search(r'<footer class="site-foot">.*?</footer>', frw, re.S).group(0)
    tail = frw[frw.find("</footer>") + len("</footer>"):]
    ga = re.search(r"<script>\s*\(function\(\)\{\s*window\.dataLayer=.*?</script>", frw, re.S).group(0)
    if "evt.js" not in tail:
        tail = tail.replace("</body>", '<script src="/assets/evt.js?v=2" defer></script>\n</body>', 1)
    ld = json.dumps(LD, ensure_ascii=False, separators=(",", ":"))
    head = """<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%s</title>
<meta name="description" content="%s">
<meta name="theme-color" content="#12283f">
<link rel="icon" href="/assets/img/favicon.svg" type="image/svg+xml">
<link rel="canonical" href="%s">
<link rel="alternate" hreflang="fr" href="%s">
<link rel="alternate" hreflang="en" href="https://zuoyugarment.com/private-label/">
<link rel="alternate" hreflang="x-default" href="https://zuoyugarment.com/private-label/">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Zuoyu Garment">
<meta property="og:title" content="%s">
<meta property="og:description" content="%s">
<meta property="og:url" content="%s">
<meta property="og:locale" content="fr_FR">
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
    global_changes()
    build_page()

    # private-label: add fr alternate (cluster en/es/fr/x-default)
    rep("private-label/index.html",
        '<link rel="alternate" hreflang="es" href="https://zuoyugarment.com/es/fabricante-de-jeans-marca-privada/">\n<link rel="alternate" hreflang="x-default" href="https://zuoyugarment.com/private-label/">',
        '<link rel="alternate" hreflang="es" href="https://zuoyugarment.com/es/fabricante-de-jeans-marca-privada/">\n<link rel="alternate" hreflang="fr" href="https://zuoyugarment.com/fr/fabricant-de-jeans-marque-privee/">\n<link rel="alternate" hreflang="x-default" href="https://zuoyugarment.com/private-label/">',
        "private-label: fr alternate")

    # sitemap +1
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

    # ---------- verify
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
    print("eyelet row:", "<th>Denim ajouré (eyelet)</th><td>USD 17,65–23,53 par pièce</td>" in pg, "| FAQ eyelet count:", pg.count("denim ajouré USD 17,65–23,53"))
    print("links in main:", sorted(set(re.findall(r'href="(/[^"#]*)"', pg[pg.find("<main"):pg.find("</main>")])))[:12])
    fr = rd(FRW)
    print("FR weight: sentence:", "fabricant de jeans en marque privée" in fr and "/fr/fabricant-de-jeans-marque-privee/" in fr, "| title:", re.search(r"<title>(.*?)</title>", fr).group(1))
    pl = rd("private-label/index.html")
    print("PL alternates:", re.findall(r'<link rel="alternate" hreflang="([^"]+)"', pl))
    pages = glob.glob(os.path.join(ROOT, "**", "*.html"), recursive=True)
    allt = [io.open(f, encoding="utf-8", errors="ignore").read() for f in pages]
    print("footer FR-marque-privee pages:", sum(1 for t in allt if 'href="/fr/fabricant-de-jeans-marque-privee/">Fran&ccedil;ais &mdash; marque priv&eacute;e</a>' in t))
    print("nav FR->new pages:", sum(1 for t in allt if 'href="/fr/fabricant-de-jeans-marque-privee/" hreflang="fr" lang="fr" title="Page en français">FR</a>' in t), "| old FR anchor left:", sum(1 for t in allt if '<a href="/fr/combien-pese-un-jean/" hreflang="fr" lang="fr" title="Guide en français">FR</a>' in t))
    print("sitemap urls:", rd("sitemap.xml").count("<loc>"), "| new in sitemap:", URL in rd("sitemap.xml"))
    for bad in ("votre commande ?", "Pouvez-vous", "13.97", "19.12", "16.57", "14.80", "12.50", "90,000", "2,000", "EUR "):
        if bad in pg:
            print("  ! copy-format check:", bad)
    return 0


if __name__ == "__main__":
    sys.exit(main())
