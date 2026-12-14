FROM ros2_fossbot_edu

# Additional dependencies here

USER root
RUN apt-get update && apt-get install -y python3-tk && rm -rf /var/lib/apt/lists/*
USER fossbot

WORKDIR /ros2_ws
RUN mkdir -p /ros2_ws/src

RUN printf 'source /opt/ros/*/setup.bash\nsource /fossbot_ros2/ws_fossbot/install/setup.bash\n[ -f /ros2_ws/install/setup.bash ] && source /ros2_ws/install/setup.bash\n' > /home/fossbot/.ros_env.sh && \
    echo "source /home/fossbot/.ros_env.sh" >> /home/fossbot/.bashrc

ENV BASH_ENV=/home/fossbot/.ros_env.sh