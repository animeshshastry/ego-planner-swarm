########################## CUDA ##################################################3
FROM nvidia/cuda:12.1.1-cudnn8-devel-ubuntu22.04 AS cuda-12-1-devel

# Prevent interactive timezone configuration
ENV DEBIAN_FRONTEND=noninteractive
ENV TZ=Etc/UTC

RUN rm -rf /etc/apt/apt.conf.d/docker-clean; echo 'Binary::apt::APT::Keep-Downloaded-Packages "true";' > /etc/apt/apt.conf.d/keep-cache

SHELL ["/bin/bash", "-c"]

# ROS builds from:
# https://github.com/osrf/docker_images/tree/master/ros/jazzy/ubuntu/noble

RUN --mount=type=cache,target=/var/cache/apt,sharing=locked \
    --mount=type=cache,target=/var/lib/apt,sharing=locked \
    apt-get update && apt-get install -q -y --no-install-recommends \
    ca-certificates \
    curl \
    dirmngr \
    gnupg2

# setup keys
RUN export ROS_APT_SOURCE_VERSION=$(curl -s https://api.github.com/repos/ros-infrastructure/ros-apt-source/releases/latest | grep -F "tag_name" | awk -F\" '{print $4}') ;\
    curl -L -s -o /tmp/ros2-apt-source.deb "https://github.com/ros-infrastructure/ros-apt-source/releases/download/${ROS_APT_SOURCE_VERSION}/ros2-apt-source_${ROS_APT_SOURCE_VERSION}.$(. /etc/os-release && echo $VERSION_CODENAME)_all.deb" \
    && apt-get update \
    && apt-get install /tmp/ros2-apt-source.deb \
    && rm -f /tmp/ros2-apt-source.deb

# force ROS2 sources to be up-to-date on every build
# ADD http://worldclockapi.com/api/json/utc/now /etc/ros-packages-date

# apt cache
RUN --mount=type=cache,target=/var/lib/apt,sharing=locked \
    apt-get update

# bootstrap tools
RUN --mount=type=cache,target=/var/cache/apt,sharing=locked \
    --mount=type=cache,target=/var/lib/apt,sharing=locked \
    apt-get install --no-install-recommends -y \
      build-essential \
      python3-colcon-common-extensions \
      python3-colcon-mixin \
      python3-rosdep \
      python3-vcstool

# setup environment
ENV LANG C.UTF-8
ENV LC_ALL C.UTF-8

RUN --mount=type=cache,target=/var/cache/apt,sharing=locked \
    --mount=type=cache,target=/var/lib/apt,sharing=locked \
    apt-get install -y --no-install-recommends \
      ros-humble-desktop=0.10.0-1*

#################################################################################################3

# Install OpenCV (C++ libs + Python bindings)
RUN apt-get update && apt-get install -y \
    libarmadillo-dev gedit libopencv-dev python3-opencv libglfw3-dev libglew-dev libncurses5-dev libncursesw5-dev libdw-dev ros-humble-mavros* ros-humble-pcl* ros-humble-rmw-zenoh-cpp\
    && rm -rf /var/lib/apt/lists/*

RUN apt-get install -y libeigen3-dev  \     
    && ln -s /usr/include/eigen3/Eigen /usr/include/Eigen

# Source ROS setup automatically

RUN echo "source /opt/ros/humble/setup.bash" >> /etc/bash.bashrc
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