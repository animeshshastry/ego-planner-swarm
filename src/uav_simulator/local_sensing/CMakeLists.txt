cmake_minimum_required(VERSION 3.18)
project(local_sensing LANGUAGES C CXX)   # C is needed for MPI::MPI_C

set(CMAKE_CXX_STANDARD 17)
if(NOT CMAKE_BUILD_TYPE)
  set(CMAKE_BUILD_TYPE Release)
endif()

if(CMAKE_COMPILER_IS_GNUCXX OR CMAKE_CXX_COMPILER_ID MATCHES "Clang")
  add_compile_options(-Wall -Wextra -Wpedantic)
endif()

# ---- CUDA autodetect ----
include(CheckLanguage)
check_language(CUDA)
if(CMAKE_CUDA_COMPILER)
  enable_language(CUDA)
  find_package(CUDAToolkit)
endif()
if(CMAKE_CUDA_COMPILER AND CUDAToolkit_FOUND)
  set(ENABLE_CUDA ON)
  message(STATUS "CUDA found (${CMAKE_CUDA_COMPILER_VERSION}), building GPU renderer")
else()
  set(ENABLE_CUDA OFF)
  message(STATUS "CUDA not found, building CPU renderer")
endif()

# ---- Common dependencies (MPI BEFORE pcl_ros) ----
find_package(MPI REQUIRED COMPONENTS C)
find_package(ament_cmake REQUIRED)
find_package(Eigen3 REQUIRED)
find_package(Boost REQUIRED COMPONENTS system filesystem date_time)
find_package(rclcpp REQUIRED)
find_package(pcl_ros REQUIRED)
find_package(sensor_msgs REQUIRED)
find_package(geometry_msgs REQUIRED)
find_package(nav_msgs REQUIRED)
find_package(quadrotor_msgs REQUIRED)

if(ENABLE_CUDA)
  find_package(OpenCV REQUIRED)
  find_package(cv_bridge REQUIRED)
  find_package(image_transport REQUIRED)

  add_library(depth_render_cuda SHARED src/depth_render.cu)
  set_target_properties(depth_render_cuda PROPERTIES CUDA_ARCHITECTURES 89)
  target_compile_options(depth_render_cuda PRIVATE
    $<$<COMPILE_LANGUAGE:CUDA>:-O3 --use_fast_math>)
  target_include_directories(depth_render_cuda PUBLIC ${EIGEN3_INCLUDE_DIR})
  install(TARGETS depth_render_cuda DESTINATION lib)
  ament_export_libraries(depth_render_cuda)

  add_executable(pcl_render_node src/pcl_render_node.cpp)
  ament_target_dependencies(pcl_render_node
    rclcpp cv_bridge image_transport pcl_ros
    sensor_msgs geometry_msgs nav_msgs quadrotor_msgs)
  target_include_directories(pcl_render_node SYSTEM PRIVATE
    ${OpenCV_INCLUDE_DIRS} ${EIGEN3_INCLUDE_DIR})
  target_link_libraries(pcl_render_node
    depth_render_cuda ${OpenCV_LIBS} Boost::system Boost::filesystem
    Boost::date_time MPI::MPI_C)
else()
  add_executable(pcl_render_node src/pointcloud_render_node.cpp)
  ament_target_dependencies(pcl_render_node
    rclcpp pcl_ros sensor_msgs geometry_msgs nav_msgs quadrotor_msgs)
  target_include_directories(pcl_render_node SYSTEM PRIVATE ${EIGEN3_INCLUDE_DIR})
  target_link_libraries(pcl_render_node Boost::date_time MPI::MPI_C)
endif()

install(TARGETS pcl_render_node DESTINATION lib/${PROJECT_NAME})
install(DIRECTORY config/ DESTINATION share/${PROJECT_NAME}/config)

if(BUILD_TESTING)
  find_package(ament_lint_auto REQUIRED)
  set(ament_cmake_copyright_FOUND TRUE)
  set(ament_cmake_cpplint_FOUND TRUE)
  ament_lint_auto_find_test_dependencies()
endif()

ament_package()