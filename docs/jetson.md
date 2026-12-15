# Jetson GO2ZILLA : relevés et configuration
 

## 1. Système
 
| Élément | Valeur |
|---|---|
| Carte | NVIDIA Jetson AGX Orin |
| Distribution | Ubuntu 22.04.5 LTS (jammy) |
| L4T | R36, révision 4.7 (`aarch64`, noyau `oot`, build du 18/09/2025) |
| Utilisateur | `go2zilla` |
| ROS 2 | Humble |
| Pare-feu (ufw) | **actif** |
| SSH | actif |
 
> ROS 2 Humble n'est plus maintenu à partir de mai 2027. Une mise à jour de la distribution (Ubuntu 24.04 + ROS 2 Jazzy) est probable à terme.
 
---
 
## 2. Réseau
 
| Interface | État | Adresse IPv4 | Rôle |
|---|---|---|---|
| `wlandongle` | UP | `10.42.0.1/24` | Hotspot Wi-Fi `Go2_Connect` (dongle USB). **Adresse de la WebApp : `10.42.0.1`** |
| `eno1` | UP | `192.168.123.18/24` | Câble Ethernet vers le Go2. CycloneDDS est limité à cette interface (voir 3.2) |
| `enx0c3796529ea2` | DOWN au relevé | — | Adaptateur Ethernet-USB du LiDAR Hokuyo (débranché lors du relevé) |
 
**Ordre de démarrage du robot** : démarrer la Jetson **sans** les câbles, attendre, puis brancher le Go2 (`eno1`), puis le LiDAR. Tant que le Go2 n'est pas branché, `eno1` n'a pas d'adresse et aucun nœud ROS ne peut démarrer (voir 5).
 
---
 
## 3. ROS 2
 
### 3.1 Workspace du Go2
 
Chemin de référence : **`~/go2_robot`** (c'est celui que source `setup.sh`).
 
```
go2_robot/
├── ai_models/
├── build/
├── install/
├── log/
├── src/
├── temp_maps/
├── launch_nav2.py
├── launch_slam_live.py
├── setup.sh
├── setup_default.sh
└── setup_local.sh
```
 
 
### 3.2 Environnement : `setup.sh`
 
À sourcer dans chaque terminal avant toute commande `ros2` :
```bash
source /home/go2zilla/go2_robot/setup.sh
```
 
Contenu :
```bash
#!/bin/bash
echo "Setup unitree ros2 environment"
source /opt/ros/humble/setup.bash
source $HOME/go2_robot/src/cyclonedds_ws/install/setup.bash
echo "Setup custom go2 ros2 environment"
source $HOME/go2_robot/install/setup.bash
export RMW_IMPLEMENTATION=rmw_cyclonedds_cpp
export CYCLONEDDS_URI='<CycloneDDS><Domain><General><Interfaces>
                            <NetworkInterface name="eno1" priority="default" multicast="default" />
                        </Interfaces></General></Domain></CycloneDDS>'
```
 
| Variable | Valeur | Conséquence |
|---|---|---|
| `RMW_IMPLEMENTATION` | `rmw_cyclonedds_cpp` | CycloneDDS (obligatoire pour les messages Unitree) |
| `CYCLONEDDS_URI` | XML en ligne, interface `eno1` | DDS ne passe que par le câble du Go2 : un PC sur le hotspot ne voit pas les topics, il passe par le bridge. Sans `eno1` active, aucun nœud ne démarre |
| `ROS_DOMAIN_ID` | non défini (= 0) | |
 
Un terminal qui n'a sourcé que `/opt/ros/humble/setup.bash` n'a ni CycloneDDS limité à `eno1`, ni les messages Unitree : toujours sourcer `setup.sh`.
 
### 3.3 Caméra du Go2 : `unitree_go/msg/Go2FrontVideoData`
 
Définition installée :  
```
uint64 time_frame
int16 resolution
uint8[] data
```
 
→ La caméra lit `data` et `resolution`, comme `go2_image_transport`.
 
---
 
## 4. foxglove_bridge
 
| Élément | Valeur |
|---|---|
| Paquet | `ros-humble-foxglove-bridge` |
| Version | `3.6.3-1jammy.20261106.195843` |
| Port | 8765 (WebSocket) |
| Adresse depuis le hotspot | `ws://10.42.0.1:8765` |
| Config | `ros2/go2_webapp/config/foxglove_bridge.yaml` (dépôt) |
 
Pare-feu : ufw est actif et la connexion depuis le hotspot fonctionne ; noter les règles en place avec `sudo ufw status numbered`.
 
---
 
## 5. Service de démarrage du bridge
 
| Élément | Valeur |
|---|---|
| Fichier installé | `/etc/systemd/system/go2zilla_bridge.service` |
| Source dans le dépôt | `systemd/go2zilla_bridge.service` |
| Comportement | Attend que `eno1` ait une adresse (Go2 branché), puis lance `ros2 launch go2_webapp webapp.launch.py` ; relancé automatiquement en cas d'arrêt |
 
Commandes utiles :
```bash
systemctl status go2zilla_bridge          # état (activating (start-pre) = attend le Go2)
journalctl -u go2zilla_bridge -f          # messages en direct
sudo systemctl restart go2zilla_bridge    # après une modification du .yaml ou du launch
```
 
Après une modification du `.service` :
```bash
sudo cp ~/go2zilla_webapp/systemd/go2zilla_bridge.service /etc/systemd/system/
sudo systemctl daemon-reload
sudo systemctl restart go2zilla_bridge
```
 
---
 
## 6. Mesures de charge
 
### 6.1 Relevé du 15/12/2026, 13:02 (`tegrastats`, 15 s)
 
*Situation : Scan en mode Fast, Statique, NoMachine, Bridge*
 
| Mesure | Valeur |
|---|---|
| CPU (moyenne des 12 cœurs) | ≈ 52 % (entre 51 et 54 %) |
| GPU (`GR3D_FREQ`) | 0 % |
| RAM | ≈ 3,35 Go / 62,8 Go |
| Swap | 0 |
| Température (`tj`) | ≈ 52 °C |
| Consommation `VIN_SYS_5V0` | ≈ 4,2 W |
| Consommation `VDD_CPU_CV` | ≈ 2,7 W |
 
Commande utilisée :
```bash
tegrastats --interval 1000
```
 
CPU du bridge seul :
```bash
top -p $(pgrep -d, -f foxglove_bridge)
```
