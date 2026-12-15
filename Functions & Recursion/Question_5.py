# write a python function to remove a given world from a list ad strip it at the same

def rem(l,word):
    n = []
    for item in l:
        n.append(item.strip(word))
    return n

l = ["nitin","rohan","shubham","an"]
print(rem(l,"an"))