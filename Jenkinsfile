pipeline {
    agent any
    triggers { githubPush() }
    stages {
        stage('Source Code Checkout') {
            steps { checkout scm }
        }
        stage('Build') {
            steps {
                bat '''
                if exist build rmdir /s /q build
                mkdir build
                copy index.html build\\
                copy style.css build\\
                copy script.js build\\
                '''
            }
        }
        stage('Testing') {
            steps {
                bat 'python -m unittest -v test_app'
                bat 'python -m unittest discover -s tests -v'
            }
        }
        stage('Quality Check') {
            steps { bat 'python -m py_compile app.py test_app.py' }
        }
        stage('Packaging') {
            steps {
                bat 'powershell -NoProfile -Command "Compress-Archive -Path build\\* -DestinationPath site.zip -Force"'
                archiveArtifacts artifacts: 'site.zip'
            }
        }
        stage('Deployment') {
            steps {
                bat '''
                if not exist C:\\jenkins-deploy mkdir C:\\jenkins-deploy
                xcopy /y /e build\\* C:\\jenkins-deploy\\
                '''
            }
        }
    }
    post {
        success { echo 'Pipeline executed successfully!' }
        failure { echo 'Pipeline execution failed!' }
    }
}
