# Output contracts

## Define
Fields, types, required or optional, allowed values, length, missing-data behavior, error shape, extra fields allowed or not.

## Example
```json
{"status": "ok | needs_input | failed",
 "summary": "string, max 60 words",
 "items": [{"name": "string", "due_date": "YYYY-MM-DD or null"}],
 "missing": ["string"]}
```
Rules to state with it:
- Use null when the source gives no value. Do not guess.
- Use `needs_input` and fill `missing` when a required input is absent.
- Return only the object when a program will parse it.

## Human-readable outputs
Specify reading order, not decoration: what comes first, section names, table columns, target length.

## Validate in code
A request for valid JSON does not guarantee it. Parse, check the schema, and retry once with the error message. Use native structured output where the platform offers it.

## Units and formats
Fix date format, time zone, currency code, measurement units, decimal style and citation style.

## Done criteria
State when to stop: "Done when every row has a category or is listed under `missing`."
