pipeline {
    agent any

    stages {
        stage('1. Construcción (Build)') {
            steps {
                echo 'Construyendo imagen Docker de la aplicación...'
                sh 'docker build -t flask-xss-app:${BUILD_NUMBER} -t flask-xss-app:latest .'
            }
        }

        stage('2. Pruebas Funcionales (Test)') {
            steps {
                echo 'Ejecutando pruebas funcionales HTTP...'
                sh '''
                    docker rm -f flask-xss-app-test || true
                    docker run -d --name flask-xss-app-test --network infra-jenkins_devsecops-net -p 5001:5000 flask-xss-app:latest
                    sleep 3
                    curl -f http://flask-xss-app-test:5000/
                '''
            }
        }

        stage('3. Pruebas de Seguridad DAST (OWASP ZAP)') {
            steps {
                echo 'Ejecutando escaneo dinámico automatizado con OWASP ZAP...'
                sh '''
                    docker volume rm -f zap-reports-vol || true
                    docker volume create zap-reports-vol
                    docker run --rm --network infra-jenkins_devsecops-net \
                        -v zap-reports-vol:/zap/wrk:rw \
                        ghcr.io/zaproxy/zaproxy:stable zap-baseline.py \
                        -t http://flask-xss-app-test:5000 \
                        -r zap_report.html \
                        -I
                    mkdir -p zap-reports
                    docker run --rm -v zap-reports-vol:/from -v "${PWD}/zap-reports:/to" alpine cp /from/zap_report.html /to/zap_report.html || true
                '''
            }
            post {
                always {
                    archiveArtifacts artifacts: 'zap-reports/zap_report.html', allowEmptyArchive: true
                    sh 'docker rm -f flask-xss-app-test || true'
                }
            }
        }

        stage('4. Despliegue (Deploy)') {
            steps {
                echo 'Desplegando aplicación en contenedor...'
                sh '''
                    docker rm -f flask-xss-app-prod || true
                    docker run -d --name flask-xss-app-prod --network infra-jenkins_devsecops-net -p 5000:5000 flask-xss-app:latest
                '''
            }
        }
    }
}