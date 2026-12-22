#!/usr/bin/env python3
"""Add school records to MongoDB."""


def insert_school(mongo_collection, **kwargs):
    """Insert the supplied fields and return the new document ID."""
    return mongo_collection.insert_one(kwargs).inserted_id
