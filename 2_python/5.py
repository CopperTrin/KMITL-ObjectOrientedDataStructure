def bon(w):
	result = 0
	for i in range(len(w)):
		if ord(w[i]) >= 97 and ord(w[i]) <= 122 and w.count(w[i]) > 1:
			result += (ord(w[i])-96) *4
			break
	return result
secretCode = input("Enter secret code : ")
print(bon(secretCode))