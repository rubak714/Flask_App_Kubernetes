"""Offline application and manifest tests, no kubeconfig required."""

import unittest
from pathlib import Path

import yaml

from app.app import app


def spec(name):
    return yaml.safe_load(Path(f"k8s/{name}.yaml").read_text())["spec"]


class LabTests(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()
        self.deployment = spec("deployment")
        self.container = self.deployment["template"]["spec"]["containers"][0]

    def test_home(self):
        self.assertIn(b"Hello from Flask", self.client.get("/").data)

    def test_health(self):
        self.assertEqual(self.client.get("/healthz").json, {"status": "ok"})

    def test_service_selects_pods(self):
        labels = self.deployment["template"]["metadata"]["labels"]
        self.assertEqual(spec("service")["selector"], labels)
        self.assertEqual(self.deployment["selector"]["matchLabels"], labels)

    def test_service_and_probes_reach_the_app(self):
        port = self.container["ports"][0]
        self.assertEqual(port["containerPort"], 5000)
        self.assertEqual(spec("service")["ports"][0]["targetPort"], port["name"])
        for name in ("readinessProbe", "livenessProbe"):
            probe = self.container[name]["httpGet"]
            self.assertEqual(probe["port"], port["name"])
            self.assertEqual(self.client.get(probe["path"]).status_code, 200)
