d1 = {
	"a" : 10,
	"b" : 20,
	"c" : 40
}
d2 = {
	"a" : 10,
	"b" : 39,
	"c" : 34
}

d3 = d1.copy()
for key, value in d2.items():
    if key in d3:
        d3[key]+=value
    else:
        d3[value] = value

print("The combined dictionary is : ",d3)