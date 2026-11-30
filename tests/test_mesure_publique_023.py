"""Vérifie la preuve réelle 0.2.3 et la séparation juge/avis humain, sans modèle."""
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import export_mesure_controlee as export

RUN = export.ROOT / "tests/runs/codex-web-v0.2.3-dcp-026-20261130-a"
RESERVES = {"cas-07", "cas-15", "cas-17"}


class MesurePublique023(unittest.TestCase):
    def test_preuve_56_roles_et_reserves_sans_reecrire_le_juge(self):
        result = export.verify_public_run(RUN)
        self.assertEqual(result, {"totals": {"RÉUSSITE": 28, "DEMI-RÉUSSITE": 0, "ÉCHEC": 0},
                                  "sessions": 56, "input_tokens": 6_931_541, "stop_checks": 6})
        review = export.load(RUN / "avis-humain-jo-20261201.json")
        self.assertEqual(set(review["reserves"]), RESERVES)
        # L'avis humain ne réécrit pas le juge : les trois cas réservés restent RÉUSSITE.
        for case in RESERVES:
            self.assertEqual(export.load(RUN / case / "judgment.json")["verdict"], "RÉUSSITE")
        self.assertEqual(export.load(RUN / "controle-citations.json")["occurrence_count"], 0)
        # Trois liens officiels du cas-05 restent sans ouverture reconnue : l'alerte est conservée.
        alertes = {item["case_id"]: item["citation_alerts"]
                   for item in export.load(RUN / "progression.json")["cases"] if item["citation_alerts"]}
        self.assertEqual(alertes, {"cas-05": 3})
        self.assertFalse(export.load(RUN / "provenance.json")["publication_ready"])


if __name__ == "__main__":
    unittest.main()
