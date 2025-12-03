import json
import os
from typing import Dict, List

def save_clusters(clusters: Dict[str, List[str]], filepath: str):
    """
    Save the clusters to a JSON file in a structured format.
    """
    data = []
    for canonical, variations in clusters.items():
        entry = {
            "id": canonical, # In a real app, generate a UUID
            "standard_form": canonical,
            "variations": variations,
            # Placeholders for future AI enrichment
            "gender": "unknown",
            "origin": "unknown"
        }
        data.append(entry)
        
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print(f"Saved {len(data)} clusters to {filepath}")

def load_lookup_table(filepath: str) -> Dict[str, dict]:
    """
    Load the dataset and create a lookup table for O(1) access.
    Returns: { "variation": {standard_object} }
    """
    if not os.path.exists(filepath):
        return {}
        
    with open(filepath, 'r', encoding='utf-8') as f:
        data = json.load(f)
        
    lookup = {}
    for entry in data:
        for variation in entry["variations"]:
            lookup[variation] = entry
    return lookup
