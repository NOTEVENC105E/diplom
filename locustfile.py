from locust import HttpUser, task, between


class TestingAppUser(HttpUser):
    wait_time = between(1, 3)
    username = "student"
    password = "Test123456!"

    def on_start(self):
        # Вход в систему перед тестами
        response = self.client.get("/login/")
        csrf_token = response.cookies.get("csrftoken", "")

        self.client.post("/login/", {
            "username": self.username,
            "password": self.password,
        }, headers={"X-CSRFToken": csrf_token})

    @task(3)
    def home_page(self):
        self.client.get("/")

    @task(2)
    def available_tests(self):
        self.client.get("/attempts/")

    @task(2)
    def history(self):
        self.client.get("/attempts/history/")

    @task(1)
    def profile(self):
        self.client.get("/profile/")