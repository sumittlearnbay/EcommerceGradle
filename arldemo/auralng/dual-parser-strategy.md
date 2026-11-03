# Dual-Parser Migration Strategy

This document outlines the strategy for running the legacy hand-written parser and the new `pest`-based parser in parallel during the migration. This ensures safety, allows for continuous validation, and de-risks the final cut-over.

---

## 1. Command-Line Interface (CLI) Flag

A temporary command-line flag, `--parser`, will be added to the `aurac` compiler CLI.

- **`--parser=legacy`**: (Default) Forces the compiler to use the existing hand-written parser.
- **`--parser=pest`**: Forces the compiler to use the new `pest`-based parser.

This allows developers and CI to explicitly choose which parser to run, or to run both sequentially for comparison.

## 2. Compiler Architecture Modification

The `main` function in `aura-cli/src/compiler_main.rs` will be refactored to support this strategy.

### Current (Simplified):
```rust
fn main() {
    // ...
    let tokens = lex(source);
    let ast = parse_function_bodies(tokens); // Simplified representation
    let bytecode = generate_bytecode(ast);
    // ...
}
```

### Target (Dual-Parser Mode):
```rust
// In a new module, e.g., `aura-cli/src/parsing.rs`

// The legacy parser is wrapped in a function that returns the common AST.
fn run_legacy_parser(source: &str) -> Result<Vec<ast::Stmt>, String> {
    let tokens = lexer::lex(source);
    // ... existing complex parsing logic from main ...
    // This will require significant refactoring to isolate.
}

// The new pest parser also returns the common AST.
fn run_pest_parser(source: &str) -> Result<Vec<ast::Stmt>, String> {
    let pairs = PestAuraParser::parse(Rule::program, source)?;
    let cst = pairs.next().unwrap();
    ast_builder::build_ast_from_cst(cst)
}

// In `compiler_main.rs`
fn main() {
    // ...
    let parser_choice = std::env::args().find(|a| a.starts_with("--parser="));

    let ast = match parser_choice.as_deref() {
        Some("--parser=pest") => parsing::run_pest_parser(&raw_source)?,
        _ => parsing::run_legacy_parser(&raw_source)?, // Default to legacy
    };

    let bytecode = generate_bytecode(ast);
    // ...
}
```

## 3. Validation Suite

A new integration test suite will be created specifically for validating the parser migration.

**Test Workflow:**

For each test case (a string of Aura source code):

1.  **Parse with Legacy Parser**: Run `run_legacy_parser(source)`. If it succeeds, store the resulting `AST_legacy`.
2.  **Parse with Pest Parser**: Run `run_pest_parser(source)`. If it succeeds, store the resulting `AST_pest`.
3.  **Compare ASTs**:
    -   If both parsers succeed, assert that `AST_legacy == AST_pest`. The `ast::Stmt` and `ast::Expr` enums will need to derive `PartialEq` and `Debug` for this comparison to work.
    -   If the legacy parser fails (e.g., for new syntax like `match`), the test should assert that the `pest` parser succeeds. This validates new functionality.
    -   If both parsers are expected to fail (for invalid syntax), the test should assert that both return an `Err`.

**Example Test (`tests/parser_validation.rs`):**
```rust
#[test]
fn validate_let_statement_ast_equivalence() {
    let source = "let x = 10;";

    // The legacy parser must be refactored to be callable here.
    let legacy_ast = aura_cli::parsing::run_legacy_parser(source).unwrap();
    let pest_ast = aura_cli::parsing::run_pest_parser(source).unwrap();

    // This single assertion validates the entire chain for both parsers.
    assert_eq!(legacy_ast, pest_ast);
}

#[test]
fn validate_pest_parses_new_while_loop_syntax() {
    let source = "while true { let x = 1; }";

    // Legacy parser would fail.
    let legacy_result = aura_cli::parsing::run_legacy_parser(source);
    assert!(legacy_result.is_err());

    // Pest parser should succeed.
    let pest_result = aura_cli::parsing::run_pest_parser(source);
    assert!(pest_result.is_ok());
}
```

## 4. Migration Cut-over Plan

The migration will be complete when:

1.  The `pest` parser successfully parses 100% of the existing, valid language constructs.
2.  The AST equivalence test suite passes for all legacy features.
3.  The new feature test suite (for `match`, `while`, etc.) passes for the `pest` parser.

At this point, the `--parser` flag will be removed, the legacy parser code will be deleted, and the `pest` parser will become the one and only parser for the compiler.
