//! Parser Test Suite
//!
//! This file is intended to be run as an integration test. It does not
//! compile or run the full Aura program, but instead focuses on feeding
//! source code to the parser and asserting that the resulting AST is correct
//! or that the errors produced are the ones we expect.

use aura_cli::lexer::lex;
use aura_cli::parser::Parser;
use aura_cli::ast::*; // Import AST nodes for assertions

fn parse_source(source: &str) -> Result<Vec<Stmt>, String> {
    let tokens = lex(source);
    let mut parser = Parser::new(tokens);
    let mut statements = Vec::new();
    while parser.peek().is_some() {
        statements.push(parser.parse_stmt()?);
    }
    Ok(statements)
}

#[test]
fn test_parse_let_statement_valid() {
    let source = "let x = 5;";
    let ast = parse_source(source).unwrap();
    assert_eq!(ast.len(), 1);
    // Further assertions on the structure of Stmt::Let would go here.
}

#[test]
fn test_parse_let_statement_invalid() {
    let source = "let x =;";
    let result = parse_source(source);
    assert!(result.is_err());
    // Assert on the specific error message.
}

#[test]
fn test_nested_if_else() {
    let source = r#"
        if a > b {
            if c > d {
                let x = 1;
            } else {
                let y = 2;
            }
        }
    "#;
    let ast = parse_source(source).unwrap();
    assert_eq!(ast.len(), 1);
    // Assert on the nested If structure.
}

#[test]
fn test_deeply_nested_expressions() {
    let source = "let x = 1 + (2 * (3 - (4 / 5)));";
    let ast = parse_source(source).unwrap();
    assert_eq!(ast.len(), 1);
    // Assert on the binary expression tree.
}

#[test]
fn test_parse_enum_def_unsupported() {
    let source = "enum Color { Red, Green }";
    let result = parse_source(source);
    // This should currently fail because enums are not fully parsed.
    // When implemented, this test will change to assert!(result.is_ok()).
    assert!(result.is_err());
}

#[test]
fn test_parse_match_unsupported() {
    let source = "match x { 1 => true, _ => false }";
    let result = parse_source(source);
    assert!(result.is_err());
}

#[test]
fn test_parse_generics_unsupported() {
    let source = "struct Box<T> { value: T }";
    // This test is tricky because the top-level parser is in `main`.
    // A true unit test would need to refactor that first.
    // For now, we acknowledge this is a gap.
}

#[test]
fn test_invalid_syntax_error_reporting() {
    let source = "let x = 5 + * 6;";
    let result = parse_source(source);
    assert!(result.is_err());
    // Ideally, assert that the error message is helpful.
    // e.g., "Unexpected token Star, expected an expression."
}
