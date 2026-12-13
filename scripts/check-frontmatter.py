#!/usr/bin/env python3
"""Check Markdown front matter under docs/ against the JSON Schemas in schemas/frontmatter/.

Standard library only. Supports the JSON Schema keywords used by these schemas:
type, required, properties, additionalProperties (false), enum, pattern,
minLength, minItems, uniqueItems, items. Any other keyword fails closed.
Offline; reads files only and never writes.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCHEMA_DIR = ROOT / "schemas" / "frontmatter"
SUPPORTED = {"$schema", "$id", "title", "description", "type", "required", "properties",
             "additionalProperties", "enum", "pattern", "minLength", "minItems",
             "uniqueItems", "items"}


def parse_front_matter(text):
    """Return (dict, None) or (None, reason). Values are JSON when they start with a quote or bracket, else raw strings."""
    if not text.startswith("---\n"):
        return None, "no front matter at the very top of the file"
    end = text.find("\n---\n", 4)
    if end == -1:
        return None, "front matter block is not closed"
    data = {}
    for number, line in enumerate(text[4:end].splitlines(), start=2):
        if not line.strip():
            continue
        if ":" not in line:
            return None, f"line {number} is not a key: value pair"
        key, value = line.split(":", 1)
        value = value.strip()
        if value[:1] in ('"', "["):
            try:
                value = json.loads(value)
            except json.JSONDecodeError:
                return None, f"line {number} has malformed {key.strip()} value"
        data[key.strip()] = value
    return data, None


def check(value, schema, path, errors):
    unsupported = set(schema) - SUPPORTED
    if unsupported:
        errors.append(f"{path}: schema uses unsupported keywords {sorted(unsupported)}")
        return
    expected = schema.get("type")
    kinds = {"object": dict, "string": str, "array": list}
    if expected and not isinstance(value, kinds[expected]):
        errors.append(f"{path}: expected {expected}")
        return
    if "enum" in schema and value not in schema["enum"]:
        errors.append(f"{path}: {value!r} is not one of {schema['enum']}")
    if "pattern" in schema and isinstance(value, str) and not re.search(schema["pattern"], value):
        errors.append(f"{path}: {value!r} does not match {schema['pattern']}")
    if "minLength" in schema and isinstance(value, str) and len(value) < schema["minLength"]:
        errors.append(f"{path}: shorter than {schema['minLength']}")
    if isinstance(value, list):
        if "minItems" in schema and len(value) < schema["minItems"]:
            errors.append(f"{path}: fewer than {schema['minItems']} items")
        if schema.get("uniqueItems") and len(set(map(str, value))) != len(value):
            errors.append(f"{path}: items are not unique")
        if "items" in schema:
            for index, item in enumerate(value):
                check(item, schema["items"], f"{path}[{index}]", errors)
    if isinstance(value, dict):
        for name in schema.get("required", []):
            if name not in value:
                errors.append(f"{path}: missing required field '{name}'")
        props = schema.get("properties", {})
        for name, sub in value.items():
            if name in props:
                check(sub, props[name], f"{path}.{name}", errors)
            elif schema.get("additionalProperties") is False:
                errors.append(f"{path}: unknown field '{name}'")


def schema_for(path):
    if path.parent == ROOT / "docs" / "adr":
        return SCHEMA_DIR / "adr.schema.json"
    return SCHEMA_DIR / "doc.schema.json"


def targets():
    docs = ROOT / "docs"
    files = sorted(docs.glob("*.md")) + sorted((docs / "adr").glob("*.md"))
    return [p for p in files if p.is_file()]


def main():
    failures = 0
    schemas = {}
    for schema_file in sorted(SCHEMA_DIR.glob("*.schema.json")):
        schemas[schema_file.name] = json.loads(schema_file.read_text(encoding="utf-8"))
    for path in targets():
        rel = path.relative_to(ROOT)
        schema = schemas[schema_for(path).name]
        data, reason = parse_front_matter(path.read_text(encoding="utf-8"))
        errors = []
        if reason:
            errors.append(reason)
        else:
            check(data, schema, "frontmatter", errors)
        if errors:
            failures += 1
            for error in errors:
                print(f"FAIL {rel}: {error}")
        else:
            print(f"ok   {rel}")
    print(f"{len(targets()) - failures} passed, {failures} failed")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
