pipeline {
  agent any
  stages {
    stage('Install') {
      steps {
        sh '''python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt'''
      }
    }

    stage('Risk Score') {
      steps {
        sh '''git fetch origin main:refs/remotes/origin/main
. .venv/bin/activate
python ml/generate_history.py
python ml/train.py
python ml/predict_risk.py origin/main
python ml/flaky.py'''
        script {
          env.RISK = readFile('risk_level.txt').trim()
        }
      }
    }

    stage('Lint and Tests') {
      parallel {
        stage('Lint') {
          steps {
            sh '. .venv/bin/activate && flake8 app tests --max-line-length 100'
          }
        }
        stage('Tests') {
          steps {
            sh '''. .venv/bin/activate
if [ "$RISK" = "LOW" ]; then
  python -m pytest tests -m core -v
else
  python -m pytest tests -v
fi'''
          }
        }
      }
    }

    stage('Performance Gate') {
      when { expression { env.CHANGE_ID != null && env.CHANGE_ID != "" } }
      steps {
        sh '''. .venv/bin/activate
git checkout origin/main -- app
python -m perf.measure perf/baseline.json
git checkout HEAD -- app
python -m perf.measure perf/current.json
python perf/perf_gate.py'''
      }
    }
  }
  post {
    always {
      archiveArtifacts artifacts: 'quarantine.txt,risk_comment.md', allowEmptyArchive: true
    }
    failure {
      script {
        sh 'if [ -f risk_comment.md ]; then cat risk_comment.md; fi'
        sh 'if [ -f quarantine.txt ]; then echo "Quarantine list:"; cat quarantine.txt; fi'
      }
    }
  }
}
