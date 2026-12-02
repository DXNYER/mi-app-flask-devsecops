pipeline {
    agent any

    environment {
        APP_NAME = "flask-xss-app"
        IMAGE_TAG = "${BUILD_NUMBER}"
    }

    stages {
        stage('1. Construcción (Build)') {
            steps {
                echo 'Construyendo imagen Docker de la aplicación...'
                sh 'docker build -t ${APP_NAME}:${IMAGE_TAG} -t ${APP_NAME}:latest .'
            }
        }

        stage('2. Pruebas (Test)') {
            steps {
                echo 'Ejecutando pruebas funcionales HTTP...'
                sh '''
                    docker rm -f ${APP_NAME}-test || true
                    docker run -d --name ${APP_NAME}-test --network infra-jenkins_devsecops-net -p 5001:5000 ${APP_NAME}:latest
                    sleep 3
                    curl -f http://${APP_NAME}-test:5000/ || exit 1
                    docker rm -f ${APP_NAME}-test
                '''
            }
        }

        stage('3. Despliegue (Deploy)') {
            steps {
                echo 'Desplegando en entorno de producción...'
                sh '''
                    docker rm -f ${APP_NAME}-prod || true
                    docker run -d --name ${APP_NAME}-prod --network infra-jenkins_devsecops-net -p 5000:5000 ${APP_NAME}:latest
                '''
            }
        }
    }
}