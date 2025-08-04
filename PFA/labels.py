import os

# Directory containing the annotation .txt files
annotations_dir = "./Facture sotunol/val/labels"  # Change this path as needed

# Mapping of labels
label_mapping = {"0": "3", "1": "4", "2": "5", "3": "6"}

# Loop through all text files in the directory
for filename in os.listdir(annotations_dir):
    if filename.startswith("IMGSo") and filename.endswith(".txt"):
        file_path = os.path.join(annotations_dir, filename)

        # Read and modify the file
        with open(file_path, "r") as file:
            lines = file.readlines()

        updated_lines = []
        for line in lines:
            parts = line.strip().split()
            if parts and parts[0] in label_mapping:
                parts[0] = label_mapping[parts[0]]  # Update label
            updated_lines.append(" ".join(parts))

        # Write changes back to the file
        with open(file_path, "w") as file:
            file.write("\n".join(updated_lines) + "\n")

        print(f"Updated: {filename}")

print("✅ All applicable files have been updated.")
