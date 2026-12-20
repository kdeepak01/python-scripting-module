import subprocess

result = subprocess.run(
        ["systemctl", "is-active", "firewalld"],
        capture_output=True,
        text=True
)

if result.returncode == 0:
    print("Firewall is running")
else:
    print("Firewall is not running")

# or

print(result.stdout.strip())
    
