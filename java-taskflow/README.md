# TaskFlow

A small Java task-state service demonstrating immutable domain models and thread-safe in-memory storage.

## Requirements
- JDK 17+
- Gradle (or use a local Gradle wrapper)

## Test
```bash
gradle test
```

## Design notes
- `Task` is an immutable record with validated fields.
- `TaskStore` uses `ConcurrentHashMap` for concurrent access.
- Status updates use `computeIfPresent` to perform an atomic map update.

This is an educational service core; it does not yet expose an HTTP API or persistent database.
