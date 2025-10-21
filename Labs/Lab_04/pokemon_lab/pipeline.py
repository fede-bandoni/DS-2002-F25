#!/usr/bin/env python3
import sys
import update_portfolio
import generate_summary

def run_production_pipeline():
    print("=== Starting Full Pokémon Portfolio Pipeline ===", file=sys.stderr)
    print("Step 1: Updating portfolio...", file=sys.stderr)
    update_portfolio.main()

    print("Step 2: Generating summary report...", file=sys.stderr)
    generate_summary.main()

    print("=== Pipeline Complete ===", file=sys.stderr)

if __name__ == "__main__":
    run_production_pipeline()
