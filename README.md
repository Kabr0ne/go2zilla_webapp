# Projet Go2Viz

Le projet Go2Viz est une WebApp qui vise à remplacer RViz2 sur la Jetson du Unitree GO2 "Go2zilla".

Au lieu d'avoir un système local uniquement sur la Jetson (SLAM, Navigation + Rendu visuel), on déporte la visualisation et le pilotage de la navigation sur un navigateur : la Jetson n'envoie que les topics Ros2 via la stack foxglove_bridge.

## Arborescence du projet
```
.
├── backend      -> Backend (FastAPI)
├── docs         -> Documentation (à venir)
├── frontend     -> Frontend (Vite, Three.js, TypeScript)
├── ros2
│   └── go2_webapp   -> Package ROS 2 (launch + config de foxglove_bridge)
│       ├── config
│       ├── go2_webapp
│       └── launch
└── systemd      -> Services lancés au démarrage de la Jetson
```
## Cible
Code écrit pour la Jetson du Unitree GO2 (ROS 2 Humble, CycloneDDS)

## Choisir la couche robot
La WebApp tourne par-dessus la couche robot, le développement de l'application peut se faire sans le robot grâce à un simulateur (qui sera rendu publique quand il sera stable et complet)

## Compilation et lancement
```bash
    source /opt/ros/humble/setup.bash
    source #Suivant la couche robot utilisé (à compléter)
    cd DossierDuCloneDuRepo
    colcon build --base-paths ros2 --packages-select go2_webapp --symlink-install
    source install/setup.bash
    ros2 launch go2_webapp webapp.launch.py #Lancement du bridge foxglove_bridge
```

Sur la Jetson le bridge est lancé automatiquement avec go2zilla_bridge.sh

## Roadmap

*Dernière mise à jour : 15/12/2026*

| Phase | Contenu | État |
|---|---|---|
| 0 | Simulation de développement | 0% |
| 1 | Socle : dépôt, pont ROS 2 / web, démarrage automatique | 100% |
| 2 | Visualisation dans le navigateur (remplace RViz2) | 0% |
| 3 | Scan piloté depuis la WebApp | 0% |
| 4 | Navigation | 0% |
| 5 | Cloud des cartes et API MAP Optimiser | 0% |
| 6 | Caméra, supervision, interface adaptée à l'écran | 0% |
| 7 | Finalisation | 0% |  

<summary><b>Phase 0 — Simulation de développement (En cours de reformatage)</b></summary>  

### Phase 1 — Socle
- [x] Dépôt GitHub (structure, `.gitignore`, README)
- [x] Package `go2_webapp` : launch de `foxglove_bridge` et liste blanche, compilé et lancé avec la sim
- [x] Package compilé sur la Jetson, bridge en écoute sur le port 8765
- [x] Liste blanche vérifiée (`ros2 param get`) sur la sim et sur la Jetson
- [x] Le client ne peut publier que `/goal_pose` et `/initialpose`
- [x] Synchronisation PC ↔ Jetson ↔ GitHub
- [x] Service systemd `go2zilla-bridge` : lancé au démarrage, relancé en cas de plantage
- [x] Lichtblick affiche scan, TF et carte depuis le hotspot, sans RViz2 ni NoMachine
- [x] Licence (`LICENSE`)
- [x] `docs/jetson.md` (relevés, charge mesurée) et tag `v0.1-socle`

### Phase 2 — Visualisation ⏳
- [ ] Nœud `tf_web` : seulement les TF utiles, à 30 Hz
- [ ] Nœud `map_affichage` : carte allégée à 5 cm
- [ ] Retirer `/tf` et `/map` bruts de la liste blanche
- [ ] Backend FastAPI : sert la page compilée, `GET /api/etat`
- [ ] Front Vite + TypeScript + Three.js : connexion au bridge, décodage CDR
- [ ] Carte en texture GPU, arbre TF, modèle du robot low-poly
- [ ] Points du LiDAR (couleur par distance ou par accord avec la carte)
- [ ] Indicateurs de connexion
- [ ] Fluide sur PC, iPad, téléphone et Steam Deck

### Phase 3 — Scan piloté ⏳
- [ ] Lancer et arrêter un scan fast ou archi depuis la page
- [ ] Sauvegardes numérotées `scan_00N` (carte, posegraph, `meta.json` avec la date du client)
- [ ] Le scan continue après un rechargement de la page ou une coupure Wi-Fi
- [ ] Validé sur le robot : scan archi piloté depuis l'iPad

### Phase 4 — Navigation ⏳
- [ ] Lancer Nav2 sur une carte, localiser le robot
- [ ] Pose initiale et goal par clic-glisser
- [ ] Bouton Cancel toujours visible
- [ ] Chemin, costmap locale et particules AMCL affichés
- [ ] Validé sur le robot : la manette reprend la main pendant une navigation

### Phase 5 — Cloud des cartes ⏳
- [ ] Lister, renommer, supprimer et télécharger les cartes
- [ ] « Préparer pour la nav » : carte à 5 cm, origine conservée
- [ ] Extrait en pleine résolution au zoom
- [ ] API pour MAP Optimiser

### Phase 6 — Confort ⏳
- [ ] Caméra H264 relayée sans décodage, lue dans le navigateur (jMuxer)
- [ ] Supervision : batterie, CPU, diagnostics
- [ ] Interface adaptée à chaque écran
- [ ] Commandes de base (se coucher, se relever)

### Phase 7 — Finalisation ⏳
- [ ] Détections YOLO (extincteurs) affichées
- [ ] Mesure du gain de charge sur la Jetson
- [ ] Documentation : installation, API, dépannage

### Plus tard
- [ ] Téléopération depuis la WebApp (avec `twist_mux`)
- [ ] Intégrer le code ROS du robot au projet
