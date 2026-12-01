ARG ROS2_VERSION=jazzy

# Start from official ROS 2 Desktop image
FROM osrf/ros:$ROS2_VERSION-desktop-full

ARG ROS2_VERSION

ENV DEBIAN_FRONTEND=noninteractive

# Install OpenCV (C++ libs + Python bindings)
RUN apt-get update && apt-get install -y --no-install-recommends \
        sudo gedit \
        libopencv-dev python3-opencv \
        libglfw3-dev libglew-dev \
        libncurses5-dev libncursesw5-dev libdw-dev \
        libeigen3-dev \
        libarmadillo-dev \
        libopenmpi-dev openmpi-bin \
        ros-${ROS2_VERSION}-mavros \
        ros-${ROS2_VERSION}-mavros-extras \
        ros-${ROS2_VERSION}-pcl-ros \
        ros-${ROS2_VERSION}-pcl-conversions \
        ros-${ROS2_VERSION}-rmw-zenoh-cpp \
    && ln -sf /usr/include/eigen3/Eigen /usr/include/Eigen \
    && rm -rf /var/lib/apt/lists/*

# Source ROS setup automatically
RUN echo "source /opt/ros/${ROS2_VERSION}/setup.bash" >> /etc/bash.bashrc
RUN echo "source /home/workspace/install/setup.bash" >> /etc/bash.bashrc
# RUN echo "export RMW_IMPLEMENTATION=rmw_zenoh_cpp" >> /etc/bash.bashrc
RUN echo "alias zenohd='ros2 run rmw_zenoh_cpp rmw_zenohd'" >> /etc/bash.bashrc
RUN echo "alias start='source install/setup.bash && ros2 launch ego_planner single_run_in_sim.launch.py '" >> /etc/bash.bashrc
RUN echo "alias build='colcon build --symlink-install && source install/setup.bash'" >> /etc/bash.bashrc
RUN echo "echo -e \"Run 'build' to build ROS2 ws, and 'start' to launch the demo.\"" >> /etc/bash.bashrc

# Create a user (example: workspace) with a home directory
ARG USERNAME=workspace
ARG USER_UID=1001
ARG USER_GID=1001

RUN groupadd --gid $USER_GID $USERNAME \
    && useradd --uid $USER_UID --gid $USER_GID -m $USERNAME \
    && echo "$USERNAME ALL=(ALL) NOPASSWD:ALL" > /etc/sudoers.d/$USERNAME \
    && chmod 0440 /etc/sudoers.d/$USERNAME

# Set permissions for the user
WORKDIR /home/$USERNAME
USER $USERNAME

ENV ROS2_WS /home/workspace
WORKDIR $ROS2_WS

# Set the entrypoint
ENTRYPOINT ["/bin/bash"]