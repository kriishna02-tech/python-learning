time  = int(input("Enter sec = "))

hr = time//3600
min = (time -hr*3600)//60
sec = (time -hr*3600- min*60)

print(f"hr : {hr} :: min : {min} :: sec : {sec}")