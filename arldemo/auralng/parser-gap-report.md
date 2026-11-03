# Parser Feature Gap Report (Legacy vs. Pest)

This report provides a feature-by-feature comparison between the legacy hand-written parser and the current `pest` parser spike, estimating the complexity to implement the missing functionality in `pest`.

---

| Feature | Legacy Parser Status | Pest Parser Spike Status | Gap | Implementation Complexity |
|---|---|---|---|---|
| **Top-Level Declarations** |
| `fn` Declarations | **Partial** (In `main`) | **Not Implemented** | Pest needs a top-level loop and AST mapping for `function_decl`. | **Medium** |
| `struct`/`entity` | **Partial** (In `main`) | **Not Implemented** | Pest needs grammar and AST mapping for `struct_decl`. | **Medium** |
| `module` | **Partial** (In `main`) | **Not Implemented** | Pest needs grammar and AST mapping for `module_decl`. | **Low** |
| **Statements** |
| `let` | **Implemented** | **Implemented** | None. | - |
| `if/else` | **Implemented** | **Implemented** | None. | - |
| `return` | **Implemented** | **Implemented** | None. | - |
| `while` / `for` | **Not Implemented** | **Not Implemented** | Pest needs grammar, AST nodes, and builder logic. | **Medium** |
| `break` / `continue` | **Not Implemented** | **Not Implemented** | Pest needs grammar, AST nodes, and builder logic. | **Low** |
| **Expressions** |
| Arithmetic | **Implemented** | **Implemented** | None. | - |
| Function Calls | **Implemented** | **Implemented** | None. | - |
| Struct Initialization | **Implemented** | **Not Implemented** | Pest needs `struct_init` grammar and AST mapping. | **Medium** |
| Field Access (`.`) | **Implemented** | **Not Implemented** | Pest's expression parser needs to be extended to handle member access. | **Medium** |
| **Advanced Features** |
| Enums & `::` | **Broken** (String hack) | **Not Implemented** | Pest needs `enum_decl` and `enum_variant` grammar and AST logic. This is a full implementation, not a gap fill. | **High** |
| `match` | **Not Implemented** | **Not Implemented** | Pest needs `match_stmt` and `match_arm` grammar and AST logic. | **High** |
| Traits & `impl` | **Not Implemented** | **Not Implemented** | Pest needs `trait_decl` and `impl_decl` grammar and AST logic. | **High** |
| Generics (`<T>`) | **Not Implemented** | **Not Implemented** | Pest needs grammar for generic parameters on structs, fns, etc. | **High** |

---
### Summary of Gaps

The Pest parser spike successfully replicates the most basic statement and expression parsing of the legacy implementation. However, the legacy parser's main advantage is its flawed, top-level loop in `compiler_main.rs` which can at least identify function and struct *declarations*, even if it can't parse them in a structured way.

**The primary gap is that the Pest parser currently only parses statements and expressions within a function body, not the function declarations themselves.**

To reach feature parity with the (flawed) legacy parser, the Pest implementation needs to add:
1.  A top-level parsing rule for declarations (`function_decl`, `struct_decl`).
2.  Grammar and AST logic for struct initialization and field access.

Achieving this parity is a **Medium** complexity task. Implementing the *rest* of the v0.1 spec (enums, match, loops, etc.) represents a **High** complexity task, but one that the Pest architecture is well-suited for.
