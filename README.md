# Portfolio Optimization (Annealing)

Solve Markowitz mean-variance portfolio selection for 4 assets via QUBO encoding on the annealing solver. Compare with QAOA-portfolio to evaluate gate vs annealing paradigm tradeoffs.

## Provenance

This algorithm was ported from the in-image builtin registry in
`vortex-common/vortex_common/algorithm_executor.py` during the
M-DoD-B (Migration Done) phase. The algorithm itself is unchanged;
it now lives in this standalone repo so it ingests through the
canonical catalog sync pipeline (algorithm.json + template.py at a
pinned commit), like every other algorithm.

## Input

```json
{
  "type": "object",
  "required": [
    "returns",
    "covariance"
  ],
  "properties": {
    "returns": {
      "type": "array",
      "items": {
        "type": "number"
      },
      "description": "Expected returns per asset"
    },
    "covariance": {
      "type": "array",
      "items": {
        "type": "array",
        "items": {
          "type": "number"
        }
      },
      "description": "Covariance matrix"
    },
    "risk_factor": {
      "type": "number",
      "description": "Risk aversion factor (default 0.5)"
    },
    "budget": {
      "type": "integer",
      "description": "Max assets to select (default 2)"
    },
    "num_reads": {
      "type": "number",
      "description": "Annealing samples (default 1000)"
    }
  }
}
```

## Output

```json
{
  "type": "object",
  "properties": {
    "selected_assets": {
      "type": "array"
    },
    "expected_return": {
      "type": "number"
    },
    "portfolio_risk": {
      "type": "number"
    },
    "best_energy": {
      "type": "number"
    }
  }
}
```

## License

Apache-2.0 — see [LICENSE](./LICENSE).
