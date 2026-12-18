# gyROS

> NiOdSR project

# Clone the Repository

```bash
git clone --recurse-submodules https://github.com/mefkek/gyROS.git

# alternative
git clone https://github.com/mefkek/gyROS.git
git submodule update --init --recursive
```

# Run

## Running a Docker Container

> First build might take few minutes

```bash
docker compose up --build

# Alternatively, with NVIDIA gpu
docker compose -f docker-compose.yml -f docker-compose.gpu.yml up --build
```
To stop the container push Ctrl+C in the log terminal  
After you are finished, run

```bash
docker compose down
```

# Node parameters

- `gyros_control.click_driver`
    - `target_speed`: speed at which the robot will be moving [double]
    - `window_height`: height of the control window [integer]
    - `window_width`: width of the control window [integer]
- `gyros_display.odom_plt`
    - `display_fps`: fps at which the graph will be updated [integer]
    - `max_points`: maximum number of points remembered in the graph [integer]
    - `odom_queue_depth`: depth of message queue [integer]
    - `source_topic`: topic from which odometry message will be read [string]