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
    print("IPs:")
    pipeline = [
        {"$group": {"_id": "$ip", "count": {"$sum": 1}}},
        {"$sort": {"count": -1}},
        {"$limit": 10}
    ]
    for row in collection.aggregate(pipeline):
        print("\t{}: {}".format(row["_id"], row["count"]))


if __name__ == "__main__":
    with MongoClient("mongodb://localhost:27017") as client:
        log_stats(client.logs.nginx)
