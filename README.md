# CISC327-Group-35
Members: Aimee Anwar, Cameron Whyte

Note that in-memory data does not persist after the Docker container stops.
For these E2E tests, the exposed port 5000 is used through a local Flask server.

## Prerequisites
- Install and run Docker Desktop (for Windows/macOS) or Docker Engine (Linux) using https://docs.docker.com/get-docker/
- Install Playwright and pytest for Python 3.11
- Install Chromium browser using Python Playwright

## Docker Build/Run/Stop Commands
From your terminal window (Powershell, Ubuntu, etc.), with a Python virtual environment running:
1. Build the Docker image using:
   ```docker build -t cisc327-a4```

2. Run the Docker container using:
   ```docker run --rm -p 5000:5000 cisc327-a4```
   
   Once the command has been executed, redirect to http://127.0.0.1:5000 through your web browser.

3. Stop the Docker container using:
   ```CTRL + C``` within your terminal console.

## How to Run E2E Tests
1. Ensure that there are no currently running Flask servers on free port 5000.
2. Start running the container with:
   ```docker run --rm -p 5000:5000 cisc327-a4```.
4. Open a second terminal window with another Python virtual environment running.
5. In the second terminal window, run the browser-based tests against the container with:
   ```python -m pytest tests/e2e -v --headed```
   
   Note: If you wish to observe the behaviours of Playwright as it automates the tests, add "```--slowmo [millisecond value]```" as an option to the command. For instance, to have each action occur one second apart:
   ```python -m pytest tests/e2e -v --headed --slowmo 1000```
