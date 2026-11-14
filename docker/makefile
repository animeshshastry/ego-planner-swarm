USER_UID := $(shell id -u)
USER_GID := $(shell id -g)

build:
	docker build \
	--build-arg USER_UID=$(USER_UID) \
	--build-arg USER_GID=$(USER_GID) \
	-f Dockerfile . -t ego --rm

run:
	docker run -itd --rm --net=host --pid host --ipc host --gpus all \
    --env=\"NVIDIA_DRIVER_CAPABILITIES=all\" --env="DISPLAY" \
    --env="QT_X11_NO_MITSHM=1" --volume="/tmp/.X11-unix:/tmp/.X11-unix:rw" \
	-v /dev:/dev \
	-v ./../:/home/workspace/ \
	--name ego ego

start:
	docker start ego

stop:
	docker stop ego

kill:
	docker kill ego

attach:
	docker exec -it ego bash

commit:
	docker commit ego ego2
	docker kill ego
	docker tag ego2 ego
