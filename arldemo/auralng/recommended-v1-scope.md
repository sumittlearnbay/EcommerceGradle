# Recommended AuraLang v1 Scope

This document defines the minimal, realistic scope for a stable v1.0 release of AuraLang. The goal is to provide a solid foundation for a useful, modern language, while deferring more complex or specialized features to later versions or external packages.

---

## v1.0: Core Language & Basic Networking

The theme for v1.0 is **"A Practical, Concurrent Systems Language."**

### Language Core (COMPLETE)

All fundamental language features must be fully implemented, tested, and stable.

- **Variables, Functions, Structs, Enums, If/Else, Arithmetic:** All existing features must be bug-free.
- **Error Handling:** The compiler and VM must **never panic** on user input or invalid code. All panics should be replaced with `Result` types and user-friendly error messages.
- **Concurrency (`async`/`await`):** A non-negotiable feature for a modern systems language. The compiler must support `async`/`await` syntax, and the AVM must have an integrated async runtime.
- **FFI (Rust):** A safe, well-defined interface for calling Rust code is critical for bootstrapping the ecosystem and providing an escape hatch for performance-critical or missing functionality.

### Standard Library (MINIMAL BUT USEFUL)

The standard library should provide the tools necessary to build a simple web service.

- **Collections:** `List`, `Map`, and `Set` must be fully implemented and robust.
- **HTTP Client/Server:** A basic, blocking (or simple async) HTTP client and server. This makes the language immediately useful for the most common use case: web services.
- **SQLite Driver:** A safe, low-level wrapper around the `rusqlite` crate. This provides a simple, embedded persistence option without the complexity of a full ORM.

### Toolchain (STABLE)

- **Compiler:** Must be robust, provide clear error messages, and be split into maintainable modules.
- **VM:** Must be stable, secure (basic sandboxing), and performant enough for real-world use.

---

## v2.0: Advanced Language Features & Ecosystem

- **Traits & Generics:** These are complex features that can be deferred to a second major release.
- **Advanced Concurrency (Actors):** Build an actor framework on top of the v1 async runtime.
- **ORM:** With a stable language and database driver, the community can begin building ORMs.

---

## v3.0: Enterprise & Specialization

- **Advanced FFI (WASM):** Target the web and serverless environments.
- **Performance Optimization:** Deep profiling and optimization of the compiler and VM.

---

## External Packages (Community-Driven)

These features are important but are too specialized or have too much surface area for the core team to maintain. They are perfect candidates for community-owned packages.

- **Kafka Client**
- **OpenTelemetry / Prometheus Library**
- **Advanced Web Frameworks**
- **Specialized Database Drivers (Postgres, MySQL, etc.)**
- **FFI (Java, Python, etc.)**
- **JWT Library** (While important, it can start as an external package and be promoted to the standard library later if needed).
