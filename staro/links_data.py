Nu = 500000
Ng = 1000000
website='flickr'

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