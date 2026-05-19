import string

def preprocess_text(text):
    """
    Cleans the input text by converting it to lowercase and removing 
    standard punctuation marks to ensure consistent comparisons.
    """
    text = text.lower()
    # Remove punctuation using a translation table
    clean_text = text.translate(str.maketrans("", "", string.punctuation))
    return clean_text.split()

def calculate_lcs(words1, words2):
    """
    Computes the Longest Common Subsequence (LCS) matrix 
    and reconstructs the matching sequence of words.
    """
    n = len(words1)
    m = len(words2)
    
    # Initialize DP matrix with dimensions (n+1) x (m+1)
    dp = [[0] * (m + 1) for _ in range(n + 1)]
    
    # Build DP table bottom-up
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            if words1[i - 1] == words2[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
                
    # Reconstruct the matching words sequence via matrix backtracking
    lcs_sequence = []
    i, j = n, m
    while i > 0 and j > 0:
        if words1[i - 1] == words2[j - 1]:
            lcs_sequence.append(words1[i - 1])
            i -= 1
            j -= 1
        elif dp[i - 1][j] >= dp[i][j - 1]:
            i -= 1
        else:
            j -= 1
            
    # Reverse the list since elements were collected backwards
    lcs_sequence.reverse()
    return dp[n][m], lcs_sequence

def run_similarity_checker(doc1, doc2):
    """
    Main controller to clean input strings, trigger the LCS logic,
    and output formatted metric results.
    """
    words1 = preprocess_text(doc1)
    words2 = preprocess_text(doc2)
    
    if not words1 or not words2:
        return 0.0, 0, []
        
    lcs_count, common_words = calculate_lcs(words1, words2)
    
    # Similarity percentage formula relative to the maximum possible overlap size
    max_len = max(len(words1), len(words2))
    similarity_percentage = (lcs_count / max_len) * 100
    
    return similarity_percentage, lcs_count, common_words

# --- Executing Test Run Case ---
if __name__ == "__main__":
    student_assignment = "The analysis of algorithms requires dynamic programming for optimizing complex recursive solutions."
    source_database   = "An analysis of algorithms often uses dynamic programming strategies for optimizing tough recursive steps."
    
    percentage, count, sequence = run_similarity_checker(student_assignment, source_database)
    
    print("="*60)
    print("           TEXT SIMILARITY CHECKER RESULTS             ")
    print("="*60)
    print(f"Document 1: '{student_assignment}'\n")
    print(f"Document 2: '{source_database}'\n")
    print("-"*60)
    print(f"Matching Word Count (LCS Length): {count}")
    print(f"Calculated Plagiarism Percentage : {percentage:.2f}%")
    print(f"Extracted Shared Subsequence     : {' '.join(sequence)}")
    print("="*60)