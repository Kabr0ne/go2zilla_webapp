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
