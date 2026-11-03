# Pest Migration Implementation Checklist

This document provides a step-by-step sequence for executing the full `pest` parser migration.

---

## Phase 1: Setup and Legacy Code Isolation

-   [ ] **1.1. Create New Modules**: Create the new, empty Rust modules within the `aura-cli` crate:
    -   `src/parsing/mod.rs`
    -   `src/parsing/pest_parser.rs`
    -   `src/parsing/ast_builder.rs`
    -   `src/parsing/legacy_parser.rs`
-   [ ] **1.2. Add Pest Dependencies**: Add `pest` and `pest_derive` to `aura-cli/Cargo.toml`.
-   [ ] **1.3. Isolate Legacy Parser Logic**:
    -   Move the hand-written `Parser` struct and its implementation from `src/parser.rs` to `src/parsing/legacy_parser.rs`.
    -   Carefully refactor the top-level parsing loop from `src/compiler_main.rs` into a public function `run_legacy_parser(source: &str) -> Result<Vec<ast::Stmt>, String>` inside `src/parsing/legacy_parser.rs`. This is a critical and complex step.
    -   Delete the now-empty `src/parser.rs`.
-   [ ] **1.4. Update `main` to Use Legacy Module**: Modify `compiler_main.rs` to call the new `run_legacy_parser` function. At this point, the compiler should function exactly as before, but with the old logic isolated.

## Phase 2: Pest Implementation (Parallel)

-   [ ] **2.1. Create Full Pest Grammar**: Create `src/auralang.pest` and implement the full v0.1 grammar as defined in `auralang.ebnf`.
-   [ ] **2.2. Implement Pest Parser**: In `src/parsing/pest_parser.rs`, create the `AuraParser` struct derived from `pest` and a public function `run_pest_parser(source: &str) -> Result<Vec<ast::Stmt>, String>`.
-   [ ] **2.3. Implement AST Builder**: In `src/parsing/ast_builder.rs`, write the logic to traverse the `pest` Concrete Syntax Tree (CST) and build the official `aura-cli::ast` nodes. This will be the largest coding task.
-   [ ] **2.4. Add `PartialEq` to AST**: Derive `PartialEq` and `Debug` on all AST `Stmt` and `Expr` enums to allow for direct comparison.

## Phase 3: Dual-Parser Validation

-   [ ] **3.1. Implement CLI Flag**: Add the `--parser=legacy|pest` flag to `compiler_main.rs` and the logic to switch between `run_legacy_parser` and `run_pest_parser`.
-   [ ] **3.2. Create Validation Test Suite**: Create a new integration test file, `tests/parser_validation.rs`.
-   [ ] **3.3. Write Equivalence Tests**: For every feature supported by the *legacy* parser, create a test that parses a source string with both parsers and asserts that their AST outputs are identical (`assert_eq!(legacy_ast, pest_ast)`).
-   [ ] **3.4. Write New Feature Tests**: For every feature *not* supported by the legacy parser (e.g., `while`, `match`), create a test that asserts the legacy parser `is_err()` and the pest parser `is_ok()`.
-   [ ] **3.5. Run and Fix**: Run the validation test suite continuously and fix bugs in the `pest` grammar or AST builder until all tests pass.

## Phase 4: Cut-over and Cleanup

-   [ ] **4.1. Change Default Parser**: In `compiler_main.rs`, change the default behavior to use the `pest` parser. The legacy parser is now officially deprecated.
-   [ ] **4.2. Final Validation**: Run the entire project's test suite (including the end-to-end tests) with the `pest` parser as the default to ensure no regressions have occurred in the full compiler pipeline.
-   [ ] **4.3. Remove Legacy Code**:
    -   Delete the `src/parsing/legacy_parser.rs` module.
    -   Delete the `src/lexer.rs` module (Pest handles lexing).
    -   Remove the `--parser` flag from `compiler_main.rs`.
-   [ ] **4.4. Documentation**: Update all relevant documentation to reflect the new parser architecture.

---

## Recommended Migration Sequence

The migration should be executed in the order specified by the phases above:

1.  **Isolate**: First, refactor the existing code without changing its behavior. This de-risks the process by creating a stable legacy baseline.
2.  **Implement**: Build the new parser in parallel, without affecting the production compiler pipeline.
3.  **Validate**: Use the dual-parser strategy to rigorously test the new implementation against the old one and verify new functionality.
4.  **Cut-over**: Once validation is 100% complete, perform the final, clean switch and remove the old code.
