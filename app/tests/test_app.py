import unittest

from app.app import app


class ApplicationTests(unittest.TestCase):

    def setUp(self):
        app.config["TESTING"] = True
        self.client = app.test_client()

    def test_home_endpoint(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            response.json["application"],
            "self-healing-demo-api",
        )

    def test_health_endpoint(self):
        response = self.client.get("/health")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json["status"], "healthy")

    def test_readiness_endpoint(self):
        response = self.client.get("/ready")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json["status"], "ready")

    def test_work_endpoint(self):
        response = self.client.get("/work?iterations=10")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json["iterations"], 10)

    def test_work_rejects_invalid_iterations(self):
        response = self.client.get("/work?iterations=invalid")
        self.assertEqual(response.status_code, 400)

    def test_error_endpoint(self):
        response = self.client.get("/error")
        self.assertEqual(response.status_code, 500)

    def test_metrics_endpoint(self):
        self.client.get("/work?iterations=10")
        response = self.client.get("/metrics")

        self.assertEqual(response.status_code, 200)
        self.assertIn(
            b"app_requests_total",
            response.data,
        )


if __name__ == "__main__":
    unittest.main()
