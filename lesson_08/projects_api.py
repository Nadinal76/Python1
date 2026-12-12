import requests


class ProjectsApi:
    def __init__(self, base_url: str, token: str):
        self.base_url = base_url
        self.headers = {
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json"
        }

    def create_project(self, payload: dict, custom_headers: dict = None):
        headers = (
            custom_headers if custom_headers is not None else self.headers
        )
        return requests.post(
            f"{self.base_url}/projects",
            json=payload,
            headers=headers
        )

    def get_project(self, project_id: str, custom_headers: dict = None):
        headers = (
            custom_headers if custom_headers is not None else self.headers
        )
        return requests.get(
            f"{self.base_url}/projects/{project_id}",
            headers=headers
        )

    def update_project(
        self,
        project_id: str,
        payload: dict,
        custom_headers: dict = None
    ):
        headers = (
            custom_headers if custom_headers is not None else self.headers
        )
        return requests.put(
            f"{self.base_url}/projects/{project_id}",
            json=payload,
            headers=headers
        )
