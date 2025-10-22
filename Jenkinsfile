pipeline {
    agent any

    triggers {
        cron('H/5 * * * *') // build toutes les 5 minutes
    }

    stages {
        stage('Checkout') {
            steps {
                git branch: 'main', 
                    url: 'https://github.com/ton-compte/my-flask-app.git', 
                    credentialsId: 'github-token'
            }
        }

        stage('Setup Virtual Environment') {
            steps {
                sh 'python3 -m venv venv'
                sh './venv/bin/pip install -r requirements.txt'
                sh 'python3 --version'
            }
        }

        stage('Run Tests') {
            parallel {
                stage('Test1') {
                    steps { sh './venv/bin/pytest test_app.py' }
                }
                stage('Test2') {
                    steps { sh './venv/bin/pytest test_app_2.py' }
                }
            }
        }

        stage('Deploy') {
            steps {
                sh './venv/bin/gunicorn --bind 0.0.0.0:5000 app:app > gunicorn.log 2>&1 &'
            }
        }
    }

    post {
        success {
            emailext to: 'ton.email@gmail.com', 
                     subject: 'Build réussi', 
                     body: 'La build a réussi avec succès.'
        }
        failure {
            emailext to: 'ton.email@gmail.com', 
                     subject: 'Build échoué', 
                     body: 'La build a échoué. Vérifie Jenkins.'
        }
    }
}
