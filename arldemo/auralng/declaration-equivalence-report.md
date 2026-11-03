# Declaration-Level Equivalence Report

This report analyzes the gap in parsing top-level declarations and outlines the final step required to achieve full parser replacement.

---

## 1. Current State of Declaration Parsing

Currently, top-level declarations (`fn`, `struct`, `module`) are **not** handled by either the legacy `Parser` struct or the new `pest` parser. Instead, this logic resides in a manual `while` loop within `aura-cli/src/compiler_main.rs`.

- **Legacy Path**: The `main` loop iterates through tokens, finds a keyword like `fn`, and then manually consumes subsequent tokens to extract the function name, parameters, and body. It then invokes the `Parser` struct on just the token stream for the function body.
- **Pest Path**: The `pest` parser is currently only invoked on function bodies, mirroring the legacy path. It does not yet parse the full source file from the top down.

This is the **single largest remaining piece of technical debt** in the parsing pipeline.

---

## 2. Gap Analysis

| Declaration Type | Legacy `main` Loop | Pest Parser | Status |
|---|---|---|---|
| `fn` | **Supported (Ad-hoc)** | **Not Implemented** | **CRITICAL GAP** |
| `struct` / `entity` | **Supported (Ad-hoc)** | **Not Implemented** | **CRITICAL GAP** |
| `module` | **Supported (Ad-hoc)** | **Not Implemented** | **CRITICAL GAP** |

The `pest` grammar (`auralang.pest`) has rules defined for these declarations (`function_decl`, `program`), but the `run_pest_parser` function and the AST builder do not yet use them.

---

## 3. Path to Equivalence

To close this final gap, the following steps are required:

1.  **Update `run_pest_parser`**: Modify the entry point of the pest parser to use `Rule::program` as the starting rule, which will parse the entire file, including all top-level declarations.
2.  **Extend AST Builder**: Add logic to the `ast_builder` to handle `function_decl`, `struct_decl`, etc., and construct a top-level AST structure (e.g., `Vec<Declaration>`).
3.  **Refactor `compiler_main.rs`**: This is the most critical step. The entire `while` loop responsible for parsing declarations must be **deleted**. It will be replaced by a single call to `run_pest_parser(source)`. The output will be a complete AST for the entire file, which can then be passed to the code generator.

---

## 4. Conclusion

While statement and expression parsing has reached parity, **declaration-level equivalence has not yet been achieved** because the legacy implementation for it is an ad-hoc loop outside of the main parser.

The `pest` parser is fully capable of handling this, but the work to implement the top-level parsing logic and refactor `compiler_main.rs` remains. This is the final, necessary step before the legacy parser can be completely removed.
