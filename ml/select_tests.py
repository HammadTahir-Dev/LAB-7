import sys

mapping = {"app/orders.py": "tests/test_orders.py", "app/inventory.py": "tests/test_inventory.py"}
changed = sys.argv[1:]
matched = sorted({mapping[path] for path in changed if path in mapping})
print("pytest " + (" ".join(matched) if matched else "tests"))
