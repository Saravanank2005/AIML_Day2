import importlib.metadata
import platform
import sys

KEY_PACKAGES = ["pytest", "pip"]


def main():
    print(f"Python: {platform.python_version()} ({sys.executable})")
    missing = False
    for pkg in KEY_PACKAGES:
        try:
            ver = importlib.metadata.version(pkg)
            print(f"{pkg}: {ver}")
        except importlib.metadata.PackageNotFoundError:
            print(f"{pkg}: NOT INSTALLED")
            missing = True
    return 1 if missing else 0


if __name__ == "__main__":
    sys.exit(main())
