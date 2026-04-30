"""
Tests unitaires pour les benchmarks de mémoire agent.

Executez avec : python -m pytest implementations/tests/ -v
"""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))

import pytest

from implementations.base_benchmark import BaseBenchmark, Metrics
from implementations.mem0.benchmark import Mem0Benchmark
from implementations.letta.benchmark import LettaBenchmark
from implementations.openviking.benchmark import OpenVikingBenchmark
from implementations.cognee.benchmark import CogneeBenchmark


# ── Fixtures ─────────────────────────────────────────────────

@pytest.fixture
def mem0_bench():
    return Mem0Benchmark()

@pytest.fixture
def letta_bench():
    return LettaBenchmark()

@pytest.fixture
def openviking_bench():
    return OpenVikingBenchmark()

@pytest.fixture
def cognee_bench():
    return CogneeBenchmark()


# ── Tests Metrics ────────────────────────────────────────────

class TestMetrics:
    def test_default_values(self):
        m = Metrics()
        assert m.precision == 0.0
        assert m.write_times == []
        assert m.read_times == []
        assert m.errors == 0
        assert m.total_writes == 0

    def test_to_dict(self):
        m = Metrics(precision=0.75, total_writes=5)
        d = m.to_dict()
        assert d["precision"] == 0.75
        assert d["total_writes"] == 5


# ── Tests BaseBenchmark ──────────────────────────────────────

class TestBaseBenchmark:
    def test_abstract_cannot_instantiate(self):
        with pytest.raises(TypeError):
            BaseBenchmark("test")  # type: ignore

    def test_compute_summary_no_data(self):
        class Dummy(BaseBenchmark):
            def add_memory(self, *a, **kw): return None
            def query_memory(self, *a, **kw): return []

        b = Dummy("dummy")
        s = b.compute_summary()
        assert s["framework"] == "dummy"
        assert s["precision"] == 0.0
        assert s["total_operations"] == 0

    def test_save_results_creates_json(self, tmp_path, mem0_bench):
        # Redirige le répertoire de résultats
        mem0_bench._results_dir = tmp_path
        path = mem0_bench.save_results({"extra": "data"})
        assert os.path.exists(path)
        import json
        with open(path) as f:
            data = json.load(f)
        assert data["framework"] == "mem0"
        assert data["extra"] == "data"


# ── Tests mem0 ───────────────────────────────────────────────

class TestMem0Benchmark:
    def test_add_and_query(self, mem0_bench):
        mid = mem0_bench.add_memory("Test mémoire mem0", session_id="test")
        assert mid is not None
        assert mid.startswith("mem_")

    def test_query_finds_content(self, mem0_bench):
        mem0_bench.add_memory("Le framework mem0 utilise une API simple.", session_id="test")
        results = mem0_bench.query_memory("mem0", session_id="test")
        assert len(results) > 0
        assert "mem0" in results[0].lower()

    def test_timed_add_records_metrics(self, mem0_bench):
        mid = mem0_bench.timed_add("Test timing", session_id="timing")
        assert mid is not None
        assert len(mem0_bench.metrics.write_times) == 1
        assert mem0_bench.metrics.total_writes == 1

    def test_timed_query_records_metrics(self, mem0_bench):
        mem0_bench.add_memory("Données de test", session_id="qtest")
        mem0_bench.timed_query("test", session_id="qtest")
        assert len(mem0_bench.metrics.read_times) == 1
        assert mem0_bench.metrics.total_reads == 1

    def test_update_memory(self, mem0_bench):
        mid = mem0_bench.add_memory("Contenu original", session_id="update")
        assert mem0_bench.update_memory(mid, "Contenu modifié")
        results = mem0_bench.query_memory("modifié", session_id="update")
        assert any("modifié" in r for r in results)

    def test_delete_memory(self, mem0_bench):
        mid = mem0_bench.add_memory("À supprimer", session_id="delete")
        assert mem0_bench.count_memories("delete") == 1
        assert mem0_bench.delete_memory(mid)
        assert mem0_bench.count_memories("delete") == 0

    def test_count_memories(self, mem0_bench):
        mem0_bench.add_memory("M1", session_id="count")
        mem0_bench.add_memory("M2", session_id="count")
        mem0_bench.add_memory("M3", session_id="other")
        assert mem0_bench.count_memories("count") == 2
        assert mem0_bench.count_memories("other") == 1
        assert mem0_bench.count_memories() == 3


# ── Tests letta ──────────────────────────────────────────────

