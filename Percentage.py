print("Enter Marks Obtained in Four subjects")
math = int(input("Maths"))
english = int(input("English"))
science = int(input("Science"))
sst = int(input("SST"))
sum = math + english + science + sst
percent = (sum / 400) * 100
print("Percentage = " , percent)