green=$(tput setaf 2)
reset=$(tput sgr0)

echo "${green}Use docker buildkit. ${reset}"
export DOCKER_BUILDKIT=1
export COMPOSE_DOCKER_CLI_BUILD=1

echo "Reset permisions for pg_data..."
sudo chmod -R 777 pg_data
#sudo chmod -R 777 rabbitmq_data

echo "${green}Start building images... ${reset}"
docker-compose build
