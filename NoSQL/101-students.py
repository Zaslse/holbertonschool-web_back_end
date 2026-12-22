#!/usr/bin/env python3
"""Rank students by their mean topic score."""


def top_students(mongo_collection):
    """Return student records with the highest averages first."""
    return mongo_collection.aggregate([
        {"$addFields": {"averageScore": {"$avg": "$topics.score"}}},
        {"$sort": {"averageScore": -1}}
    ])
