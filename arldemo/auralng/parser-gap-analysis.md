# Parser Gap Analysis

This report compares the current hand-written parser against the formal `auralang.ebnf` grammar.

**Note**: The "Parser" here refers to the combination of the `main` loop in `compiler_main.rs` and the `Parser` struct in `parser.rs`.

---

| EBNF Rule | Implementation Status | Evidence / Notes |
|---|---|---|
| **Declarations** |
| `program` | **Partial** | The `main` loop handles a flat list of declarations, but there is no top-level `program` parsing function. |
| `module_decl` | **Partial** | Handled as a special case in the `main` loop. |
| `import_decl` | **Missing** | No concept of `import` or `use`. |
| `function_decl` | **Partial** | Handled in `main`. Does not support generics, return types (`->`), or nested functions. |
| `struct_decl` | **Partial** | Handled in `main`. Does not support generics. |
| `entity_decl` | **Partial** | Handled in `main`. Identical to `struct_decl`. |
| `enum_decl` | **Missing** | The `enum` keyword is a token, but there is no parsing logic. |
| `trait_decl` | **Missing** | The `trait` keyword is a token, but there is no parsing logic. |
| `impl_decl` | **Missing** | The `impl` keyword is a token, but there is no parsing logic. |
| `generic_params` | **Missing** | The parser cannot handle `<T>`. |
| `type` | **Missing** | Type annotations are not parsed or validated; they are skipped over to find parameter names. |
| **Statements** |
| `let_stmt` | **Partial** | Implemented, but does not support explicit type annotations (`let x: Int = ...`). |
| `if_stmt` | **Partial** | Implemented, but does not support `else if` chains correctly. |
| `while_stmt` | **Missing** | |
| `for_stmt` | **Missing** | |
| `match_stmt` | **Missing** | |
| `return_stmt` | **Implemented** | |
| `break_stmt` | **Missing** | |
| `continue_stmt` | **Missing** | |
| `block_stmt` | **Implemented** | The parser correctly handles `{ ... }` blocks. |
| **Expressions** |
| `assignment` | **Missing** | The parser only supports `let` declarations. It does not support re-assignment (e.g., `x = 5;`). |
| `logic_or`, `logic_and` | **Missing** | No support for `||` or `&&`. |
| `equality`, `comparison` | **Implemented** | `==`, `!=`, `<`, `<=`, `>`, `>=` are supported. |
| `term`, `factor` | **Implemented** | `+`, `-`, `*`, `/` are supported with correct precedence. |
| `unary` | **Missing** | No support for unary `-` or `!`. |
| `call` | **Partial** | Function calls are supported, but method calls are a hardcoded special case. Chained calls (`a.b().c()`) are not robustly supported. |
| `primary` | **Partial** | |
| `literal` | **Implemented** | `NUMBER`, `STRING`, `true`, `false` are supported. `nil` is not. |
| `struct_init` | **Implemented** | |
| `enum_variant` | **Missing** | `::` is incorrectly parsed as a string literal hack. |

---

### Summary

The current parser is **critically incomplete**. It covers less than 50% of the target grammar. The most significant gaps are:

1.  **No Support for Core Language Features**: Enums, Match, Loops, Traits, and Generics are entirely missing.
2.  **Flawed Top-Level Parsing**: The main parsing logic is outside the `Parser` struct, preventing nested declarations and proper scope handling.
3.  **Incomplete Expression Support**: Lacks logical operators, unary operators, and proper assignment.
4.  **Brittle Method/Property Access**: The dot (`.`) operator logic is a collection of special cases, not a robust system.
5.  **Incorrect Enum Variant Parsing**: The `::` operator is fundamentally broken.
