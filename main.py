# SPDX-License-Identifier: MIT
import os
import sys

ENTRY_TEXT = "Solana's 400ms finality means money arrives before you finish reading this sentence"

def main():
    # Determine output directory
    if len(sys.argv) > 1:
        dest_dir = sys.argv[1]
    elif 'OUTPUT_DIR' in os.environ:
        dest_dir = os.environ['OUTPUT_DIR']
    elif os.path.exists('/output'):
        dest_dir = '/output'
    else:
        dest_dir = 'output'
    
    # Create directory and write entry.txt
    os.makedirs(dest_dir, exist_ok=True)
    with open(os.path.join(dest_dir, 'entry.txt'), 'w', encoding='utf-8') as f:
        f.write(ENTRY_TEXT)

if __name__ == '__main__':
    main()
