str="Archana"
print(str[1])

print(str[0:-1])

#conactinate 2 strings
print(str[0:1] + str[0:-1])

print(str[0:1] in str)

#split
s=str.split("c")
print(s)
print(s[1])

#remove white spaces -->strip

trim="  Pink "
print(trim.strip())
print(trim.lstrip())
print(trim.rstrip())