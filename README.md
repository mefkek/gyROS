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