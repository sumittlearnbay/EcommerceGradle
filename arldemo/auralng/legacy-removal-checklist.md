# Legacy Parser Removal Checklist

This checklist provides the definitive steps for the final removal of all legacy parser code from the `aura-cli` crate. This phase should only be executed after all tests in the `full-compiler-validation.md` are passing with the `pest` parser as the default.

---

## Phase 1: Pre-Removal Verification

-   [ ] **1.1. Confirm All Tests Green**: Execute the full test suite (`cargo test --all`) and ensure 100% of tests are passing. This includes unit tests, integration tests, and the parser regression suite.
-   [ ] **1.2. Confirm Default Parser**: Verify that the default parser in `compiler_main.rs` is set to `pest` and that no code paths invoke the legacy parser during a standard compilation.

## Phase 2: Code Deletion and Refactoring

-   [ ] **2.1. Delete Legacy Parser Module**:
    -   Delete the file: `aura-cli/src/parsing/legacy_parser.rs`.
-   [ ] **2.2. Remove Legacy Parser from Module Tree**:
    -   In `aura-cli/src/parsing/mod.rs`, remove the line `pub mod legacy_parser;`.
-   [ ] **2.3. Remove Dual-Parser CLI Flag**:
    -   In `compiler_main.rs`, delete the code that parses and handles the `--parser` command-line argument.
-   [ ] **2.4. Remove Parser Dispatch Logic**:
    -   In `compiler_main.rs`, remove the `match` statement that switches between `pest_parser::run_pest_parser` and `legacy_parser::run_legacy_parser`.
    -   The `main` function should now *only* call the `pest_parser`.
-   [ ] **2.5. Remove Legacy Test Code**:
    -   In the parser regression test suite (`tests/parser_regression.rs`), remove all code related to running the legacy parser and comparing its output. The tests should be refactored to act as snapshot tests for the `pest` parser's AST output.

## Phase 3: Final Cleanup and Verification

-   [ ] **3.1. Run `cargo check`**: Ensure the project still compiles without errors after the deletions.
-   [ ] **3.2. Run `cargo clippy`**: Fix any warnings that may have resulted from the removal of the legacy code.
-   [ ] **3.3. Run Full Test Suite Again**: Execute `cargo test --all` one final time to guarantee that the removal of the legacy code did not introduce any regressions or side effects.
-   [ ] **3.4. Update Documentation**:
    -   Remove any mention of the legacy parser from internal documentation.
    -   Update `parser-debt-report.md` and other relevant reports to mark the legacy issues as "Resolved".

---

## Completion

Once all items on this checklist are complete, the parser migration is officially finished. The compiler architecture is now unified under a single, modern, and maintainable parsing system.
