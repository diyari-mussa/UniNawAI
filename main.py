import os
from src.normalization import normalize_text, is_likely_name
from src.clustering import cluster_names
from src.storage import save_clusters

def load_names(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        return [line.strip() for line in f if line.strip()]

def main():
    data_path = os.path.join("data", "sample_names.txt")
    output_path = os.path.join("data", "golden_dataset.json")
    
    print(f"Loading names from {data_path}...")
    raw_names = load_names(data_path)
    
    print("Normalizing names...")
    normalized_names = []
    for name in raw_names:
        norm = normalize_text(name)
        if is_likely_name(norm):
            normalized_names.append(norm)
        else:
            print(f"  Filtered out: {name} -> {norm}")
    
    # Remove duplicates and empty strings after normalization
    unique_names = list(set(filter(None, normalized_names)))
    
    print(f"Found {len(unique_names)} unique normalized names.")
    
    print("Clustering names (Simulated AI grouping)...")
    clusters = cluster_names(unique_names)
    
    print("\nClusters Found:")
    for canonical, variations in clusters.items():
        print(f"  {canonical}: {variations}")
        
    print(f"\nSaving dataset to {output_path}...")
    save_clusters(clusters, output_path)

if __name__ == "__main__":
    main()
