# Jenkins Python CI/CD Demo

A dependency-free calculator deployed by Jenkins after five unit tests pass.

Run locally:

    python3 app.py add 12 8
    python3 -m unittest discover -s tests -p 'test_*.py' -v

The pipeline creates a virtual environment, compiles Python files, tests the project, deploys to /opt/jenkins-python-demo, and verifies Result: 20.
