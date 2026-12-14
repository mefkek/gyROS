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

# Gezebo and RViz2 test
docker run --rm -it \
  --name fossbot_test \
  --net=host \
  --privileged \
  -e DISPLAY=$DISPLAY \
  -e QT_X11_NO_MITSHM=1 \
  -v /tmp/.X11-unix:/tmp/.X11-unix:rw \
  --device=/dev/dri:/dev/dri \
  my-fossbot-project:latest bash

ros2 launch fossbot_educational_description single.launch.py
```
