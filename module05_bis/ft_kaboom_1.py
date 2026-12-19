print("=== Kaboom 1 ===")
print("Access to alchemy/grimoire/dark_spellbook.py directly")
print("Test import now - THIS WILL RAISE A CAUGHT EXCEPTION")
try:
    from alchemy.grimoire.dark_spellbook import dark_spell_record
except ImportError as e:
    print(f"Caught error: {e}")
try:
    ingredients = ["bats, frogs, eyeball"]
    print(dark_spell_record("dark spell", ingredients))
except NameError as e:
    print(f"Caught exception: {e}")

# yes, i decided to catch the exceptions.
