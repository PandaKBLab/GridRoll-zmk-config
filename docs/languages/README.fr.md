# GridRoll

[English](../../README.md) · [简体中文](../../README.zh-CN.md) · [日本語](../../README.ja.md) · [Deutsch](../../README.de.md) · **Français** · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md) · [한국어](README.ko.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Polski](README.pl.md)

Micrologiciel ZMK pour le PandaKB GridRoll à 47 touches, avec encodeur à gauche, trackball PAW3222 à droite, USB et Bluetooth. **La moitié droite se connecte à l’ordinateur sous le nom GridRoll. La gauche se connecte sans fil à la droite.** Ce dépôt fournit le micrologiciel et sa documentation.

[Disposition par défaut et prise en main](#default-keymap)

## Téléchargement et mise à jour

Ouvrez une exécution réussie dans [GitHub Actions](https://github.com/PandaKBLab/GridRoll-zmk-config/actions/workflows/build.yml) et téléchargez l’unique archive **GridRoll-firmware**. Elle contient trois fichiers UF2.

- `GridRoll-left.uf2`
- `GridRoll-right.uf2`
- `GridRoll-settings-reset.uf2`

Installez le fichier gauche ou droit sur la moitié correspondante. **Réservez settings-reset à l’effacement des réglages et des appairages.** Une mise à jour normale les conserve. Pour un module E73/nRF52840 neuf, suivez la procédure de [première installation](../first-flash.md). Les archives sont conservées 30 jours.

<a name="default-keymap"></a>

## Disposition par défaut

<a name="quick-start"></a>

### Prise en main

| Action | Touches à utiliser |
| --- | --- |
| Utiliser les quatre flèches | Maintenez **Fn** à droite, à côté d’Entrée, et appuyez brièvement sur **M / , / . / /** à droite pour **← / ↓ / ↑ / →**. |
| Saisir des chiffres et des symboles | Maintenez **Symbols**, à gauche de la barre d’espace gauche. Les chiffres **1–0** sont sur la rangée de repos, les symboles sur la première et la troisième rangée. |
| Changer d’appareil Bluetooth | Maintenez **Fn** à droite et appuyez sur **A / S / D / F / G** à gauche pour choisir le profil **0–4**. |
| Cliquer avec le clavier | Bougez la boule, puis appuyez sur **J** ou **K** à droite pour un clic gauche ou droit. Pour activer Mouse manuellement, maintenez Fn, appuyez sur le **B** gauche, puis relâchez Fn. Appuyez sur **Échap** à gauche pour quitter. |
| Déplacer le pointeur avec précision | Dans Mouse, maintenez la touche à la position de l’espace gauche en bougeant la boule. La vitesse passe au quart jusqu’au relâchement. |
| Faire défiler avec la boule | Bougez la boule en maintenant **Fn** à droite depuis Base ou **M** à droite depuis Mouse. |

La base utilise QWERTY. Le clavier propose huit couches. L0–L3 sont configurées et L4–L7 sont éditables, avec des touches et un encodeur sans action par défaut.

[0 · Base (QWERTY)](#layer-0) · [1 · Souris](#layer-1) · [2 · Symboles](#layer-2) · [3 · Fonctions](#layer-3) · [4 · Couche personnalisée 4](#layer-4) · [5 · Couche personnalisée 5](#layer-5) · [6 · Couche personnalisée 6](#layer-6) · [7 · Couche personnalisée 7](#layer-7) · [Combinaisons](#combos) · [Macros](#macros) · [Autres fonctions des touches](#other-key-behaviors)

Un libellé simple indique l’action à la pression. `Hold L2/L3` active la couche tant que la touche reste enfoncée, `Go L0/L1` bascule à la pression, `TRNS` transmet à la prochaine couche active inférieure et `—` indique l’absence d’action. Les petits chiffres repèrent les positions physiques. Le cercle représente l’ouverture du trackball.

[Affectations exactes](../keymap.md)

Les dispositions enregistrées priment sur les valeurs d’usine. Pour adopter ces valeurs, relevez d’abord vos affectations, puis utilisez **Restore Stock Settings** pour la disposition dans ZMK Studio et enregistrez. Les appairages sont conservés. DYA gère séparément les réglages de l’encodeur. Les valeurs d’usine sont le défilement en L0–L2, le volume en L3 et aucune action en L4–L7.

<a name="layer-0"></a>

### 0 · Base (QWERTY)

Active au démarrage. Espace à gauche et Entrée à droite sont des touches ordinaires. Les flèches gauche, bas et droite sont en bas à droite.

![L0 · Base (QWERTY)](../keymap/layer-0.svg)

<a name="layer-1"></a>

### 1 · Souris

Bougez la boule après le délai de protection de frappe ou maintenez Fn et appuyez sur B. Échap revient à Base.

![L1 · Souris](../keymap/layer-1.svg)

<a name="layer-2"></a>

### 2 · Symboles

Maintenez Symbols à gauche de l’espace gauche. La rangée de repos saisit les chiffres.

![L2 · Symboles](../keymap/layer-2.svg)

<a name="layer-3"></a>

### 3 · Fonctions

Maintenez Fn à droite d’Entrée. Dans Mouse, maintenez M pour faire défiler avec la boule. La rangée supérieure envoie F1 à F12.

![L3 · Fonctions](../keymap/layer-3.svg)

<a name="layer-4"></a>

### 4 · Couche personnalisée 4

Dans ZMK Studio, affectez les touches de la couche, puis choisissez **Momentary Layer** et son numéro sur une touche accessible de Base. Enregistrez et maintenez cette touche pour accéder à la couche. Dans le code source, utilisez `&mo 4` à `&mo 7`.

![L4 · Couche personnalisée 4](../keymap/layer-4.svg)

<a name="layer-5"></a>

### 5 · Couche personnalisée 5

Affectez les touches et un accès à la couche comme pour [L4](#layer-4).

![L5 · Couche personnalisée 5](../keymap/layer-5.svg)

<a name="layer-6"></a>

### 6 · Couche personnalisée 6

Affectez les touches et un accès à la couche comme pour [L4](#layer-4).

![L6 · Couche personnalisée 6](../keymap/layer-6.svg)

<a name="layer-7"></a>

### 7 · Couche personnalisée 7

Affectez les touches et un accès à la couche comme pour [L4](#layer-4).

![L7 · Couche personnalisée 7](../keymap/layer-7.svg)

<a name="combos"></a>

## Combinaisons

Aucune combinaison n’est prédéfinie. Dans DYA Studio, ouvrez **Keymap → Combos**, sélectionnez les touches à presser simultanément et l’action à effectuer, puis enregistrez. Vous pouvez définir jusqu’à **8 combinaisons**.

Pour un raccourci Fn, maintenez la touche de couche puis pressez la touche cible. Le trackball peut aussi activer Mouse automatiquement.

<a name="macros"></a>

## Macros

Par défaut, aucune macro ni action par appuis multiples n’est affectée à une touche. Dans **Keymap** de DYA Studio, **Macros** permet de créer jusqu’à **8 séquences** et **Tapdances** jusqu’à **16 comportements** qui varient selon le nombre d’appuis. Affectez chaque macro ou Tap Dance à une touche, puis cliquez sur **Save**. ZMK Studio reste disponible pour modifier les touches.

<a name="other-key-behaviors"></a>

## Autres fonctions des touches

L’encodeur gauche fait défiler vers le haut ou le bas (sens horaire ou antihoraire) en L0–L2, règle le volume en L3 et produit un clic central à la pression dans Base.

Pour `wheel_up` et `wheel_down`, laissez **Tap Time** à **5 ms**. Chaque cran de l’encodeur envoie immédiatement un pas de défilement. L’indication de 16 ms dans DYA concerne le défilement ou le déplacement périodique du pointeur (`&msc` ou `&mmv`). Dans ce cas, choisissez une durée supérieure à la période de déclenchement, par exemple **20 ms** pour une période de **16 ms**.

Le trackball est réglé à **798 CPI natifs**. La protection de frappe est de 200 ms. Mouse se désactive après 1 200 ms d’inactivité de la souris et reste actif pendant un glisser. Le mode précision équivaut à environ 200 DPI avec le facteur DYA 1/1. DYA permet de régler le pointeur, le défilement et l’encodeur.

## USB, Bluetooth et Studio

Les deux éditeurs sont accessibles sans geste de déverrouillage. Pour [ZMK Studio](https://zmk.studio/) ou [DYA Studio](https://studio.dya.cormoran.works/) par câble, utilisez l’USB à droite, sélectionnez la sortie avec **Fn+X** puis choisissez son port série. Une nouvelle connexion USB reconnue est prioritaire. Pour DYA sans fil, appairez l’ordinateur, choisissez le profil, sélectionnez BLE avec **Fn+C**, puis ouvrez la fenêtre de détection de 60 s maximum avec **Fn+V** et relancez la recherche. **Fn+Z** efface l’appairage du profil actif.

## Alimentation et voyants

Sur batterie, le clavier passe en veille légère après 30 s et en veille profonde après 30 min d’inactivité. Si les deux moitiés sont en veille profonde, appuyez une fois sur une touche de chaque moitié, dans l’ordre de votre choix. La moitié droite doit se reconnecter à la moitié gauche et à l’ordinateur pour transmettre les frappes de gauche. La première frappe, qui sert au réveil, peut ne pas être enregistrée. Le rouge indique la connexion à droite ou une batterie faible sur la moitié concernée. Le bleu indique le cycle de charge.

[Studio sans fil](../studio-wireless.md) · [Voyants](../led-status.md) · [Compatibilité](../hardware.md) · [Validation](../validation.md) · [Avis de licences](../../THIRD_PARTY_NOTICES.md)

Le code original est sous licence [MIT](../../LICENSE). Les résultats de compilation sont consignés avec les essais physiques encore à effectuer.
