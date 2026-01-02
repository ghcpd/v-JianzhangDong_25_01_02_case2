# Python Project

This is a simple Python project demonstrating a basic MVC-like structure with models, repositories, services, and utilities. The application creates a user and an order, then prints "Done".

## Project Structure

- `app.py`: Main entry point
- `config.py`: Configuration settings
- `constants.py`: Application constants
- `models/`: Data models (User, Order)
- `repositories/`: Data access layer
- `services/`: Business logic layer
- `utils/`: Utility functions

## Setup

### Linux/macOS

Run the setup script:

```bash
chmod +x setup.sh
./setup.sh
```

This will create a virtual environment and install dependencies.

### Windows

Create a virtual environment manually:

```cmd
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

### Docker

Build and run the Docker container:

```bash
docker build -t python-project .
docker run python-project
```

## Running Tests

### Automatic Test Runner

Use the automatic test script to detect the environment and run appropriate tests:

```bash
python auto_test.py
```

This will run linting checks and log the results to `logs/test_run.log`.

### Manual Testing

#### Linux/macOS

```bash
./run_test.sh
```

#### Windows

```cmd
run_test.bat
```

#### Docker

The Dockerfile runs linting by default:

```bash
docker run python-project
```

## Log Interpretation

Test results are logged to `logs/test_run.log` with timestamps. Each entry includes:

- Timestamp
- Environment (OS and Docker status)
- Test output
- Final status: "TEST PASSED" or "TEST FAILED"

Example log entry:

```
[2023-10-01T12:00:00] Environment: windows, Docker: false
Running tests...
TEST PASSED
```

If tests fail, check the output for specific errors.