# gyROS
> NiOdSR project


# Build

```bash
git clone --recurse-submodules https://github.com/mefkek/gyROS.git

# alternative
git clone https://github.com/mefkek/gyROS.git
git submodule update --init --recursive

# building image
docker build -t ros2_fossbot_edu FOSSBotEduSim
docker build -t gyros -f Dockerfile .
```

# Run

## Running a Docker Container

### No NVIDIA GPU

```bash
# Run container with no NVIDIA GPU
docker run --rm -it \
  --name gyros_container \
  --net=host \
  --privileged \
  -e DISPLAY=$DISPLAY \
  -e QT_X11_NO_MITSHM=1 \
  -v /tmp/.X11-unix:/tmp/.X11-unix:rw \
  -v "$(pwd)/ws_gyros/src:/ros2_ws/src:rw" \
  --device=/dev/dri:/dev/dri \
  gyros bash
```

### With NVIDIA GPU

```bash
xhost +local:docker   # share display with docker

# Run conatiner with NVIDIA GPU
docker run --rm -it \
  --name gyros_container \
  --net=host \
  --privileged \
  -e DISPLAY=$DISPLAY \
  -e QT_X11_NO_MITSHM=1 \
  -v /tmp/.X11-unix:/tmp/.X11-unix:rw \
  -v "$(pwd)/ws_gyros/src:/ros2_ws/src:rw" \
  --env="NVIDIA_VISIBLE_DEVICES=all" \
  --env="NVIDIA_DRIVER_CAPABILITIES=all" \
  --env="__NV_PRIME_RENDER_OFFLOAD=1" \
  --env="__GLX_VENDOR_LIBRARY_NAME=nvidia" \
  --env="__EGL_VENDOR_LIBRARY_FILENAMES=/usr/share/glvnd/egl_vendor.d/10_nvidia.json" \
  --env="__VK_LAYER_NV_optimus=NVIDIA_only" \
  --device=/dev/dri:/dev/dri \
  gyros bash
```

## Building ROS2 nodes

```bash
cd /ros2_ws
colcon build --symlink-install
source /ros2_ws/install/setup.bash
```

## Starting nodes

### Gazebo and RViz2

```bash
ros2 launch fossbot_educational_description single.launch.py
```

### Running the drive node

```bash
ros2 run gyros_control click_driver
```

### Running the display node

```bash
ros2 run gyros_display odom_plt
```

> [!TIP]
> You can launch the simulation and run a node simultaneously by opening second container terminal.
> To do this, open new terminal window and run:
>
> ```bash
> docker exec -it gyros_container bash
> ```
> Now you can launch the simulation in the first window and run a node in a second one.