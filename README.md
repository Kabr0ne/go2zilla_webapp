# Projet Go2Viz

Le projet Go2Viz est une WebApp qui vise à remplacer Rviz2 sur la Jetson du Unitree GO2 "Go2zilla".

Au lieu d'avoir un système local uniquement sur la Jetson (SLAM, Navigation + Rendu visuel), on déporte la visualisation et le pilotage de la navigation sur un navigateur : la Jetson n'envoie que les topics Ros2 via la stack foxglove_bridge.

## Arborescence du projet (à insérer)

## Cible
Code écrit pour la Jetson du Unitree GO2 (ROS 2 Humble, CycloneDDS)

## Choisir la couche robot
La WebApp tourne par-dessus la couche robot, le développement de l'application peut se faire sans le robot grâce à un simulateur (qui sera rendu publique quand il sera stable et complet)
