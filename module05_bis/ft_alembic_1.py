import alchemy


print("=== Alembic 1 ===")
print("Accessing the alchemy module using 'import alchemy'")
print(f"Testing create_air: {alchemy.create_air()}")
print()
print("Now show that not all functions can be reached")
print("This will raise an exception!")
print("Testing the hidden create_earth: ", end="", flush=True)
try:
    print(f"{alchemy.create_earth()}")
except AttributeError as error:
    print(f"\nCaught: {error}")

# alchemy.create_earth is expected to have a mypy error

# !!!from the subject:
# ft_alembic_1.py will use import alchemy to go through the package interface,
# and then create air. It will then try to call create_earth()
# through that same
# interface: this must fail,
# even though alchemy/elements.py defines that very
# function. You may catch the exception or not,
# this is only for pedagogical purposes. A
# mypy error is expected here, on purpose.
