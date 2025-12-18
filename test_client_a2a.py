import requests
import uuid
import json

BASE_URL = "http://127.0.0.1:8000/api/agent"

def test_discovery():
    print("--- 1. TEST DÉCOUVERTE ---")
    response = requests.get(f"{BASE_URL}/info/")
    print(json.dumps(response.json(), indent=2, ensure_ascii=False))

def test_task_submission():
    print("--- 2. TEST ENVOI DE TÂCHE ---")

    task_payload = {
        "task_id": str(uuid.uuid4()),
        "sender_agent_id": "agent-client-test",
        "type": "task_request",
        "payload": {
            "action": "summarize",
            "content": "Django est un framework web Python de haut niveau qui encourage un développement rapide et une conception propre et pragmatique."
        }
    }

    response = requests.post(f"{BASE_URL}/tasks/", json=task_payload)
    print(json.dumps(response.json(), indent=2, ensure_ascii=False))

if __name__ == "__main__":
    test_discovery()
    test_task_submission()
