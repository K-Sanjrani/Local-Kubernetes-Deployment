#!/usr/bin/env python3
"""Test script to validate the TOML file."""

import tomllib
import traceback

def test_toml():
    try:
        with open(r"C:\Users\KAMRAN TECH\Desktop\hackathon 2\todo chatbot\.qwen\commands\sp.reverse-engineer.toml", "rb") as f:
            data = tomllib.load(f)
        print("SUCCESS: TOML file is valid")
        print(f"Keys found: {list(data.keys())}")
        print(f"Description: {data.get('description', 'Not found')}")
        return True
    except Exception as e:
        print(f"ERROR: {e}")
        print("Traceback:")
        traceback.print_exc()
        return False

if __name__ == "__main__":
    test_toml()