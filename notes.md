# rebuild
docker compose build
docker compose run --rm ros2

# run
cd /ros2_ws
source /opt/ros/humble/setup.bash
colcon build --symlink-install
source install/setup.bash

# nodes 
ros2 run navigation_py navigation_py
ros2 run my_solution navigator

# enter container new terminal
docker exec -it <container_name> bash

# find container

docker ps