
def make_dict (num: int) -> dict :
    di : dict = {}
    for i in range(1,num+1):
        di[i] = i**2
    return di

def print_items(di:dict) -> None:
   print(di.items())

def print_keys(di:dict) -> None:
    print(di.keys())

def print_values(di:dict) -> None:
    print(di.values())        