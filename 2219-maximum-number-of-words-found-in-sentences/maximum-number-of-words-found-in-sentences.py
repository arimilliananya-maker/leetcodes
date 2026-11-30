class Solution:
    def mostWordsFound(self, sentences: list[str]) -> int:
        count=0
        max_count=0
        for words in sentences:
            words=words.split()
            count=len(words)
            max_count=max(max_count,count)
        return max_count