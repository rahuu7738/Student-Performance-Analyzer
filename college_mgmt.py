import sys
sub=[]
marks=[]
try:
    n=int(input ("enter the no. of subjects:"))
except ValueError:
    print("Invalid input. Please enter a valid integer for the number of subjects.")
    sys.exit()
if n<=0:
    print("Invalid input. Please enter a positive integer for the number of subjects.")
    sys.exit()
for i in range(n):
    att=0
    while att<4:
        subj=input(f"Enter the name of subject {i+1}: ")
        if not subj.strip() or subj.strip().isdigit():
            att+=1
            print("Invalid subject name. Please enter a valid subject name.")
            if att==4:
                print("Too many invalid attempts. Terminating the program.")
                sys.exit()
        else:
            sub.append(subj)
            break
    try:
        mark=(float(input(f"enter the marks for {subj}: ")))
    except ValueError:
        print("Invalid input. Please enter a valid number for marks.")
        sys.exit()

    if mark<0 or mark>150:
        print("Invalid marks. Marks must be between 0 and 150.")
        sys.exit()
    marks.append(mark)

tot=sum(marks)
avg=tot/(len(marks))
per=(tot/(len(marks)*150))*100

if all(i>=40 for i in marks):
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
for i in range(n):
    print(f"{sub[i]} Marks: {marks[i]}")
print("Total Marks:",tot)
print("Average Marks:",round(avg,2))
print("Percentage:",round(per,2),"%\n")
print("Result:",a)
print("Grade:",b)
