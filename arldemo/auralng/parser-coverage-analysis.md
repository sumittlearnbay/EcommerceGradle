# Pest Parser Coverage Analysis

This report assesses the feature coverage of the current `pest`-based parser spike against the AuraLang v0.1 specification.

---

| Language Feature | Pest Grammar | AST Builder | Status | Gaps & Missing Mappings |
|---|---|---|---|---|
| **Core Syntax** |
| `let` Statements | **Fully Supported** | **Fully Supported** | **Fully Supported** | None. |
| Function Declarations | **Partially Supported** | **Not Implemented** | **Not Implemented** | The grammar rule `function_decl` exists, but the top-level parsing loop and AST builder do not handle it. |
| Function Calls | **Fully Supported** | **Fully Supported** | **Fully Supported** | None. |
| `return` Statements | **Fully Supported** | **Fully Supported** | **Fully Supported** | None. |
| Arithmetic Expressions | **Fully Supported** | **Fully Supported** | **Fully Supported** | `PrecClimber` handles this robustly. |
| `if/else` Statements | **Fully Supported** | **Fully Supported** | **Fully Supported** | Nested `if/else` is supported. |
| Identifiers & Literals | **Fully Supported** | **Fully Supported** | **Fully Supported** | None. |
| **Unsupported Features** |
| Modules & Imports | **Not Implemented** | **Not Implemented** | **Not Implemented** | Grammar rules `module_decl` and `import_decl` are missing. |
| Loops (`for`, `while`) | **Not Implemented** | **Not Implemented** | **Not Implemented** | Keywords are in the lexer, but no grammar rules or AST mappings exist. |
| Loop Control (`break`, `continue`) | **Not Implemented** | **Not Implemented** | **Not Implemented** | No grammar rules or AST mappings exist. |
| Enums | **Not Implemented** | **Not Implemented** | **Not Implemented** | No `enum_decl` or `enum_variant` (`::`) grammar rules. |
| Match Expressions | **Not Implemented** | **Not Implemented** | **Not Implemented** | No `match_stmt` grammar rule. |
| Traits & Implementations | **Not Implemented** | **Not Implemented** | **Not Implemented** | No `trait_decl` or `impl_decl` grammar rules. |
| Generics | **Not Implemented** | **Not Implemented** | **Not Implemented** | Grammar does not support `<T>` syntax for types or declarations. |
| Structs & Entities | **Not Implemented** | **Not Implemented** | **Not Implemented** | No `struct_decl` or `entity_decl` grammar rules. |
| **Collections** |
| `List<T>`, `Map<K,V>`, `Set<T>` | **Not Implemented** | **Not Implemented** | **Not Implemented** | No support for generic type parameters. |
| Method Calls (`.get()`) | **Not Implemented** | **Not Implemented** | **Not Implemented** | The grammar only supports simple function calls, not method calls on an object. |

---
### Summary

The current Pest parser spike **successfully covers the most basic building blocks** of the language: variable declarations, simple expressions, and `if/else` control flow.

However, it is **missing approximately 80% of the v0.1 language specification**. Crucially, it does not yet handle top-level declarations like functions, structs, or enums, which are fundamental to writing any complete program. The AST builder is similarly limited to the small subset of implemented grammar rules.
