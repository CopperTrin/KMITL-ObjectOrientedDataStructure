def generate_parenthess(n):
    def back_tracking(current,open,close):
        if len(current) == n*2:
            result.append(current)
            return
        
        if open < n:
            back_tracking(current + "(", open +1, close)

        if close < open:
            back_tracking(current + ")", open, close+1)

    
    result = []
    back_tracking("", 0, 0)
    return result

user_input = int(input("Enter : "))
print(generate_parenthess(user_input))