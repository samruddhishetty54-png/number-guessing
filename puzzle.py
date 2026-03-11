jug1=0
jug2=0
cap1=3
cap2=5

print("Start:",(jug1,jug2))

jug2=cap2
print("Fill Jug2:",(jug1,jug2))

pour=min(jug2,cap1-jug1)
jug1+=pour
jug2-=pour
print("pour Jug2->Jug1",(jug1,jug2))

jug1=0
print("Empty Jug1:",(jug1,jug2))

pour=min(jug2,cap1-jug1)
jug1+=pour
jug2-=pour
print("pour Jug2->Jug1:",(jug1,jug2))

jug2=cap2
print("Fill Jug2:",(jug1,jug2))

pour=min(jug2,(cap1-jug1))
jug1+=pour
jug2-=pour
print("pour Jug2->Jug1",(jug1,jug2))

jug1=0
print("Empty Jug1:",(jug1,jug2))


