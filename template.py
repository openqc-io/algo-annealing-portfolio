"""Ported from the in-image builtin registry (was added during
the enrichment phase; this file finishes the migration to a standalone
openqc-io/algo-* repo so the algorithm lives in the catalog like every
other one).

Sandbox: no imports — all logic is pure dict construction on Python
built-ins. See vortex_common.algorithm_executor.validate_template_ast
for the full rule set.
"""


class AlgorithmTemplate:

    def build(self, input_data, ctx):
        backend = ctx.get("backend", "auto") if isinstance(ctx, dict) else "auto"
        return {
            "type": "annealing",
            "backend_id": backend if backend != "auto" else "vortex-annealing-sim",
            "provider": "vortex",
            "annealing_config": {
                "problem_type": "qubo",
                "qubo": _portfolio_to_qubo(
                    input_data["returns"],
                    input_data["covariance"],
                    input_data.get("risk_factor", 0.5),
                    input_data.get("budget", 2),
                ),
                "num_reads": input_data.get("num_reads", 1000),
            },
        }

    def interpret(self, raw_result, input_data):
        result = raw_result
        return {
            "selected_assets": [i for i, v in enumerate(result.get("best_sample", {}).values()) if v == 1],
            "expected_return": sum(
                r for i, r in enumerate(input_data["returns"])
                if list(result.get("best_sample", {}).values())[i] == 1
            ) if result.get("best_sample") else 0,
            "portfolio_risk": abs(result.get("best_energy", 0)),
            "best_energy": result.get("best_energy"),
            "total_reads": result.get("total_reads", 0),
        }
