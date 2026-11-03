# Pest Migration Architecture

This document outlines the target architecture for the AuraLang compiler after migrating to a `pest`-based parser and assesses the reusability of existing components.

---

## 1. Target Architecture

The migration's primary goal is to replace the hand-written parser with a generated one while keeping the surrounding components stable. The AST serves as the contract between the parser and the rest of the compiler.

### Current Architecture:

```
[Aura Source Code]
       │
       ▼
[Lexer (in compiler_main.rs)]
       │
       ▼
[Hand-written Parser (in parser.rs + compiler_main.rs)]
       │
       ▼
[AST (in ast.rs)]
       │
       ▼
[Code Generator (in codegen.rs)]
       │
       ▼
[BytecodeProgram (in aura-shared)]
       │
       ▼
[Bincode Serializer]
       │
       ▼
[VM Runtime]
```

### Target Architecture:

```
[Aura Source Code]
       │
       ▼
[Pest Parser (from auralang.pest)]
(Lexes and Parses in one step)
       │
       ▼
[AST Builder (New Rust module)]
(Converts Pest's Concrete Syntax Tree to our AST)
       │
       ▼
[AST (in ast.rs)]
       │
       ▼
(The rest of the pipeline remains unchanged)
[Code Generator (in codegen.rs)]
       │
       ▼
[BytecodeProgram (in aura-shared)]
       │
       ▼
[Bincode Serializer]
       │
       ▼
[VM Runtime]
```

---

## 2. Reusable Component Analysis

| Component | Classification | Justification |
|---|---|---|
| **AST** (`ast.rs`) | **Reuse As-Is** | The existing `Expr` and `Stmt` enums are the target data structure. The new parser's entire job is to produce this exact AST. It will need to be *extended* for new features, but the core structures are reusable. |
| **Type System** | **Reuse As-Is** | The type system is currently implicit within the AST and the `Value` enum in `aura-shared`. It is not affected by the parser change. |
| **Code Generator** (`codegen.rs`) | **Reuse As-Is** | The code generator consumes the AST. As long as the new parser produces a semantically identical AST for the supported language subset, the code generator requires no changes for the migration itself. |
| **Bytecode Serializer** | **Reuse As-Is** | The serialization logic (`bincode` and `BytecodeProgram`) is completely independent of the parsing frontend. |
| **VM Runtime** | **Reuse As-Is** | The VM is also completely independent of the parser. It only consumes the final bytecode. |
| **Test Suite** | **Needs Adapter** | The existing end-to-end tests are valuable for final validation. However, a new suite of parser-specific tests is required. The existing tests will need to be adapted to run under the dual-parser strategy. |

---

## 3. Parser Mapping Table

This table maps the logic of the old parser to the rules of the new `pest` grammar and the target AST nodes.

| Current Parser Rule (Function/Logic) | Pest Grammar Rule | Target AST Node |
|---|---|---|
| `main` loop for `fn` | `function_decl` | `Stmt::FnDef` (New/Implied) |
| `parse_stmt` for `let` | `let_stmt` | `Stmt::Let` |
| `parse_stmt` for `return` | `return_stmt` | `Stmt::Return` |
| `parse_stmt` for `if/else` | `if_stmt` | `Stmt::If` |
| `parse_comparison` | `equality`, `comparison` | `Expr::Binary` |
| `parse_additive` | `term` | `Expr::Binary` |
| `parse_multiplicative` | `factor` | `Expr::Binary` |
| `parse_primary` for calls | `call` | `Expr::Call` |
| `parse_primary` for literals | `literal` | `Expr::Literal` |
| `parse_primary` for identifiers | `identifier` | `Expr::Variable` |
| `parse_primary` for struct init | `struct_init` | `Expr::Instantiate` |

---

## 4. Estimated Migration Effort

| Subsystem | Effort | Notes |
|---|---|---|
| **Pest Grammar (`auralang.pest`)** | **Medium** | Requires translating the full EBNF into Pest syntax and testing it thoroughly. The spike has de-risked this. |
| **AST Builder** | **High** | This is the largest piece of new Rust code. It must walk the Pest CST and correctly construct the existing AST. Requires careful handling of all grammar rules. |
| **Compiler CLI & Build System** | **Medium** | Involves adding the `pest` dependencies, build script (`build.rs`) for the parser generator, and implementing the `--parser` flag. |
| **Test Suite** | **Medium** | Requires creating the dual-parser test runner and writing new unit tests for the parser logic. |
| **Legacy Parser Removal** | **Low** | Once the migration is validated, deleting the old files (`parser.rs`, parts of `compiler_main.rs`) is straightforward. |
| **Overall Effort** | **High** | This is a significant but well-defined architectural change. |
