#cli entry 

import argparse
import sys
import re

def validate_hash(hash_id):
    stripped_hash = hash_id.strip()
    if not stripped_hash:
        raise argparse.ArgumentTypeError("Transaction ID cannot be empty.")
    
    # This regex ensures ONLY 0-9 and a-f are present
    if not re.fullmatch(r"^[0-9a-fA-F]+$", stripped_hash):
        raise argparse.ArgumentTypeError(f"Invalid hex string: '{stripped_hash}'")
    
    if len(stripped_hash) != 64:
        print(f"Warning: Typical hash length is 64, but got {len(stripped_hash)}.", file=sys.stderr)
    return stripped_hash

def main():
    parser = argparse.ArgumentParser(description="Process a transaction hash")

    parser.add_argument(
        "--txid",
        type=validate_hash,
        help="The 64-character transaction ID hash",
        required=True
    )
    try:
        args = parser.parse_args()
        print(f"Validated Hash: {args.txid}")
    except SystemExit:
        # argparse automatically exits non-zero on ArgumentTypeError
        sys.exit(1)

if __name__ == "__main__":
    main()