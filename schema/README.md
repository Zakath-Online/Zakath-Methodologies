# Methodology config schema

[methodology-config.schema.json](methodology-config.schema.json) is a JSON Schema (draft 2020-12) for the machine-readable `config.json` of each methodology. It mirrors `MethodologyConfig` in [Zakath-Engine](https://github.com/Zakath-Online/Zakath-Engine/blob/main/docs/methodology-model.md).

The schema checks **structure only**:

- every asset and liability category is present;
- treatments, proportions, nisab and hawl rules use the allowed shapes;
- decimals are strings, and proportions and rates lie in the allowed ranges;
- no unknown fields.

It says nothing about whether a value is correct. Correctness comes from the reviewed specification.

## Validating locally

```bash
python -m pip install -r scripts/requirements.txt
python scripts/validate_configs.py
```

CI runs the same check on every pull request. Published methodologies must also replace the template's placeholder `id` and empty `rate`.

## Editor support

Add this line to a config to get completion and inline validation in most editors:

```json
"$schema": "https://methodology.zakath.online/schema/methodology-config.schema.json"
```

That URL resolves once methodology.zakath.online is hosted. Until then, point your editor at the file in this repository.
