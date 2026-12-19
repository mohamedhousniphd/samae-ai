# Samae AI — Runbook de démonstration

**Date :** samedi 19 décembre 2026 · **Créneau :** 10h00, 30 minutes · **Lieu :** Samae School Group, Bouskoura

- **Application :** https://samae-ai-production.up.railway.app
- **Code d'accès :** `SAMAE2026`
- **Langue par défaut :** français (sélecteur FR · AR · EN dans l'en-tête)
- **Modèles :** Gemini 4 Hydrogen (cours, rapide, repli automatique Gemini 4 Neon) · Nano Banana 3 (images) · Gemini 3.8 Flash-Lite TTS (voix)

## Checklist avant de monter sur scène (09h45)

- [x] **Fenêtre Chrome de démo déjà ouverte et connectée** : profil dédié `~/.config/samae-ai-chrome-demo`, code d'accès `SAMAE2026` déjà enregistré, micro autorisé, langue française par défaut.
  - Si la fenêtre a été fermée : exécuter `~/samae-ai/demo/open-samae-chrome.command` (ou rouvrir https://samae-ai-production.up.railway.app avec le code `SAMAE2026`).
- [x] Les cours de démo sont visibles dans la bibliothèque (« Récents » en bas de l'accueil).
- [ ] Volume système à 70 %, sortie son vérifiée (lancer 5 s de narration sur un cours).
- [ ] Deuxième onglet ouvert sur le cours « 3AC — Théorème de Pythagore » (secours si le réseau ralentit).
- [ ] Téléphone en partage de connexion prêt (secours réseau).

> Le bouton micro de la barre d'outils utilise la reconnaissance vocale native de Chrome (aucune clé supplémentaire) : parler en français, arabe ou anglais. La narration des cours est générée par Gemini 3.8 Flash-Lite TTS (voix Kore).

## Déroulé des 30 minutes

| Temps | Moment | Ce que vous montrez | Ce que vous dites |
|---|---|---|---|
| 0–2 min | Accroche | Page d'accueil Samae AI | « Samae AI transforme n'importe quelle demande en une classe interactive : enseignants IA, élèves IA, diapositives, voix, images, quiz. » |
| 2–7 min | Maternelle GS | Cours « Nombres 1–10 et formes » : lancer, montrer les images, la voix, le quiz | « Même en maternelle : contenus visuels, voix douce, exemples marocains. » |
| 7–13 min | Collège 3AC | Cours « Théorème de Pythagore » : avancer dans les scènes, montrer le schéma, poser le quiz | « Niveau collège, programme marocain, fin du semestre 1, les élèves IA s'appellent Youssef, Salma, Aya… » |
| 13–18 min | Lycée 2e Bac PC | Cours « Limites et continuité » : montrer la rigueur, le graphique, le quiz type Bac | « On monte jusqu'au Bac : le niveau est ajusté, les conventions d'examen sont marocaines. » |
| 18–22 min | Arabe + Anglais | Cours arabe 6e AEP (sens de lecture RTL, voix arabe) puis cours anglais 6e AEP | « Une seule plateforme, trois langues : français par défaut, arabe et anglais disponibles. » |
| 22–28 min | **Demande du public** | Prendre une demande à voix haute, la taper dans l'encadré, lancer la génération ; pendant la génération, ouvrir un autre cours et montrer la discussion multi-agents | « Le contexte marocain est appliqué automatiquement : prénoms, dirhams, villes, programme officiel. » |
| 28–30 min | Clôture | Revenir sur le cours généré si prêt, sinon sur la bibliothèque | « Samae AI est prêt pour Samae School : enseignants, élèves, parents. » |

## Liens des cours de démo

Tous les cours sont sur `https://samae-ai-production.up.railway.app/classroom/<id>` (même code d'accès que l'accueil).

| Niveau | Matière | Sujet | Langue | Lien direct | Scènes |
|---|---|---|---|---|---|
| Maternelle GS | Éveil maths | Nombres 1–10 et formes | FR | https://samae-ai-production.up.railway.app/classroom/stage-Gay81Y4P5HAD | 9 (8 images) |
| Primaire 6e AEP | Maths | Nombres décimaux | FR | https://samae-ai-production.up.railway.app/classroom/stage-5Qe4Qlp-k6PJ | 10 |
| Collège 3AC | Maths | Théorème de Pythagore | FR | https://samae-ai-production.up.railway.app/classroom/stage-9agk6ksdHrvo | 11 (1 interactive) |
| Lycée 2e Bac PC | Maths | Limites et continuité | FR | https://samae-ai-production.up.railway.app/classroom/stage-InyUd14jUM85 | 12 (1 interactive) |
| Primaire 6e AEP | Arabe | الجملة الفعلية | AR | https://samae-ai-production.up.railway.app/classroom/stage-gJVG45gD3kRi | 9 (RTL) |
| Primaire 6e AEP | Anglais | My Daily Routine | EN | https://samae-ai-production.up.railway.app/classroom/stage-x6M4gPYnb44I | 10 |

Chaque cours : 9–12 scènes, 36–53 actions de narration audio, 2–8 images générées, 1 quiz de 3 questions, 3–4 agents IA aux prénoms marocains (Professeur Youssef, Salma, Hamza, Aya, Mme Khadija, Malak…). Durée de génération mesurée : **2 min 12 s à 4 min 32 s** par cours (2 cours en parallèle).

**Cours bonus (déjà dans la bibliothèque, pratique comme secours) :**
- **SVT 2AC — La photosynthèse** (test API, 2 min 28 s) : 9 scènes, 2 images, 36 audios, quiz de 3 questions — https://samae-ai-production.up.railway.app/classroom/stage-kSvcqS8CyBLq
- **Français 6e AEP — Le passé composé** (test du vrai parcours accueil : saisie du prompt + « Entrer en classe » ; la classe s'ouvre à ~50 s avec les premières scènes, puis finit de se générer en arrière-plan, terminée en ~1 min 45 s) : 9 scènes dont 1 quiz, 2 images, 38 audios — https://samae-ai-production.up.railway.app/classroom/stage-5Aet6Lh6cIJb

**À dire pendant la demande du public :** la classe s'ouvre au bout de ~50 s et se remplit scène après scène ; on peut commencer à montrer la première diapositive pendant que la suite (quiz, images, voix) se génère.

## Demandes du public — prompts prêts à copier

1. **SVT 2AC :** « Crée un cours de SVT pour la 2e année collège sur la photosynthèse : 8 diapositives, une narration audio, 2 images et un quiz de 3 questions. »
2. **Physique 1ère Bac :** « Crée un cours de physique-chimie pour la 1ère année Bac sciences expérimentales sur les forces et le mouvement : 8 diapositives, audio, images et quiz. »
3. **Français lycée :** « Crée une séance de synthèse sur le roman La Boîte à merveilles d'Ahmed Sefrioui pour la 1ère année Bac : 8 diapositives, audio et quiz. »
4. **Arabe 5e primaire :** « أنشئ درساً في الرياضيات للسنة الخامسة ابتدائي حول الكسور، مع 8 شرائح وصوت واختبار قصير. »
5. **Anglais 1ère Bac :** « Create an English lesson for 1st year Bac about climate change in Morocco: 8 slides, audio narration, 2 images and a quiz. »

Pendant la génération, expliquer : le contexte marocain est injecté automatiquement (prénoms marocains, MAD, villes du Maroc, programme officiel) ; le modèle rapide est Gemini 4 Hydrogen avec repli Gemini 4 Neon ; les images sont créées par Nano Banana 3 et la voix par Gemini TTS.

## Dépannage express

- **Génération lente :** en direct depuis l'accueil, la classe s'ouvre en ~50 s et se remplit ensuite scène après scène (terminée en ~1 min 45 s pour 9 scènes). En lot/API, compter 2 à 4 minutes par cours (2 générations simultanées maximum : la 3e demande attend poliment que l'une des deux se termine). Le repli Gemini 4 Neon peut prendre quelques secondes de plus. Continuer sur un cours déjà prêt, puis revenir à l'accueil : la génération survit à la fermeture de l'onglet.
- **Image manquante :** non bloquant, le cours se termine avec un avertissement. Relancer la génération d'image plus tard depuis l'éditeur si besoin.
- **Pas de son :** cliquer une fois sur la page (politique d'autoplay de Chrome), vérifier le volume et que la sortie audio n'est pas sur un autre écran.
- **Code d'accès redemandé :** `SAMAE2026` (respecter les majuscules).
- **Connexion scène instable :** utiliser le partage de connexion du téléphone ; les cours sont stockés côté serveur (PostgreSQL Railway), pas dans le navigateur.

## Notes techniques (pour l'après-démo)

- Code : https://github.com/mohamedhousniphd/samae-ai (branche `main`, fork d'OpenMAIC v1.7.0, licence MIT).
- Railway : projet **Samae AI** (service `samae-ai` + PostgreSQL).
- Clé Google : stockée uniquement en variable secrète Railway `GOOGLE_API_KEY` — à faire tourner après la démo (elle a été partagée dans le chat).
- Fichiers d'accompagnement : `demo/course-prompts.json`, `demo/generate_demo_courses.py`, `demo/results.json` (liens et statistiques des 8 cours), `demo/live_test.log` (mesure du test API public : 2 min 28 s), `demo/open-samae-chrome.command` (rouvre la fenêtre Chrome de démo).
- Persistance : cours + médias (images/audio) en PostgreSQL Railway (volume `samae-ai-volume` monté sur `/app/data` pour l'usage et les secrets). Un redéploiement ne perd pas les cours.
- Les deux cours bonus (« La photosynthèse (2AC) » `stage-kSvcqS8CyBLq` et « Le passé composé (6e AEP) » `stage-5Aet6Lh6cIJb`) servent de secours si le public demande ces sujets ; ils prouvent aussi que le parcours complet accueil → classe fonctionne.
