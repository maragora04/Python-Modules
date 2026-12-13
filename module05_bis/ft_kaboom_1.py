print("=== Kaboom 1 ===")
print("Access to alchemy/grimoire/dark_spellbook.py directly")
print("Test import now - THIS WILL RAISE AN UNCAUGHT EXCEPTION")
try:
    from alchemy.grimoire.dark_spellbook import dark_spell_record
except ImportError as e:
    print(f"Caught error: {e}")

print(dark_spell_record("dark spell", "bats, frogs, cat"))
