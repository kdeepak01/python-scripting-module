import subprocess

result = subprocess.run(
        ["systemctl", "is-active", "sshd"],
        capture_output=True,
        text=True
)

print("Return code:", result.returncode)
print("Output:", result.stdout)

