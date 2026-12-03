<div align="center">

<img src="assets/banner.svg" width="100%" alt="chene — Romhacking & fan-traductions Atlus FR">

<br>

[![Site](https://img.shields.io/badge/site-personalegrimoireducoeur.fr-002654?style=for-the-badge&logo=firefoxbrowser&logoColor=white&labelColor=0D0D0D)](https://personalegrimoireducoeur.fr/)
[![Organisation](https://img.shields.io/badge/Grimoire--du--Coeur-CE1126?style=for-the-badge&logo=github&logoColor=white&labelColor=0D0D0D)](https://github.com/Grimoire-du-Coeur)
[![YouTube](https://img.shields.io/badge/YouTube-@chenetulipe-FF0000?style=for-the-badge&logo=youtube&logoColor=white&labelColor=0D0D0D)](https://www.youtube.com/@chenetulipe)
[![X](https://img.shields.io/badge/X-@chenetulipe15-111111?style=for-the-badge&logo=x&logoColor=white&labelColor=0D0D0D)](https://x.com/chenetulipe15)

<!-- STARS:START -->
<!-- STARS:END -->

<br>

Membre de **[Grimoire du Cœur](https://github.com/Grimoire-du-Coeur)**.<br>
Je démonte les jeux **Atlus** (*Persona*, *Shin Megami Tensei*) jamais sortis en français,<br>
j'écris les outils d'extraction et de réinjection, et je publie les patchs.

<br>

<img src="assets/stats.svg" width="100%" alt="5 plateformes · 6+ jeux Atlus · Python · C · JS · Grimoire du Cœur">

<br>

[**Ce que je fais**](#ce-que-je-fais) &nbsp;·&nbsp;
[**Projets & patchs**](#projets--patchs) &nbsp;·&nbsp;
[**Outils, mods & labo**](#outils-mods--labo) &nbsp;·&nbsp;
[**Activité & liens**](#activite--liens)

</div>

<img src="assets/divider.svg" width="100%" alt="">

<a name="ce-que-je-fais"></a>
<img src="assets/s01.svg" width="100%" alt="01 // Ce que je fais">

<table>
<tr>
<td width="50%" valign="top">

### Reverse-engineering & formats

Analyse binaire de formats propriétaires Atlus sur **PSP**, **3DS**, **PSX**, **Virtual Boy** et **PC** : tables de pointeurs, encodages custom, compression, `EBOOT` et archives audio/image.

</td>
<td width="50%" valign="top">

### Fan-traductions & polices

Création et portage de traductions françaises complètes : dessin et injection d'accents dans les polices du jeu, textures HD, écrans-titres et manuels localisés.

</td>
</tr>
<tr>
<td width="50%" valign="top">

### Chaînes d'outils & patchers web

Scripts Python d'extraction, validation de contraintes (longueur, balises, JSON) et réinjection vers ISO/ROM, accompagnés de patchers `xdelta` / `bsdiff` 100 % locaux dans le navigateur.

</td>
<td width="50%" valign="top">

### Mods & expérimentations

Développement de mods **Reloaded-II** (*P5R*, *P4G*, *P3R*), outils de traitement audio FR et travaux de recompilation autour de *Persona 2* PSP.

</td>
</tr>
</table>

<img src="assets/divider.svg" width="100%" alt="">

<a name="projets--patchs"></a>
<img src="assets/s02.svg" width="100%" alt="02 // Projets & patchs">

| Projet | Plateforme | État | Détails | |
| :--- | :---: | :---: | :--- | :---: |
| [**Persona 2: Innocent Sin**](https://github.com/Grimoire-du-Coeur/P2-IS-FR-PSP) | `PSP` | 🟢 Jouable | Créateur & mainteneur. Reverse du moteur (`ULES01557`), outils scripts / `EBOOT` / audio / images, pack de textures HD, patcher `xdelta` web. | [![Étoiles P2-IS-FR-PSP](https://img.shields.io/github/stars/Grimoire-du-Coeur/P2-IS-FR-PSP?style=flat-square&color=CE1126&labelColor=0D0D0D&logo=github)](https://github.com/Grimoire-du-Coeur/P2-IS-FR-PSP) |
| [**Shin Megami Tensei: Persona**](https://github.com/Grimoire-du-Coeur/P1-FR-PSP) | `PSP` | 🟠 En cours | Fan-traduction française du premier *Persona* (jamais sorti en FR). Script, `EBOOT`, négociations, polices accentuées et textures. | [![Étoiles P1-FR-PSP](https://img.shields.io/github/stars/Grimoire-du-Coeur/P1-FR-PSP?style=flat-square&color=CE1126&labelColor=0D0D0D&logo=github)](https://github.com/Grimoire-du-Coeur/P1-FR-PSP) |
| [**Persona Q2: New Cinema Labyrinth**](https://github.com/Grimoire-du-Coeur/PQ2-FR-3DS) | `3DS` | 🟠 En cours | Outils d'extraction, de vérification automatique et de réinjection des textes pour la traduction française. | [![Étoiles PQ2-FR-3DS](https://img.shields.io/github/stars/Grimoire-du-Coeur/PQ2-FR-3DS?style=flat-square&color=CE1126&labelColor=0D0D0D&logo=github)](https://github.com/Grimoire-du-Coeur/PQ2-FR-3DS) |
| [**Jack Bros.**](https://github.com/Grimoire-du-Coeur/JackBros-FR-VB) | `VB` | 🟢 Terminé | Traduction française intégrale (v1.0) du titre Virtual Boy d'Atlus (1995), patcher `xdelta` web local et outils de recompilation. | [![Étoiles JackBros-FR-VB](https://img.shields.io/github/stars/Grimoire-du-Coeur/JackBros-FR-VB?style=flat-square&color=CE1126&labelColor=0D0D0D&logo=github)](https://github.com/Grimoire-du-Coeur/JackBros-FR-VB) |
| [**SMT: Synchronicity Prologue**](https://github.com/gc-ultimate117/SMT-Synchronicity-FR-PC) | `PC` | 🟢 Jouable | Adaptation française complète : patch différentiel local, gestion des accents, textures localisées, manuel traduit et Discord Rich Presence. | [![Étoiles SMT-Synchronicity-FR-PC](https://img.shields.io/github/stars/gc-ultimate117/SMT-Synchronicity-FR-PC?style=flat-square&color=CE1126&labelColor=0D0D0D&logo=github)](https://github.com/gc-ultimate117/SMT-Synchronicity-FR-PC) |
| [**Shin Megami Tensei II**](https://github.com/Grimoire-du-Coeur/SMT-II-FR-PSX) | `PSX` | 🟠 En cours | Fan-traduction française et outillage pour la version PlayStation de *SMT II*. | [![Étoiles SMT-II-FR-PSX](https://img.shields.io/github/stars/Grimoire-du-Coeur/SMT-II-FR-PSX?style=flat-square&color=CE1126&labelColor=0D0D0D&logo=github)](https://github.com/Grimoire-du-Coeur/SMT-II-FR-PSX) |

<img src="assets/divider.svg" width="100%" alt="">

<a name="outils-mods--labo"></a>
<img src="assets/s03.svg" width="100%" alt="03 // Outils, mods & labo">

| Dépôt | Nature | Description |
| :--- | :--- | :--- |
| [**megatraducteur-covers-persona**](https://github.com/chenetulipe/megatraducteur-covers-persona) | Mod Reloaded-II | Intégration des jaquettes FR de MegaTraducteur dans *Persona 5 Royal*, *Persona 4 Golden* et *Persona 3 Reload*. |
| [**P5R-FR-AUDIO-LAB**](https://github.com/chenetulipe/P5R-FR-AUDIO-LAB) | Audio / Python | Expérimentations et outillage autour de l'audio français pour *Persona 5 Royal*. |
| [**Persona2-PSP-Recomp**](https://github.com/chenetulipe/Persona2-PSP-Recomp) | Recompilation | Travaux de recompilation autour de *Persona 2* sur PSP. |
| [**p1-relecture**](https://github.com/Grimoire-du-Coeur/p1-relecture) | Outil web | Interface de relecture des scripts de *Persona 1* avec vérification automatique contre les contraintes du jeu. |
| [**p2is-relecture**](https://github.com/chenetulipe/p2is-relecture) & [**JsonVerify**](https://github.com/chenetulipe/JsonVerify) | Outillage FR | Relecture type visual novel + validation des fichiers `.json` de la traduction de *Persona 2: Innocent Sin*. |

<img src="assets/divider.svg" width="100%" alt="">

<a name="activite--liens"></a>
<img src="assets/s04.svg" width="100%" alt="04 // Activité récente & liens">

<!-- REPOS:START -->
<!-- REPOS:END -->

<sub>Tableau mis à jour chaque jour par GitHub Actions.</sub>

<br><br>

<div align="center">

**Tu bosses sur une fan-traduction Atlus ou un format récalcitrant ?**<br>
Passe sur le [Discord du Grimoire du Cœur](https://discord.gg/personafr) ou ouvre une issue sur un des dépôts.

<br>

<sub>
Projets bénévoles et non lucratifs. Aucun fichier de jeu ni ROM/ISO n'est distribué.<br>
*Persona* et *Shin Megami Tensei* appartiennent à **ATLUS / SEGA**.
</sub>

</div>
