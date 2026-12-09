import csv
from datetime import datetime
import json
import time
import urllib.error
import urllib.request

BASE_URL = "https://jsonplaceholder.typicode.com"

TEST_CASES = [
    {
        "name": "GET Single Post",
        "method": "GET",
        "endpoint": "/posts/1",
        "payload": None,
        "expected_status": 200,
    },
    {
        "name": "POST Create New Post",
        "method": "POST",
        "endpoint": "/posts",
        "payload": {"title": "QA Test Title", "body": "Testing POST endpoint", "userId": 1},
        "expected_status": 201,
    },
    {
        "name": "PUT Update Existing Post",
        "method": "PUT",
        "endpoint": "/posts/1",
        "payload": {"id": 1, "title": "Updated QA Title", "body": "Updated content", "userId": 1},
        "expected_status": 200,
    },
    {
        "name": "DELETE Remove Post",
        "method": "DELETE",
        "endpoint": "/posts/1",
        "payload": None,
        "expected_status": 200,
    },
    {
        "name": "GET Invalid Endpoint (Negative Test)",
        "method": "GET",
        "endpoint": "/invalid_route",
        "payload": None,
        "expected_status": 404,
    },
]


def run_tests():
    results = []
    for test in TEST_CASES:
        url = f"{BASE_URL}{test['endpoint']}"
        data = json.dumps(test["payload"]).encode("utf-8") if test["payload"] else None
        headers = {"Content-Type": "application/json; charset=UTF-8"} if data else {}
        req = urllib.request.Request(url, data=data, headers=headers, method=test["method"])

        start_time = time.perf_counter()
        try:
            with urllib.request.urlopen(req, timeout=10) as response:
                actual_status = response.getcode()
        except urllib.error.HTTPError as err:
            actual_status = err.code
        except urllib.error.URLError as err:
            actual_status = f"ERROR ({err.reason})"

        response_ms = round((time.perf_counter() - start_time) * 1000, 2)
        passed = actual_status == test["expected_status"]
        status_label = "PASS" if passed else "FAIL"

        results.append({
            "Timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "Test Name": test["name"],
            "Method": test["method"],
            "Endpoint": test["endpoint"],
            "Expected Status": test["expected_status"],
            "Actual Status": actual_status,
            "Response Time (ms)": response_ms,
            "Result": status_label,
        })
        print(f"[{status_label}] {test['name']} -> Status: {actual_status} ({response_ms} ms)")

    with open("test_report.csv", mode="w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=results[0].keys())
        writer.writeheader()
        writer.writerows(results)

    print("\nSaved full execution log to test_report.csv")


if __name__ == "__main__":
    run_tests()