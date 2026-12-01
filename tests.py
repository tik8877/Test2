import unittest

from fastapi.testclient import TestClient

from main import app


client = TestClient(app)


class AppTests(unittest.TestCase):
    def test_root_serves_landing_page(self):
        response = client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertIn("<h2>Hello World!</h2>", response.text)

    def test_hello_endpoint(self):
        response = client.get("/hello")
        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.json(), {"message": "Hello world!"})

    def test_about_endpoint(self):
        response = client.get("/about")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"message": "О сайте"})

    def test_user_by_id_endpoint(self):
        response = client.get("/users/123")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"user_id": "123"})

    def test_user_query_endpoint(self):
        response = client.get("/users", params={"name": "Bob", "age": 30})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"user_name": "Bob", "user_age": "30"})

    def test_user_query_requires_age(self):
        response = client.get("/users", params={"name": "Bob"})
        self.assertEqual(response.status_code, 422)

    def test_notfound_endpoint(self):
        response = client.get("/notfound")
        self.assertEqual(response.status_code, 404)
        self.assertEqual(response.json(), {"message": "Resource Not Found"})


if __name__ == "__main__":
    unittest.main()