class TestLettaBenchmark:
    def test_add_episodic(self, letta_bench):
        mid = letta_bench.add_memory("Expérience de test", session_id="test")
        assert mid is not None

    def test_add_semantic(self, letta_bench):
        mid = letta_bench.add_semantic("La Terre tourne autour du Soleil", session_id="test")
        assert mid is not None
        results = letta_bench.get_memory_by_type("semantic", "test")
        assert len(results) > 0

    def test_add_procedural(self, letta_bench):
        mid = letta_bench.add_procedural("Pour compiler: gcc main.c -o main", session_id="test")
        assert mid is not None
        results = letta_bench.get_memory_by_type("procedural", "test")
        assert len(results) > 0

    def test_query_with_type_tag(self, letta_bench):
        letta_bench.add_semantic("Python est un langage interprété", session_id="types")
        letta_bench.add_memory("J'ai utilisé Python hier", session_id="types")
        results = letta_bench.query_memory("Python", session_id="types")
        assert len(results) >= 2
        assert any("[sema]" in r for r in results)
        assert any("[epis]" in r for r in results)

    def test_cross_session_isolation(self, letta_bench):
        letta_bench.add_memory("Secret A", session_id="session_a")
        letta_bench.add_memory("Secret B", session_id="session_b")
        results = letta_bench.query_memory("Secret", session_id="session_a")
        texts = " ".join(results)
        assert "Secret A" in texts
        assert "Secret B" not in texts


# ── Tests OpenViking ─────────────────────────────────────────

class TestOpenVikingBenchmark:
    def test_add_and_query(self, openviking_bench):
        mid = openviking_bench.add_memory(
            "Projet Alpha: budget 50k",
            session_id="projet_alpha",
            metadata={"context": "projets"}
        )
        assert mid is not None
        assert mid.startswith("ov_")

    def test_context_switching(self, openviking_bench):
        openviking_bench.add_memory("Données projet A", metadata={"context": "projet_a"})
        openviking_bench.add_memory("Données projet B", metadata={"context": "projet_b"})

        # Sans switch, pas de boost
        results_default = openviking_bench.query_memory("Données")
        assert len(results_default) > 0

        # Avec switch sur projet_a, boosté
        openviking_bench.switch_context("projet_a")
        results_boosted = openviking_bench.query_memory("Données")
        # Les résultats devraient être différents (ordre ou scoring)
        assert len(results_boosted) > 0

    def test_list_contexts(self, openviking_bench):
        openviking_bench.add_memory("Test", metadata={"context": "ctx1"})
        openviking_bench.add_memory("Test", metadata={"context": "ctx2"})
        contexts = openviking_bench.list_contexts()
        assert "ctx1" in contexts
        assert "ctx2" in contexts


# ── Tests cognee ─────────────────────────────────────────────

class TestCogneeBenchmark:
    def test_add_and_query(self, cognee_bench):
        mid = cognee_bench.add_memory("Le chat dort sur le canapé", session_id="test")
        assert mid is not None
        assert mid.startswith("cg_")

    def test_query_extracts_entities(self, cognee_bench):
        cognee_bench.add_memory("L'intelligence artificielle transforme la recherche médicale", session_id="ia")
        results = cognee_bench.query_memory("intelligence artificielle recherche", session_id="ia")
        assert len(results) > 0

    def test_entity_extraction(self, cognee_bench):
        cognee_bench.add_memory("Python est excellent pour le数据分析 et le machine learning", session_id="dev")
        results = cognee_bench.query_memory("machine learning", session_id="dev")
        assert len(results) > 0

    def test_entity_count(self, cognee_bench):
        cognee_bench.add_memory("Premier test", session_id="ec")
        cognee_bench.add_memory("Deuxième test", session_id="ec")
        assert cognee_bench.get_entity_count() == 2


# ── Test d'intégration du scénario ───────────────────────────

class TestScenarioIntegration:
    def test_scenario_runs_on_mem0(self, mem0_bench):
        from implementations.scenarios.test_scenario import run_scenario
        results = run_scenario(mem0_bench)
        assert results["framework"] == "mem0"
        assert results["total_operations"] > 0
        assert 0 <= results["precision"] <= 1.0

    def test_scenario_all_frameworks(self):
        from implementations.scenarios.test_scenario import run_scenario
        for bench_cls in [Mem0Benchmark, LettaBenchmark, OpenVikingBenchmark, CogneeBenchmark]:
            b = bench_cls()
            results = run_scenario(b)
            assert results["framework"] == b.framework_name
            assert results["total_operations"] > 0