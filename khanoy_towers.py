# S - source, D - Destination, H - Helper
#1. Move n−1 disks from S → H (using D as helper)
#2. Move the largest disk from S → D
#3. Move n−1 disks from H → D (using S as helper)


# moving n disks from S to D using H. 
def move(n, S, D, H, towers):
    if n==0:                               # if no disks to move, quit and do nothing
        return
    move(n-1, S, H, D, towers)             # 1. move all disks but last from source to helper
    towers[D].append(towers[S].pop())      # 2. Move the largest disk from source to destinatoin
    print (f"Tower moved, move {n}: {towers}")   # print step
    move(n-1, H, D, S, towers)             # 3. Move all disks but last from helper to destination
   

# building and moving towers
def khanoy_towers(n):
    if n<=0:
        print("Number of disks must be a positive integer.")
    towers={'A': [], 'B': [], 'C': []}      # lists of towers to dict, to be able to correctly show each step
    S='A'                                   # remembering the keys of the dictionary of towers
    for i in range(n):                      # add n disks to tower A (source)
        towers['A'].append(n-i)
    D='C'
    H='B'

    print(f"Initial towers: {towers}")

    move(n, S, D, H, towers)

    print(f"Final towers: {towers}")
   

def main():
    n=int(input("Enter number of disks for tower A (source):"))
    khanoy_towers(n)


if __name__=="__main__":
    main()