#!/usr/bin/env python3
"""Summarize Nginx requests stored in MongoDB."""
from pymongo import MongoClient


def log_stats(collection):
    """Print request totals, method counts and GET status checks."""
    print("{} logs".format(collection.count_documents({})))
    print("Methods:")
    for method in ("GET", "POST", "PUT", "PATCH", "DELETE"):
        count = collection.count_documents({"method": method})
        print("\tmethod {}: {}".format(method, count))
    checks = collection.count_documents({"method": "GET", "path": "/status"})
    print("{} status check".format(checks))


if __name__ == "__main__":
    with MongoClient("mongodb://localhost:27017") as client:
        log_stats(client.logs.nginx)
