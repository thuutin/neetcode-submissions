class Solution:
    def isAlienSorted(self, words: List[str], order: str) -> bool:
        char_to_order = {}
        for i, c in enumerate(order):
            char_to_order[c] = i
        
        def compare(first, second):
            for i in range(min(len(first), len(second))):
                first_char_order = char_to_order[first[i]]
                second_char_order = char_to_order[second[i]]
                if first_char_order > second_char_order:
                    return False
            
                if first_char_order < second_char_order:
                    return True
            return len(first) < len(second)

        for i in range(len(words) - 1):
            first, second = words[i], words[i + 1]
            #print(i, first, second, compare(first, second))
            if not compare(first, second):
                return False

        return True