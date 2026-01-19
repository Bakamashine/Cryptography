# Африка
# 214365
startMessage=list(input("Enter message: ").lower().replace(" ",""))
key=list(input("Enter key: "))

if len(startMessage)!=len(key):
   raise ValueError("Length startMessage uncompare length key")

endList = []

for n in key:
    endList.append(startMessage[int(n)-1])
    
#print(endList)
print("".join(endList))    
