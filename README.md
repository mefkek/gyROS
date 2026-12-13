# gyROS
> NiOdSR project


# Build

```bash
git clone --recurse-submodules <https://github.com/mefkek/gyROS.git>

# alternative
git clone <https://github.com/mefkek/gyROS.git>
git submodule update --init --recursive

# building image
docker build -t ros2_fossbot_edu FOSSBotEduSim
docker build -t gyros -f Dockerfile .
```
