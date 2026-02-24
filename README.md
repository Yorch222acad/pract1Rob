# Para ejecutar el código ingresar por terminal al directorio del workspace. Luego introducir:

colcon build
source install/setup.bash
# Terminal 1
ros2 run pkg__ultrasonico ultrasonico
# Terminal 2
ros2 run pkg__manejo_obstaculo manejo_obstaculo
