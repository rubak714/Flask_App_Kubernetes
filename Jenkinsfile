pipeline {
  agent any
  options {
    timeout(time: 8, unit: 'MINUTES')
    disableConcurrentBuilds()
  }
  stages {
    stage('Test Flask and Kubernetes manifests') {
      steps {
        sh '''
          python3 -m venv .venv
          .venv/bin/python -m pip install -r requirements-dev.txt
          .venv/bin/python -m unittest -v
        '''
      }
    }
    stage('Build and smoke test') {
      steps {
        sh '''
          image="flask-cicd-app:ci-$BUILD_NUMBER"
          docker build -t "$image" .
          sh ci/smoke.sh "$image"
        '''
      }
    }
  }
}
