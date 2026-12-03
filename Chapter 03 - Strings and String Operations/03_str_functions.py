name = "alok"


print(len(name))

print(name.endswith("ok"))

print(name.startswith("alo"))

print(name.startswith("Alo"))

print(name.capitalize())



# intresting question

print(int("12"[1])*int("12"[1]))


s = 'PYTHONP'
print(s.rfind('P'))
s = 'PYTHONP'
print(s.find('P'))


p = "programming"
print(p.count("m"))
n = 0 
for i in p:
    if i == "m" :
        n += 1
print(n)



s = "I Love Python Programming"
m = s.split()
m.reverse()
print(" ".join(m))


s = "programming"
n = []
for i in s:
    if i!='a' or i!='i' or i!='o':
        n.append(i)
print(n)

i = "a35z2b4"
n = ""
for j in i:
    if j.isalpha():
        x =j
    else:
        d=int(j)
        n+=x*d
m =str(sorted(n))
p =""
for k in m:
    p+=k
print(p)
