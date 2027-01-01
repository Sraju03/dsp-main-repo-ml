
#!/usr/bin/env bash
set -euo pipefail

# Find Airflow project directory
AIRFLOW_PROJECT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# Configure Airflow home
export AIRFLOW_HOME="$AIRFLOW_PROJECT_DIR"

echo "======================================"
echo "        STARTING APACHE AIRFLOW"
echo "======================================"

# Activate virtual environment
source "$AIRFLOW_HOME/.venv/bin/activate"

# Display versions
echo "Python: $(python --version)"
echo "Airflow: $(airflow version)"
echo "Airflow Home: $AIRFLOW_HOME"

# Start all Airflow components
echo "Starting Airflow..."

exec airflow standalone
