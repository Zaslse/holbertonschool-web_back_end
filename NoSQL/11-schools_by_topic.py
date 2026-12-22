#!/usr/bin/env python3
"""Search for schools by subject."""


def schools_by_topic(mongo_collection, topic):
    """Return schools whose topics array contains the requested topic."""
    return list(mongo_collection.find({"topics": topic}))
