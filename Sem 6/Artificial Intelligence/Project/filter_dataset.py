import pandas as pd

def filter_large_csv(input_path, output_path, target_rows=1_200_000, chunk_size=500_000):
    relevant_types = {'Symptom', 'Condition', 'Treatment'}
    filtered_chunks = []
    total_rows = 0

    for chunk in pd.read_csv(input_path, chunksize=chunk_size):
        # Drop rows with missing key fields
        chunk = chunk.dropna(subset=['age', 'sex', 'country', 'trackable_value'])

        # Filter for relevant types
        chunk = chunk[chunk['trackable_type'].isin(relevant_types)]

        # Ensure numeric values
        chunk['trackable_value'] = pd.to_numeric(chunk['trackable_value'], errors='coerce')
        chunk = chunk.dropna(subset=['trackable_value'])

        # Sort by trackable_value
        chunk = chunk.sort_values(by='trackable_value', ascending=False)

        filtered_chunks.append(chunk)
        total_rows += len(chunk)

        if total_rows >= target_rows:
            break

    # Combine and trim
    final_df = pd.concat(filtered_chunks).sort_values(by='trackable_value', ascending=False).head(target_rows)
    final_df.to_csv(output_path, index=False)
    print(f"Saved filtered data to: {output_path}")

# Example usage
filter_large_csv('export.csv', 'filtered_sample_1.2M.csv')
