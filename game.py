import utils

def closer_to_target(a:int,b:int,c:int): 
    if a>b and a<c:
          print(f"{"a"} is the closest to the target")
    elif b>a and b<c:
         print(f"{"b"} is the closest")
    else:
         print("tie")
print(closer_to_target(78,56,100))      

def tie_breaker():
    Final_throw=utils.roller()
    return Final_throw


    