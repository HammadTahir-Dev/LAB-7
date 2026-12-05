# Practice Q4 - Parallel Jenkins Checks

```groovy
stage('Checks') {
  parallel {
    stage('Tests') {
      steps {
        sh '. .venv/bin/activate && python -m pytest tests -v'
      }
    }
    stage('Dependency Audit') {
      steps {
        sh '. .venv/bin/activate && pip-audit -r requirements.txt'
      }
    }
  }
}
```
