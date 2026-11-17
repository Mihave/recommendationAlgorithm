Nu = 1000
Ng = 10000
website='orkut'

w = open(f'data/links_{website}.txt', "w")

with open(f'data/release-{website}-links.txt', "r") as f:

    while 1:
        c = f.readline()
        prvi = int(c.split("\t")[0])
        drugi = int(c.split("\t")[1])
        if prvi > Nu:
            break
        if drugi <= Nu:
            w.write(c)
            print(prvi)