import importlib


REAGENTS = {
    "pandas": "Data manipulation",
    "numpy": "Numerical computation"}  # name, purpose


def check_reagents() -> list[str]:
    missing: list[str] = []
    print("Checking dependencies:")
    for name, purpose in REAGENTS.items():
        try:
            module = importlib.import_module(name)
        except ImportError:
            print(f"[MISSING] {name} - {purpose} unavailable")
            missing.append(name)
            continue
        version = getattr(module, "__version__", "unknown")
        print(f"[OK] {name} ({version}) - {purpose} ready")
    return missing


def print_install_help(missing: list[str]) -> None:
    print()
    print("Missing reagents: " + ", ".join(missing))
    print("Install them with one of:")
    print("pip: pip install -r ex0/requirements.txt")
    print("Poetry: poetry install")


def print_comparison() -> None:
    print()
    print("pip vs Poetry:")
    print("requirements.txt declares what to install; "
          "pip resolves it at install time.")
    print("pyproject.toml declares the same constraints, and Poetry pins the "
          "resolved versions in poetry.lock so every install is identical.")


def main() -> None:
    print("REAGENT STATUS: Loading reagents...")
    print()
    missing = check_reagents()
    print_comparison()
    if missing:
        print_install_help(missing)
    else:
        print()
        print("All reagents present and accounted for.")


if __name__ == "__main__":
    main()

# pip is Python's package installer.
# It downloads packages from PyPI and
# installs them into the active environment.
# That's its core job, and it does it well,
# but it doesn't manage your project as a whole.

# Poetry is a project and dependency manager
# built on top of the same ecosystem.
# Its stable,
# It installs packages too,
# but it also tracks what your project needs,
# resolves version conflicts,
# locks exact versions, so its the same in every machine
# and can create and manage the virtual environment for you.
# the pyproject states what it needs,
# instead of relying on whatever happens to be installed.
