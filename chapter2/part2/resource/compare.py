
def compare(s1:str,s2:str)->str:
    if(len(s1)>len(s2)):
        return s1
    elif(len(s2)>len(s1)):
        return s2
    else:
        return f"{s1}\n{s2}"
