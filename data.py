Nu = 10000
Ng = 100000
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

w = open(f'data/links_{website}.txt', "w")

with open(f'data/podaci/release-{website}-links.txt', "r") as f:

    while 1:
        c = f.readline()
        prvi = int(c.split("\t")[0])
        drugi = int(c.split("\t")[1])
        if prvi > Nu:
            break
        if drugi <= Nu:
            w.write(c)
            print(prvi)