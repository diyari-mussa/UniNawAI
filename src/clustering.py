from fuzzywuzzy import fuzz
from fuzzywuzzy import process
from typing import List, Dict

def cluster_names(names: List[str], threshold: int = 80) -> Dict[str, List[str]]:
    """
    Cluster a list of names based on string similarity.
    Returns a dictionary where keys are the 'canonical' name (first found)
    and values are lists of similar names.
    """
    clusters = {}
    processed_names = set()

    # Sort names by length (heuristic: shorter names might be cleaner, or longer might be more specific)
    # For now, just sorting alphabetically to be deterministic
    sorted_names = sorted(names)

    for name in sorted_names:
        if name in processed_names:
            continue

        # Create a new cluster for this name
        clusters[name] = [name]
        processed_names.add(name)

        # Find similar names in the remaining list
        for other_name in sorted_names:
            if other_name in processed_names:
                continue
            
            # Calculate similarity
            # fuzz.ratio compares the entire string
            # fuzz.token_sort_ratio handles out of order words better
            similarity = fuzz.ratio(name, other_name)
            
            if similarity >= threshold:
                clusters[name].append(other_name)
                processed_names.add(other_name)
                
    return clusters
