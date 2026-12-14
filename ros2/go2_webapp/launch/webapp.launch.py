import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    config = os.path.join(get_package_share_directory('go2_webapp'), 'config', 'foxglove_bridge.yaml')

    foxglove_bridge = Node(
        package = "foxglove_bridge",
        executable = "foxglove_bridge",
        name = "foxglove_bridge",
        parameters=[config],
        output = "screen", #affiche les msg des noeuds dans le terminal
        respawn = True, #Si un noeud plante il est relancé
        respawn_delay = 2.0, #Délai de respawn
    )

    return LaunchDescription(
        [foxglove_bridge,]
    )
