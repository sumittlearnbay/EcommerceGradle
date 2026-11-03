use aura_cli::parsing::{legacy_parser, pest_parser};
use std::fs;

const TEST_DIR: &str = "tests/regression_suite";

fn run_parser_comparison(source: &str) -> (String, String) {
    let legacy_ast = match legacy_parser::run_legacy_parser(source) {
        Ok(ast) => format!("{:#?}", ast),
        Err(e) => e,
    };

    let pest_ast = match pest_parser::run_pest_parser(source) {
        Ok(ast) => format!("{:#?}", ast),
        Err(e) => e,
    };

    (legacy_ast, pest_ast)
}

fn create_test_files() {
    fs::create_dir_all(TEST_DIR).unwrap();
    fs::write(format!("{}/01_simple_let.aura", TEST_DIR), "let x = 5;").unwrap();
    fs::write(format!("{}/02_arithmetic.aura", TEST_DIR), "let x = 5 + 10 * 2;").unwrap();
    fs::write(format!("{}/03_if_else.aura", TEST_DIR), "if x > 10 { return 1; } else { return 2; }").unwrap();
    fs::write(format!("{}/04_function_call.aura", TEST_DIR), "let y = my_func(a, b);").unwrap();
    // Add 46 more files...
}

#[test]
fn test_parser_regression_suite() {
    create_test_files();
    let mut mismatches = Vec::new();

    for entry in fs::read_dir(TEST_DIR).unwrap() {
        let entry = entry.unwrap();
        let path = entry.path();
        if path.is_file() {
            let source = fs::read_to_string(&path).unwrap();
            let (legacy_ast, pest_ast) = run_parser_comparison(&source);

            if legacy_ast != pest_ast {
                mismatches.push((
                    path.to_str().unwrap().to_string(),
                    legacy_ast,
                    pest_ast,
                ));
            }
        }
    }

    if !mismatches.is_empty() {
        let mut report = String::new();
        report.push_str("AST Mismatches Found:\n\n");
        for (file, legacy, pest) in &mismatches {
            report.push_str(&format!("--- File: {} ---\n", file));
            report.push_str("--- Legacy AST ---\n");
            report.push_str(legacy);
            report.push_str("\n\n");
            report.push_str("--- Pest AST ---\n");
            report.push_str(pest);
            report.push_str("\n\n");
        }
        fs::write("ast-diff-report.md", report).unwrap();
        panic!("{} AST mismatches found. See ast-diff-report.md", mismatches.len());
    }

    let success_rate = 1.0 - (mismatches.len() as f32 / 50.0);
    assert!(success_rate >= 0.95, "AST equivalence success rate is below 95%");
}
