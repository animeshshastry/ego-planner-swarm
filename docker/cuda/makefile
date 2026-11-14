USER_UID := $(shell id -u)
USER_GID := $(shell id -g)

build:
	docker build \
	--build-arg USER_UID=$(USER_UID) \
	--build-arg USER_GID=$(USER_GID) \
	-f Dockerfile . -t ego_cuda --rm

run:
	docker run -itd --rm --net=host --pid host --ipc host --gpus all \
    --env=\"NVIDIA_DRIVER_CAPABILITIES=all\" --env="DISPLAY" \
    --env="QT_X11_NO_MITSHM=1" --volume="/tmp/.X11-unix:/tmp/.X11-unix:rw" \
	-v /dev:/dev \
	-v ./../../:/home/workspace/ \
	--name ego_cuda ego_cuda

start:
	docker start ego_cuda

stop:
	docker stop ego_cuda

kill:
	docker kill ego_cuda

attach:
	docker exec -it ego_cuda bash

commit:
	docker commit ego_cuda ego_cuda2
	docker kill ego_cuda
	docker tag ego_cuda2 ego_cuda
