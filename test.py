from validator import validate_schema
from repair_engine import repair_schema

schema = {
    "ui": {}
}

print("Original:")
print(schema)

errors = validate_schema(schema)

print("\nErrors:")
print(errors)

repaired = repair_schema(schema)

print("\nRepaired:")
print(repaired)