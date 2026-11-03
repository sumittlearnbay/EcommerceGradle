use pest::Parser;
use pest::iterators::Pair;
use pest::prec_climber::{PrecClimber, Operator, Assoc};

#[derive(Parser)]
#[grammar = "auralang.pest"]
pub struct AuraParser;

// --- Minimal AST Definition ---
#[derive(Debug)]
pub enum AstNode {
    FunctionDecl { name: String, params: Vec<(String, String)>, return_type: Option<String>, body: Vec<AstNode> },
    LetStmt { name: String, value: Box<AstNode> },
    ReturnStmt { value: Box<AstNode> },
    IfStmt { condition: Box<AstNode>, body: Vec<AstNode>, else_body: Option<Vec<AstNode>> },
    Call { name: String, args: Vec<AstNode> },
    BinaryExpr { op: String, left: Box<AstNode>, right: Box<AstNode> },
    Identifier(String),
    StringLiteral(String),
    NumberLiteral(i64),
}

// --- Precedence Climber for Expressions ---
lazy_static::lazy_static! {
    static ref PREC_CLIMBER: PrecClimber<Rule> = {
        PrecClimber::new(vec![
            Operator::new(Rule::op_add, Assoc::Left) | Operator::new(Rule::op_sub, Assoc::Left),
            Operator::new(Rule::op_mul, Assoc::Left) | Operator::new(Rule::op_div, Assoc::Left),
        ])
    };
}

// --- AST Builder ---
fn build_ast_from_pair(pair: Pair<Rule>) -> AstNode {
    match pair.as_rule() {
        Rule::function_decl => {
            let mut inner = pair.into_inner();
            let name = inner.next().unwrap().as_str().to_string();
            let mut params = vec![];
            let mut return_type = None;
            let mut body = vec![];

            for p in inner {
                match p.as_rule() {
                    Rule::param => {
                        let mut param_inner = p.into_inner();
                        let param_name = param_inner.next().unwrap().as_str().to_string();
                        let param_type = param_inner.next().unwrap().as_str().to_string();
                        params.push((param_name, param_type));
                    },
                    Rule::type_ => return_type = Some(p.as_str().to_string()),
                    Rule::block => body = p.into_inner().map(build_ast_from_pair).collect(),
                    _ => {}
                }
            }
            AstNode::FunctionDecl { name, params, return_type, body }
        }
        Rule::let_stmt => {
            let mut inner = pair.into_inner();
            let name = inner.next().unwrap().as_str().to_string();
            let value = Box::new(build_ast_from_pair(inner.next().unwrap()));
            AstNode::LetStmt { name, value }
        }
        Rule::return_stmt => {
            let value = Box::new(build_ast_from_pair(pair.into_inner().next().unwrap()));
            AstNode::ReturnStmt { value }
        }
        Rule::if_stmt => {
            let mut inner = pair.into_inner();
            let condition = Box::new(build_ast_from_pair(inner.next().unwrap()));
            let body = inner.next().unwrap().into_inner().map(build_ast_from_pair).collect();
            let else_body = inner.next().map(|p| p.into_inner().map(build_ast_from_pair).collect());
            AstNode::IfStmt { condition, body, else_body }
        }
        Rule::expr => {
            let pairs = pair.into_inner();
            PREC_CLIMBER.climb(
                pairs,
                |pair: Pair<Rule>| build_ast_from_pair(pair),
                |left: AstNode, op: Pair<Rule>, right: AstNode| {
                    AstNode::BinaryExpr {
                        op: op.as_str().to_string(),
                        left: Box::new(left),
                        right: Box::new(right),
                    }
                },
            )
        }
        Rule::call => {
            let mut inner = pair.into_inner();
            let name = inner.next().unwrap().as_str().to_string();
            let args = inner.map(build_ast_from_pair).collect();
            AstNode::Call { name, args }
        }
        Rule::identifier => AstNode::Identifier(pair.as_str().to_string()),
        Rule::string_literal => AstNode::StringLiteral(pair.into_inner().next().unwrap().as_str().to_string()),
        Rule::number_literal => AstNode::NumberLiteral(pair.as_str().parse().unwrap()),
        _ => build_ast_from_pair(pair.into_inner().next().unwrap()) // Fallback for wrapper rules
    }
}

fn parse_source(source: &str) -> Result<Vec<AstNode>, pest::error::Error<Rule>> {
    let pairs = AuraParser::parse(Rule::program, source)?;
    Ok(pairs.map(build_ast_from_pair).collect())
}

fn main() {
    let examples = [
        ("Example 1", "fn add(a: Int, b: Int) -> Int {\nreturn a + b;\n}"),
        ("Example 2", "fn main() {\nlet x = 10;\nlet y = add(x, 20);\n}"),
        ("Example 3", "if score > 50 {\nreturn \"PASS\";\n} else {\nreturn \"FAIL\";\n}"),
    ];

    for (name, source) in &examples {
        println!("--- Parsing {} ---", name);
        match parse_source(source) {
            Ok(ast) => println!("{:#?}\n", ast),
            Err(e) => println!("ERROR: {}\n", e),
        }
    }
}
