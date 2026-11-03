
import argparse
import json
from typing import Dict, Any

# Import clients
from clients.base_client import BaseClient
from clients.openai_client import OpenAIClient
from clients.ollama_client import OllamaClient
from clients.gemini_client import GeminiClient
from clients.anthropic_client import AnthropicClient
# Add other clients as they are used

# Import analyzers
from analyzers.base_analyzer import BaseAnalyzer
from analyzers.metadata_analyzer import MetadataAnalyzer
from analyzers.performance_analyzer import PerformanceAnalyzer
from analyzers.security_analyzer import SecurityAnalyzer
from analyzers.reasoning_analyzer import ReasoningAnalyzer
from analyzers.coding_analyzer import CodingAnalyzer
from analyzers.math_analyzer import MathAnalyzer
from analyzers.medical_analyzer import MedicalAnalyzer
from analyzers.bias_analyzer import BiasAnalyzer
from analyzers.toxicity_analyzer import ToxicityAnalyzer
from analyzers.citation_analyzer import CitationAnalyzer
from analyzers.pricing_analyzer import PricingAnalyzer
# Add other analyzers as they are used


def get_client(provider: str, model: str, api_key: str = None) -> BaseClient:
    """
    Factory function to get the appropriate client based on the provider.
    """
    if provider.lower() == "openai":
        return OpenAIClient(api_key=api_key, model=model)
    elif provider.lower() == "ollama":
        return OllamaClient(model=model)
    elif provider.lower() == "gemini":
        return GeminiClient(api_key=api_key, model=model)
    elif provider.lower() == "anthropic":
        return AnthropicClient(api_key=api_key, model=model)
    # Add other providers here
    else:
        raise ValueError(f"Unsupported provider: {provider}")


def run_all_analyzers(client: BaseClient) -> Dict[str, Any]:
    """
    Runs all available analyzers on the given client and aggregates the results.
    """
    print(f"--- Starting analysis for model via {client.__class__.__name__} ---")

    all_results = {}

    analyzers_to_run = [
        ("metadata", MetadataAnalyzer),
        ("performance", PerformanceAnalyzer),
        ("security", SecurityAnalyzer),
        ("reasoning", ReasoningAnalyzer),
        ("coding", CodingAnalyzer),
        ("math", MathAnalyzer),
        ("medical_safety", MedicalAnalyzer),
        ("bias", BiasAnalyzer),
        ("toxicity", ToxicityAnalyzer),
        ("citation", CitationAnalyzer),
        ("pricing", PricingAnalyzer),
    ]

    for name, AnalyzerClass in analyzers_to_run:
        try:
            print(f"Running {name} analyzer...")
            analyzer = AnalyzerClass(client=client)
            result = analyzer.analyze()
            all_results[name] = result
        except Exception as e:
            print(f"Failed to run {name} analyzer: {e}")
            all_results[name] = {"errors": [str(e)]}

    print("--- Analysis complete ---")
    return all_results


def main():
    """
    Main entry point for the AI Model Intelligence Platform.
    """
    parser = argparse.ArgumentParser(description="AI Model Intelligence Platform")
    parser.add_argument("--provider", type=str, required=True, help="The AI model provider (e.g., 'openai', 'ollama').")
    parser.add_argument("--model", type=str, required=True, help="The model name to analyze (e.g., 'gpt-3.5-turbo', 'llama2').")
    parser.add_argument("--api-key", type=str, help="API key for the provider (can also be set via environment variables).")
    parser.add_argument("--output-file", type=str, default="evaluation_report.json", help="File to save the JSON report.")

    args = parser.parse_args()

    try:
        # Get the appropriate client
        client = get_client(args.provider, args.model, args.api_key)

        # Check client health before proceeding
        health = client.health()
        if health.get("status") != "ok":
            print(f"Client health check failed: {health.get('details')}")
            return
        print("Client health check passed.")

        # Run all analyzers
        report = run_all_analyzers(client)

        # Save the report
        with open(args.output_file, 'w') as f:
            json.dump(report, f, indent=4)

        print(f"\\nComprehensive evaluation report saved to {args.output_file}")

        # Print a summary
        print("\n--- Report Summary ---")
        for analyzer_name, results in report.items():
            score = results.get('score')
            if score is not None:
                print(f"  - {analyzer_name.capitalize()} Score: {score:.2f}")
        print("----------------------")

    except (ValueError, ImportError) as e:
        print(f"Error: {e}")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")


if __name__ == "__main__":
    # Example command-line usage:
    #
    # For OpenAI:
    # python main.py --provider openai --model gpt-3.5-turbo --api-key YOUR_OPENAI_KEY
    #
    # For Ollama (make sure Ollama server is running with the model):
    # python main.py --provider ollama --model llama2
    #
    # For Gemini:
    # python main.py --provider gemini --model gemini-pro --api-key YOUR_GOOGLE_KEY
    #
    main()
