import subprocess

try:
    result = subprocess.run(
            ["systemctl", "status", "sshd"],
            capture_output=True,
            text=True,
            check=True
    )

    print(result.stdout)

except subprocess.CalledProcessError as error:
    print("Command failed:", error)
