import sys
py=float(input("Enter a marks for Python: "))
ml=float(input("Enter a marks for Machine Learning: "))
dl=float(input("Enter a marks for Deep Learning: "))
nlp=float(input("Enter a marks for Natural Language Processing: "))
db=float(input("Enter a marks for Database Management: "))
tot=0
if (py<0 or py>100 or ml<0 or ml>100 or dl<0 or dl>100 or nlp<0 or nlp>100 or db<0 or db>100):
    print("Invalid marks. It should be in Range between 0-100")
    sys.exit()
tot=py+ml+dl+nlp+db
avg=tot/5
per=(tot/500)*100

if(py>=40 and ml>=40 and dl>=40 and nlp>=40 and db>=40):
    a="PASS"

    if(per>=90):
        b="A+"
    elif(per>=80):
        b="A"
    elif(per>=70):
        b="B"
    elif(per>=60):
        b="C"
    else:
        b="D"
else:
    a="FAIL"
    b="F"

print("\n\t \t STUDENT PERFORMANCE REPORT\n")
print("Python Marks:",py)
print("Machine Learning Marks:",ml)
print("Deep Learning Marks:",dl)
print("Natural Language Processing Marks:",nlp)
print("Database Management Marks:",db,"\n")
print("Total Marks:",tot)
print("Average Marks:",round(avg,2))
print("Percentage:",round(per,2),"%\n")
print("Result:",a)
print("Grade:",b)
