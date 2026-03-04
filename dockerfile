FROM osrf/ros:humble-desktop-full

ENV ROS_DISTRO=humble
ENV DEBIAN_FRONTEND=noninteractive

RUN apt-get update && apt-get install -y \
    python3-pip \
    python3-colcon-common-extensions \
    python3-numpy \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /ros2_ws
COPY src/ /ros2_ws/src/     

COPY entry.sh /entry.sh
RUN sed -i 's/\r//' /entry.sh && chmod +x /entry.sh

ENTRYPOINT ["/entry.sh"]
CMD ["bash"]