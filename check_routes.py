from app.main import app

print("✅ Registered routes:")
for route in app.routes:
    print(f"{route.path} -> {route.name} [{', '.join(route.methods)}]")
