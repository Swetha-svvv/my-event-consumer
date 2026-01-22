import subprocess
import time

def test_integration_user_and_order():
    # Give consumer time to be ready
    time.sleep(2)

    # Run producer script
    result = subprocess.run(
        ["python", "producer-scripts/send_event.py"],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0
    assert "UserRegistrationEvent sent" in result.stdout
