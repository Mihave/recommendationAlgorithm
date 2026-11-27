from collections import defaultdict, deque
import random

website = "orkut"
random.seed(42)

links = f'data/links_{website}.txt'
groupmembership = f'data/groupmemberships_{website}.txt'

target_users = 500
min_groups_per_user = 4


def load_graph(filepath: str) -> dict[int, set[int]]:
    r = defaultdict(set)
    with open(filepath, 'r') as f:
        for line in f:
            prvi = int(line.split("\t")[0])
            drugi = int(line.split("\t")[1])
            r[prvi].add(drugi)
    return r

def extract_connected_subgraph(friendships: dict[int, set[int]], groupmemberships: dict[int, set[int]], target_users: int, min_groups: int) -> set[int]:
    valid_users = {u for u, groups in groupmemberships.items() if len(groups) >= min_groups and u in friendships}
    if len(valid_users) < target_users:
        raise ValueError("pronađeno premalo korisnika")

    #prvi nacin uzima korisnika s najvise prijatelja, druga uzima nasumicnog
    prvi = max(valid_users, key= lambda u: len(friendships[u]))
    #prvi = random.choice(list(valid_users))

    visited = {prvi}
    queue = deque([prvi])

    while queue and len(visited) < target_users:
        curr = queue.popleft()
        neighbors = list(friendships[curr])
        #random.shuffle(neighbors)  # internet kaze da je potrebno

        for nbr in neighbors:
            if nbr in valid_users and nbr not in visited:
                visited.add(nbr)
                queue.append(nbr)
                if len(visited) >= target_users:
                    break

    return visited

def save_file(edges: list[tuple[int, int]], filepath) -> None:
    with open(filepath, "w") as f:
        for a, b in edges:
            f.write(f"{a} {b}\n")

print("loading graphs")
friendships = load_graph(links)
affiliations = load_graph(groupmembership)

print("extracting subgraph")
selected_users = extract_connected_subgraph(friendships, affiliations, target_users, min_groups_per_user)

#treba vratit usere i grupe u format od 1 do Nu radi matrica kasnije
user_map = {old_u: new_u for new_u, old_u in enumerate(sorted(selected_users), start=1)}

selected_groups = set()
for u in selected_users:
    selected_groups.update(affiliations[u])

group_map = {old_g: new_g for new_g, old_g in enumerate(sorted(selected_groups), start=1)}

friendship_edges = []
for u in selected_users:
    new_u = user_map[u]
    for friend in friendships[u]:
        if friend in selected_users:
            new_f = user_map[friend]
            friendship_edges.append((new_u, new_f))

affiliation_edges = [(user_map[a], group_map[b]) for a in selected_users for b in affiliations[a]]

save_file(friendship_edges, f'data/final_links_{website}.txt')
save_file(affiliation_edges, f'data/final_groupmemberships_{website}.txt')

print(len(user_map.keys()))
print(len(group_map.keys()))