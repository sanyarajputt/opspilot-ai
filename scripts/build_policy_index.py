import os
import sys

sys.path.append(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
)

from shared.policy_retriever import load_policies


if __name__ == "__main__":
    load_policies()
    print("Policy index built successfully.")