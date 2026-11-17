Nu = 1000
Ng = 10000
website='orkut'

w = open(f'data/groupmemberships_{website}.txt', "w")

with open(f'data/podaci/release-{website}-groupmemberships.txt', "r") as f:

    while 1:
        c = f.readline()
        prvi = int(c.split("\t")[0])
        drugi = int(c.split("\t")[1])
        if prvi > Nu:
            break
        if drugi <= Ng:
            w.write(c)
            print(prvi)