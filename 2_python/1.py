
class translator:
    def deciToRoman(self,num):
        result = ""
        int_to_roman_dict = {
                    1000:"M", 900:"CM", 500:"D", 400:"CD",
                    100:"C", 90:"XC", 50:"L", 40:"XL",
                    10:"X", 9:"IX", 5:"V", 4:"IV", 1:"I"
                }
        while num != 0:
            for roman in int_to_roman_dict:
                if roman <= num:
                    num = num - roman
                    result += int_to_roman_dict[roman]
                    break
        return result
    
    def romanToDeci(self, s):
        result = 0
        roman_to_int_dict = {
                    "M": 1000, "CM": 900, "D": 500, "CD": 400,
                    "C": 100, "XC": 90, "L": 50, "XL": 40,
                    "X": 10, "IX": 9, "V": 5, "IV": 4, "I": 1
                }
        i = 0
        while i < len(s):
            if i + 1 < len(s) and s[i:i+2] in roman_to_int_dict:
                result += roman_to_int_dict[s[i:i+2]]
                i += 2
            else:
                result += roman_to_int_dict[s[i]]
                i += 1
        return result

num = int(input("Enter number to translate : "))
print(translator().deciToRoman(num))
print(translator().romanToDeci(translator().deciToRoman(num)))