
#!/usr/bin/env bash
set -euo pipefail

# Find the Airflow project directory
AIRFLOW_PROJECT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# Configure Airflow
export AIRFLOW_HOME="$AIRFLOW_PROJECT_DIR"

echo "======================================"
echo "       AIRFLOW ENVIRONMENT SETUP"
echo "======================================"

# Activate virtual environment
if [[ ! -f "$AIRFLOW_HOME/.venv/bin/activate" ]]; then
    echo "ERROR: Virtual environment not found."
    exit 1
fi

source "$AIRFLOW_HOME/.venv/bin/activate"

# Create required directories
mkdir -p "$AIRFLOW_HOME"/{dags,logs,plugins,config}

# Verify installation
echo "Python version:"
python --version

echo "Airflow version:"
airflow version

# Initialize metadata database
echo "Initializing Airflow metadata database..."

airflow db migrate

echo "======================================"
echo "       SETUP COMPLETED"
echo "======================================"
echo "Airflow Home: $AIRFLOW_HOME"
echo "DAGs folder: $AIRFLOW_HOME/dags"
echo "Metadata DB: $AIRFLOW_HOME/airflow.db"
