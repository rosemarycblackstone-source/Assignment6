"""
Dynamic Programming Assignment - Longest Common Subsequence
Implement three versions: naive recursive, memoization, and tabulation.
"""

import json
import time
import sys

# Increase recursion depth for memoization on larger sequences
sys.setrecursionlimit(2000)

# ============================================================================
# PART 1: NAIVE RECURSIVE SOLUTION
# ============================================================================

def lcs_recursive(seq1, seq2):
    """
    Find the length of longest common subsequence using pure recursion.
    Time Complexity: O(2^(n+m))
    """
    # Base case - if either sequence is empty, LCS length is 0
    if not seq1 or not seq2:
        return 0
    
    # If last characters match, LCS length = 1 + LCS of remaining sequences
    if seq1[-1] == seq2[-1]:
        return 1 + lcs_recursive(seq1[:-1], seq2[:-1])
    
    # If last characters don't match, try removing last char from each sequence, take max
    else:
        return max(lcs_recursive(seq1, seq2[:-1]), 
                   lcs_recursive(seq1[:-1], seq2))


# ============================================================================
# PART 2: MEMOIZATION (TOP-DOWN WITH CACHING)
# ============================================================================

def lcs_memoization(seq1, seq2):
    """
    Find the length of longest common subsequence using memoization.
    Time Complexity: O(m*n)
    """
    memo = {}

    def helper(i, j):
        # Check cache before computing
        if (i, j) in memo:
            return memo[(i, j)]
        
        # Base case
        if i == 0 or j == 0:
            return 0
        
        # Recursive logic
        if seq1[i-1] == seq2[j-1]:
            result = 1 + helper(i-1, j-1)
        else:
            result = max(helper(i, j-1), helper(i-1, j))
            
        # Store result in cache before returning
        memo[(i, j)] = result
        return result

    return helper(len(seq1), len(seq2))


# ============================================================================
# PART 3: TABULATION (BOTTOM-UP WITH TABLE)
# ============================================================================

def lcs_tabulation(seq1, seq2):
    """
    Find the length of longest common subsequence using tabulation.
    Time Complexity: O(m*n)
    """
    m, n = len(seq1), len(seq2)
    # Create a 2D table initialized with 0
    # dp[i][j] = LCS length of seq1[0..i] and seq2[0..j]
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    
    # Fill table row by row
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if seq1[i-1] == seq2[j-1]:
                # If characters match: diagonal value + 1
                dp[i][j] = dp[i-1][j-1] + 1
            else:
                # If characters don't match: max of left or top cell
                dp[i][j] = max(dp[i-1][j], dp[i][j-1])
                
    return dp[m][n]


# ============================================================================
# TESTING & TIMING (DO NOT MODIFY BELOW THIS LINE)
# ============================================================================

def load_sequence(filename):
    """Load DNA sequence from JSON file."""
    try:
        with open(f"sequences/{filename}", "r") as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"Error: {filename} not found. Did you run sequence_generator.py?")
        return None


def test_small_cases():
    """Test all implementations on small known cases."""
    print("="*70)
    print("TESTING ON SMALL CASES")
    print("="*70 + "\n")
    
    test_cases = [
        ("AGGTAB", "GXTXAYB", 4),   # LCS: GTAB
        ("ABCDGH", "AEDFHR", 3),    # LCS: ADH
        ("ABC", "AC", 2),           # LCS: AC
        ("", "ABC", 0),             # LCS: empty
    ]
    
    for seq1, seq2, expected in test_cases:
        print(f"Test: '{seq1}' vs '{seq2}'")
        print(f"  Expected LCS length: {expected}")
        
        for name, func in [("Recursive", lcs_recursive), 
                           ("Memoization", lcs_memoization), 
                           ("Tabulation", lcs_tabulation)]:
            try:
                result = func(seq1, seq2)
                status = "✓ PASS" if result == expected else "✗ FAIL"
                print(f"  {name}: {result} {status}")
            except Exception as e:
                print(f"  {name}: ERROR - {str(e)}")
        print()


def time_recursive():
    """Time the recursive solution on progressively larger inputs."""
    print("\n" + "="*70)
    print("TIMING RECURSIVE SOLUTION")
    print("="*70 + "\n")
    
    sizes = [10, 20, 50]
    for size in sizes:
        data = load_sequence(f"dna_{size}.json")
        if not data: continue
        seq1, seq2 = data["sequence1"], data["sequence2"]
        
        print(f"Sequence length: {size}")
        start = time.perf_counter()
        result = lcs_recursive(seq1, seq2)
        elapsed = time.perf_counter() - start
        
        print(f"  LCS length: {result}")
        print(f"  Time: {elapsed:.4f} seconds\n")
        
        if elapsed > 5.0:
            print("  Stopping - recursive is too slow for larger inputs!\n")
            break


def compare_all_approaches():
    """Compare all three approaches on sequences of increasing size."""
    print("\n" + "="*70)
    print("COMPARING ALL APPROACHES")
    print("="*70 + "\n")
    
    sizes = [10, 20, 50, 100, 200, 500, 1000]
    print(f"{'Size':<10} {'Recursive':<15} {'Memoization':<15} {'Tabulation':<15}")
    print("-" * 70)
    
    for size in sizes:
        data = load_sequence(f"dna_{size}.json")
        if not data: continue
        seq1, seq2 = data["sequence1"], data["sequence2"]
        
        results = {}
        
        # Recursive
        if size <= 20:
            start = time.perf_counter()
            lcs_recursive(seq1, seq2)
            results['rec'] = f"{time.perf_counter() - start:.4f}s"
        else:
            results['rec'] = "Too slow"
            
        # Memoization
        try:
            start = time.perf_counter()
            lcs_memoization(seq1, seq2)
            results['memo'] = f"{time.perf_counter() - start:.4f}s"
        except RecursionError:
            results['memo'] = "ERROR"
            
        # Tabulation
        try:
            start = time.perf_counter()
            lcs_tabulation(seq1, seq2)
            results['tab'] = f"{time.perf_counter() - start:.4f}s"
        except Exception:
            results['tab'] = "ERROR"
            
        print(f"{size:<10} {results['rec']:<15} {results['memo']:<15} {results['tab']:<15}")


if __name__ == "__main__":
    print("DYNAMIC PROGRAMMING ASSIGNMENT - COMPLETE SOLUTIONS")
    
    # Run all tests
    test_small_cases()
    time_recursive()
    compare_all_approaches()