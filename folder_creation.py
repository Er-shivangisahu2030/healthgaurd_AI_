import os

folders = [
    "dataset",
    "notebooks",
    "models",
    "dashboard",
    "alerts",
    "screenshots",
    "reports"
]

files = [
    "app.py",
    "train_model.py",
    "requirements.txt",
    "README.md"
]

# Create folders
for folder in folders:
    os.makedirs(folder, exist_ok=True)

# Create files
for file in files:
    if not os.path.exists(file):
        open(file, "w").close()

print("✅ HealthGuard AI project structure created successfully!")