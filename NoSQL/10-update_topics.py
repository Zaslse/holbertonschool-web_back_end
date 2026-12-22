#!/usr/bin/env python3
"""Manage the topics taught at a school."""


def update_topics(mongo_collection, name, topics):
    """Replace the topics of all schools with the given name."""
    mongo_collection.update_many({"name": name}, {"$set": {"topics": topics}})
